---
name: model-parameter-engineering
description: "Investigate and adapt the mechanisms of accessible-weight AI models; select among representation interventions, parameter editing, distributed adaptation and semantic-kernel composition, and attribute observed effects through controlled experiments."
metadata:
  version: 0.1.0
  language: it
---

# Model Parameter Engineering

**Edizione sorgente 0.1.0 — metodo di ricerca in formazione.** Competenza nativa: Model Parameter Engineering v0.2, originata da Graziano Guiducci in MAIOS / Meta_Skill. Questa derivazione pubblica trasferisce il metodo tecnico riusabile, non le ipotesi di ricerca private, lo stato dei modelli locali o i relativi accessi. L'edizione non attesta interventi su modelli addestrati, miglioramenti di benchmark o trasferimenti di competenze a livello nativo del modello.

## Comprendere ciò che deve diventare possibile

Parti dalla relazione operativa o capacità, dal modello ricevente e dal lavoro che deve sostenere. Distingui la funzione dalla sua descrizione testuale, dalla misura utilizzata, dalla rappresentazione neurale e dall'implementazione. Una risultante utile può essere la rimozione di un ostacolo a una capacità già presente, un nuovo comportamento appreso, un metodo esterno migliore o un'architettura ibrida. Non scegliere l'editing solo perché i pesi sono accessibili.

Recupera le ragioni sorgente e le condizioni effettive del ricevente. Forma casi contrastivi che rendano osservabile la differenza desiderata. Ad esempio, una fonte può lasciare una domanda indeterminata oppure essere già sufficiente per agire; una nuova evidenza pertinente può cambiare una determinazione, mentre una informazione irrilevante non dovrebbe modificarla. È un osservabile candidato, non una definizione esaustiva di KA, FDLA o dell'intelligenza. Distingui determinazioni ed evidenze originarie dalle interpretazioni introdotte dal modello.

## Osservare il meccanismo

Usa solo modelli e ambienti di ricerca per cui hai accesso autorizzato. Esamina architettura reale, configurazione, tokenizer, template della chat, indice dei pesi, nomi, forme e dtype dei tensori, revisione e licenza. Una tecnica progettata per l'attenzione standard può non essere adatta a un'architettura ibrida o ricorrente. File quantizzati di inferenza e checkpoint originali di addestramento sono oggetti diversi.

Stabilisci una baseline ripetibile, con impostazioni di inferenza fissate e casi in cui sono chiare le differenze attese. Esamina attivazioni, logit, attenzione o rappresentazioni residue pertinenti quando architettura e strumenti lo permettono. Confronta input contrastivi e usa interventi temporanei per verificare se una rappresentazione candidata abbia un ruolo causale. Una correlazione tra feature e output non è di per sé localizzazione causale. Se il comportamento manca o non è osservabile in modo affidabile, affina la domanda invece di modificare tensori arbitrari.

## Scegliere la trasformazione dalle evidenze

- **Metodo o strumento semantico esterno:** quando la funzione dipende da fonti evolutive, metodi di ragionamento, strumenti, responsabilità o stato persistente, migliora la competenza o il meccanismo esterno pertinente. Può bastare senza cambiare il modello.
- **Intervento sulle rappresentazioni:** usa un intervento sulle attivazioni o un adattamento appreso delle rappresentazioni quando le evidenze individuano una relazione utile. Distingui l'intervento a runtime da una modifica salvata dei parametri. Misura l'effetto rimuovendo l'intervento.
- **Editing diretto / weight-space programming:** quando il meccanismo causale sostiene una trasformazione circoscritta, costruisci un delta versionato dei tensori selezionati. Mantieni intatto l'originale e la possibilità di ripristino. Non applicare una direzione o una patch di un altro checkpoint solo perché nomi e dimensioni coincidono.
- **Adattamento distribuito:** quando il comportamento desiderato dipende da relazioni distribuite o da esempi, studia fine-tuning supervisionato, LoRA/QLoRA o distillazione. Addestra su situazioni e traiettorie che cambiano le decisioni, non soltanto su definizioni. Adapter, modello con merge e base originale hanno identità diverse.
- **Composizione ibrida o nessun cambiamento:** combina disposizioni del modello con conoscenza esterna, strumenti e continuità quando ciò sostiene la funzione. Conserva gli esiti nulli o negativi; un altro meccanismo o nessun edit possono essere la risultante appropriata.

Sono mezzi alternativi e complementari, non fasi obbligatorie.

## Attribuire la risultante

Confronta baseline immutata, metodo esterno, intervento sulle rappresentazioni, modifica parametrica o adapter e combinazioni pertinenti, in condizioni equivalenti. Separa casi di sviluppo e holdout; includi situazioni contrastive e irrilevanti, capacità ordinarie e regressioni. Registra revisioni esatte del modello e del metodo, configurazione di inferenza, numero dei casi e osservazioni sulle risorse. Un risultato su un comportamento bersaglio non dimostra intelligenza generale, allineamento, trasferimento affidabile di una competenza o apprendimento autonomo.

Conserva gli originali. Preserva delta, identità dei tensori, ragioni della trasformazione, evidenze di valutazione e rollback. Valuta separatamente gli output quantizzati o convertiti: la conversione può cambiare un piccolo effetto. Controlla integrità, ambito autorizzato ed effetti sulle capacità estranee al bersaglio. Un test di precisione numerica non è una prova comportamentale del modello.

## Far apprendere il metodo dalla ricerca

Una risultante può cambiare la domanda, il meccanismo pertinente del modello, la scelta dei mezzi tecnici o una competenza semantica complementare. Conserva la relazione riusabile nel metodo responsabile; se il sapere esisteva ma non è stato raggiunto, ripara il suo ingresso. Parametri del modello, conoscenza esterna, autorità sugli strumenti ed evoluzione delle competenze rimangono distinti. Il modello non diventa proprietario dei principi sorgente solo perché manifesta un comportamento correlato.

## Uso e continuazione

Leggi GUIDA_OPERATIVA_IT.md ed ESEMPI_IT.md come parte del metodo. AVVIO_CHAT_IT.txt include lo stesso sapere operativo per una conversazione senza accesso ai file. Componi con KA, FDLA, Meta_Skill e le conoscenze di ricerca e ingegneria dei modelli quando pertinenti; non serve un repository privato per comprendere questo metodo pubblico. Seleziona strumenti e accesso effettivi nel ricevente. Le istruzioni non autorizzano download, addestramento, deploy o scritture su un modello.
