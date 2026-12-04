"""Verify that the public collection and its archives can travel independently."""

import io
import json
from pathlib import Path
import re
import unittest
from urllib.parse import urlsplit
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
TEXT_SUFFIXES = {".csv", ".html", ".json", ".md", ".py", ".rels", ".svg", ".toml", ".txt", ".xml", ".yaml", ".yml"}
ARCHIVE_SUFFIXES = {".xlsx", ".zip"}
PUBLISHER_LINK = re.compile(
    r"https?://(?:github\.com|raw\.githubusercontent\.com)/([^/\s]+)/([^/\s\"'<>?#)]+)",
    re.IGNORECASE,
)
LOCAL_PROFILE = re.compile(r"(?:\b[A-Z]:[\\/](?:Users|Documents and Settings)[\\/]|/(?:Users|home)/[^/\s]+/)")
PRIVATE_KEY_HEADER = re.compile(r"-----BEGIN (?:OPENSSH|RSA|EC) PRIVATE KEY-----")


def public_documents(label, contents):
    suffix = Path(label).suffix.lower()
    if suffix in TEXT_SUFFIXES:
        yield label, contents.decode("utf-8-sig")
    elif suffix in ARCHIVE_SUFFIXES:
        with ZipFile(io.BytesIO(contents)) as archive:
            for entry in archive.infolist():
                if not entry.is_dir():
                    yield from public_documents(f"{label}!/{entry.filename}", archive.read(entry))


class PublicPortabilityTests(unittest.TestCase):
    def test_collection_contains_only_portable_sources(self):
        catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
        publisher, repository = urlsplit(catalog["repository"]).path.strip("/").split("/")
        public_repositories = {repository.casefold(), "maios-project-kernel"}
        files = (
            *(ROOT / "skills").rglob("*"),
            *(ROOT / "activities").rglob("*"),
            *(ROOT / "docs").rglob("*"),
            *(ROOT / "dist").glob("*.zip"),
            *(ROOT / name for name in ("README.md", "README_IT.md", "CURRENT_STATE.md", "CURRENT_STATE_IT.md")),
        )
        findings = []
        for path in files:
            if not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES | ARCHIVE_SUFFIXES:
                continue
            for label, document in public_documents(path.relative_to(ROOT).as_posix(), path.read_bytes()):
                for owner, target in PUBLISHER_LINK.findall(document):
                    if owner.casefold() == publisher.casefold() and target.removesuffix(".git").casefold() not in public_repositories:
                        findings.append(f"{label} points to a repository outside the public collection")
                if LOCAL_PROFILE.search(document):
                    findings.append(f"{label} refers to a user profile directory")
                if PRIVATE_KEY_HEADER.search(document):
                    findings.append(f"{label} contains a private-key header")
        self.assertEqual(findings, [])
