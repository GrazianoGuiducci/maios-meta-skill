# Model Parameter Engineering — sapere operativo

## Formare l'oggetto di ricerca

Descrivi la differenza comportamentale utile e la sua ragione prima di scegliere un supporto tecnico. Un modello può ripetere correttamente un principio e non esercitarlo in un altro contesto. Un punteggio può migliorare per la rimozione di un collo di bottiglia, non per l'acquisizione di una nuova facoltà. Conserva le osservazioni che discriminano queste spiegazioni.

Esempio di domanda di ricerca: il modello distingue una fonte indeterminata da un'evidenza sufficiente, rivede la comprensione quando arriva un'evidenza pertinente e mantiene una decisione fondata quando arriva un messaggio irrilevante? Costruisci prompt contrastivi con lo stesso formato e condizioni causali diverse. Registra le decisioni attese e le ragioni che le distinguono. Conserva formulazioni holdout e compiti estranei fuori dall'insieme usato per progettare l'intervento. È un comportamento circoscritto, non l'implementazione dell'intero kernel semantico.

## Osservare modello ricevente e mezzi

Per un modello locale autorizzato, identifica modello, revisione, licenza e file originali. Esamina config, tokenizer, template, indice dei tensori e dtype; registra eventuale quantizzazione e runtime. PyTorch con Transformers può, ad esempio, ispezionare moduli e acquisire rappresentazioni quando supportato; Safetensors permette di leggere tensori di checkpoint senza caricarne una seconda copia completa in memoria. NNsight e TransformerLens possono sostenere studi di intervento su architetture compatibili. Consulta la documentazione corrente degli strumenti e del modello selezionati prima dell'uso.

Uno studio controllato può acquisire attivazioni e logit pertinenti su casi contrastivi, formare feature candidate e confrontare l'effetto di sostituzioni o interventi su tali rappresentazioni. Usa input, decoding e strumentazione equivalenti. Una feature predittiva può essere a valle della causa dell'output. Confronta nessun intervento, intervento mirato e intervento di controllo; non scegliere un vettore soltanto per associazione con un'etichetta semantica.

## Selezionare i mezzi tecnici

Per un esperimento reversibile sulle rappresentazioni, un hook sulle attivazioni o un adattamento può verificare una relazione senza cambiare il checkpoint salvato. Un metodo appreso come ReFT richiede dati, configurazione e valutazione propri. Per un cambiamento locale persistente, l'editing diretto può usare operazioni sui tensori e un delta registrato esplicitamente. Un ambiente di ricerca WSP può esporre a un agente ispezione dei tensori, forward pass, interventi temporanei, costruzione di delta e ripristino. La possibilità di proporre un edit non è prova della sua generalizzazione.

Se il comportamento è distribuito o non è stato localizzato un meccanismo causale, usa uno studio di adattamento versionato separatamente invece di forzare un edit localizzato. LoRA apprende aggiornamenti a basso rango; QLoRA usa una base quantizzata congelata con adapter addestrabili. Distillazione o addestramento supervisionato possono utilizzare esempi di decisioni e conseguenze, inclusi casi in cui è opportuno non cambiare nulla. Distingui base, adapter, modello con merge e runtime.

Metodi e strumenti semantici esterni possono portare conoscenze vive, fonti, competenze evolutive e azioni autorizzate. Il confronto con essi è essenziale quando la funzione dichiarata dipende da più del modello statistico. Scegli un'architettura ibrida quando sono utili le funzioni combinate; verifica il contributo della composizione invece di dedurlo da controlli separati sui componenti.

## Un'operazione numerica circoscritta

Per una matrice W di forma (output, input), una direzione unitaria u nello spazio di output, un insieme di colonne C e un'intensità alpha:

    W_new[:, C] = W[:, C] - alpha * outer(u, u @ W[:, C])

Con alpha = 1 la componente parallela nelle colonne selezionate viene rimossa e quella ortogonale resta invariata in aritmetica esatta. È una trasformazione matematica, non un metodo per scoprire una direzione neurale significativa. Una direzione reale deve essere sostenuta da osservazioni ed evidenze causali nel modello scelto. Conserva valori originali e trasformazione esatta.

Esempio NumPy illustrativo su una piccola matrice sintetica (non un modello addestrato):

    import numpy as np
    W = np.array([[2., 4., 7.], [3., 5., 8.]])
    u = np.array([1., 0.])
    C = [0, 1]
    B = W[:, C].copy()
    changed = B - np.outer(u, u @ B)
    W_new = W.copy()
    W_new[:, C] = changed
    assert np.allclose(u @ changed, 0)
    assert np.allclose(changed - np.outer(u, u @ changed),
                       B - np.outer(u, u @ B))
    assert np.array_equal(W_new[:, 2], W[:, 2])

La risultante sintetica attesa è [[0, 0, 7], [3, 5, 8]]. Le asserzioni illustrano esclusivamente verifiche numeriche e di ambito. Non sono un benchmark di modello, una localizzazione causale o una dimostrazione di allineamento cognitivo.

## Formare uno studio comparativo riproducibile

Uno studio utile può includere modello immutato, modello con metodo esterno, intervento temporaneo, delta parametrico o adapter versionato e forma ibrida. Scegli solo i confronti che rispondono alla domanda. Fissa modello, tokenizer, template, parametri di inferenza, seed quando supportato e limiti di token; conserva prompt e output. Separa casi di sviluppo e holdout prima di progettare gli interventi. Registra criterio di valutazione, denominatore, errori, troncamenti e incertezza. Confronta correttezza semantica e capacità ordinarie, non soltanto formato dell'output o un punteggio. Includi controesempi e contesti in cui il cambiamento non dovrebbe avere effetto. Riporta anche un risultato nullo o negativo, senza selezionare solo casi favorevoli.

Un manifest della trasformazione può preservare: revisione/hash del modello sorgente, configurazione e licenza; nome, forma e dtype dei tensori; indici esatti o file delta; trasformazione, ragione ed evidenza causale; identità dei casi di sviluppo e holdout; impostazioni di inferenza; osservazioni e risorse misurate; stato della conversione, controlli delle regressioni e rollback. È un registro pratico, non un nuovo schema obbligatorio. Lascia i checkpoint originali intatti, usa un output distinto o un overlay reversibile e verifica il ripristino. Valuta nuovamente dopo quantizzazione o conversione.

## Scegliere risorse praticabili

Per N parametri a b bit, lo spazio teorico è N*b/8 byte. Un modello da 9 miliardi di parametri occupa circa 18 GB a 16 bit, 9 GB a 8 bit o 4,5 GB a 4 bit prima di scale, metadati, buffer runtime, cache o attivazioni. L'addestramento può aggiungere gradienti, stato dell'ottimizzatore e adapter. Sono stime dei soli pesi, non requisiti minimi della macchina. Misura RAM/VRAM, disco, supporto del modello/runtime e una prova circoscritta di inferenza o caricamento. Esperimenti solo CPU possono essere praticabili su modelli piccoli, ma costosi per inferenze ripetute; non inferire i tempi da risultati GPU. L'accesso per tensore/shard evita talvolta di caricare due checkpoint completi. Verifica separatamente la rappresentazione quantizzata finale. Non scegliere un checkpoint, scaricare o acquistare risorse sulla sola base della guida.

## Riferimenti tecnici pubblici

Sono punti di partenza, non garanzie di compatibilità corrente o repliche di esperimenti. Verifica versioni e licenze per il modello ricevente.

- [PyTorch](https://pytorch.org/docs/stable/index.html)
- [Hugging Face Transformers](https://huggingface.co/docs/transformers/)
- [Safetensors](https://huggingface.co/docs/safetensors/)
- [NNsight](https://github.com/ndif-team/nnsight)
- [TransformerLens](https://github.com/TransformerLensOrg/TransformerLens)
- [Representation Fine-Tuning (ReFT)](https://arxiv.org/abs/2404.03592)
- [PEFT](https://huggingface.co/docs/peft/)
- [TRL](https://huggingface.co/docs/trl/)
- [Ricerca Weight-Space Programming](https://rikiyat.github.io/blog/weight-space-programming/)
- [Log di ricerca e ricostruzione](https://github.com/RikiyaT/lm_understand-logs)
- [LARQL](https://github.com/chrishayuk/larql)

Distingui la replica di un delta pubblicato dalla scoperta di un nuovo edit. Leggi l'esperimento originale, ricostruisci solo a partire dalla revisione base indicata ed esamina le sue condizioni di valutazione. Un confronto locale ridotto non è il benchmark pubblicato. Un log o risultato esterno non è una nostra prestazione dimostrata.

## Continuare dalla risultante effettiva

Conserva fonte, funzione verificata, esiti osservati, relazioni aperte e prossimo esperimento utile nella guida dell'owner della ricerca. Restituisci il sapere riusabile alla competenza di ingegneria dei modelli o al metodo semantico esterno che deve cambiare. Verifica numerica sintetica, intervento reale sul modello, valutazione su casi non visti e successivo uso della competenza appresa sono evidenze distinte. Se il ricevente non ha accesso al modello o al terminale, forma domanda, piano di valutazione e consegna tecnica senza dichiarare esecuzione.
