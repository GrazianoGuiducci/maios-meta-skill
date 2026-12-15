# Model Parameter Engineering — worked examples

These are illustrative research situations, not reports of trained-model edits or customer results.

## A numerical transformation without a model

A researcher wants to understand a directional projection before touching a checkpoint. The small synthetic example in OPERATING_GUIDE.md removes one component in two columns, leaves the third column unchanged and preserves orthogonal components. Its expected result is known from the original matrix. This verifies the transformation's intended arithmetic, not whether the direction is meaningful inside a language model. Only a separate model study could support that claim.

## A source-aware behavior requires contrasting evidence

An AI sometimes answers confidently when the supplied source does not determine the answer. Build paired cases where the source is insufficient, sufficient, changed by relevant new evidence, or unchanged by irrelevant information. Include held-out variants and ordinary unrelated tasks. Compare base behavior with an external semantic method before deciding whether a representation study or distributed adaptation is useful. If a candidate effect helps the insufficient-source cases but suppresses valid answers in sufficient cases, preserve that regression; a better target or a different method may be needed. Do not label the result as complete transfer of KA or FDLA.

## A published patch belongs to a specific checkpoint

A team wants to reproduce a reported weight-space edit. Recover the exact base revision, tensor identities, dtype, delta and original evaluation configuration. Preserve the base, reconstruct a separate checkpoint and compare the intended change. A smaller local evaluation may teach feasibility but is not the original benchmark. If a later revision has similar tensor shapes, that is not permission or evidence for reusing the delta. Quantized runtime results need their own evaluation.

## A compact AI needs evolving knowledge

A small model needs to support a changing project whose sources, decisions and competence methods develop with work. A static adaptation may improve a bounded behavior without providing persistent source continuity. The receiving architecture can combine a model intervention, a semantic kernel and actual tools if the experiments support that choice. Test the difference between improved model behavior and reliable use of living external knowledge. The project's experience may improve the external competence even when no further model change is warranted.
