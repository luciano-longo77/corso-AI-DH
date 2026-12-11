# Lezione 11.6 · Quando usare cosa: decidere in un progetto di Digital Humanities

**Parte**: Modulo 11 · L'ecosistema · lezione 6 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, 40 minuti · laboratorio, un'ora
**Percorsi**: P6, P4

## Dove eravamo rimasti

In cinque lezioni abbiamo messo sul tavolo tutti gli strumenti dell'ecosistema. Modelli chiusi, a pesi aperti, open source (11.1). L'API e il costo in token (11.2). L'esecuzione in locale e la quantizzazione (11.3). Il recupero dei documenti, RAG (11.4). Il fine-tuning e LoRA (11.5).

Oggi non aggiungiamo uno strumento nuovo. Il concetto centrale di questa lezione è un **ordine di decisione**: **prima si scrive meglio la richiesta, poi si danno i documenti, solo alla fine si cambia il modello; e si sale di un gradino solo quando una valutazione mostra che il gradino precedente non basta.** È un principio che conoscete già da un'altra disciplina, e alla fine della lezione lo avrete applicato ai casi veri di A 31.

## Livello 1 · Essenziale

### Il minimo intervento

Chi ha studiato restauro conosce due criteri: il **minimo intervento** e la **reversibilità**. Si fa il meno possibile, e lo si fa in modo che si possa disfare. Le vostre note editoriali applicano lo stesso spirito all'apparato: si registra ciò che non è rigenerabile, «il criterio di reversibilità applicato all'apparato».

Le strade che abbiamo visto si dispongono proprio lungo questa scala.

| strada | quanto interviene | quanto è reversibile | che cosa costa |
|---|---|---|---|
| scrivere meglio il prompt | sul testo della richiesta | del tutto: è un file versionato | il vostro tempo |
| dare i documenti (contesto o RAG) | su ciò che il modello legge | del tutto: si tolgono i documenti | token, e un indice da mantenere |
| fine-tuning (LoRA) | sui pesi del modello | in parte: l'adattatore si può togliere, ma va rifatto se cambia la norma | dati validati, calcolo, valutazione |
| modello HTR addestrato sulla mano | su un altro modello, per le immagini | come sopra | trascrizioni validate, allineate alle immagini |

Il principio, quindi: **cominciate dall'intervento minimo e reversibile, e salite solo con una ragione misurata.** Non è un principio solo vostro: è anche la raccomandazione che quasi tutti i fornitori danno nelle loro guide.

### Quattro domande, in ordine

Davanti a un problema concreto, ponetevi quattro domande in quest'ordine.

**Prima domanda: che tipo di problema è?** I problemi del vostro protocollo sono di tre tipi diversi, e il PARAMETRI li ha già separati con una frase precisa: «l'applicazione della norma è delegabile, la lettura dall'immagine no».

- Un problema di **lettura**: il modello vede male la carta. L'iniziale del toponimo che cambia a ogni passata, `Biata` per *Riata*. Nessun prompt e nessun documento insegnano a un modello a vedere meglio una mano: serve un sistema addestrato sulle immagini di quella mano, cioè un modello HTR.
- Un problema di **norma**: il modello applica male una regola scritta. Prima di tutto, chiedetevi se la regola è scritta bene.
- Un problema di **conoscenza**: il modello non sa qualcosa che sta nei vostri documenti. Si risolve dando i documenti.

**Seconda domanda: la norma è scritta bene?** Il lotto 1 ha dato una risposta sorprendente. Al livello B, «la variabilità non misura il modello: misura i buchi del prompt». Le divergenze fra passate cadevano tutte dove il Prompt B taceva o si contraddiceva. E nel caso di `perficione`, tre passate su quattro sbagliavano perché la tabella N4 dava un esempio sbagliato. La riparazione era nel prompt, non nel modello.

**Terza domanda: i documenti che servono entrano nel contesto?** Se sì, metteteli interi. Se no, costruite un recupero, con le citazioni.

**Quarta domanda: avete esempi validati sotto la norma vigente, e un modo di valutare?** Solo se le prime tre strade sono state provate e misurate, e se la risposta a questa domanda è sì, il fine-tuning diventa ragionevole.

### Una quinta strada che si dimentica: il controllo deterministico

C'è un'opzione che non è un modello, e che spesso è la migliore: un **programma** che controlla il risultato. Pensate al livello B. Il modello parte da una diplomatica già validata, e la *Nota* dice quali forme devono arrivare intatte al testo di lettura: `segne`, `mesa`, `doppo`, `perficione`, `Colleggio` (a meno della maiuscola, che N8 tratta a parte). Un programma di venti righe può confrontare la diplomatica validata con l'interpretativa prodotta dal modello e segnalare ogni `Colleggio` diventato *collegio*, ogni `segne` diventato *segno*, ogni forma della lista «ciò che si conserva» che non è arrivata intatta. Non corregge da solo: segnala all'editore. Ma lo fa sempre, gratis, nello stesso modo, e senza nessun bias.

Le note editoriali dicono, della regolarizzazione verso il previsto al livello A (`fù` per `fu`, `segno` per `segne`), che «nessun controllo di coerenza può intercettarli, perché l'errore è esattamente ciò su cui i modelli concordano». È vero per il confronto fra modelli, ed è vero al livello A, dove il riferimento è l'immagine e solo l'editore può guardarla. Non è vero al livello B, dove il riferimento è la diplomatica validata, che non dipende da nessun modello: lì un controllo deterministico vede anche ciò su cui tutti i modelli concordano. È un altro modo di dire che la lettura dall'immagine non è delegabile e l'applicazione della norma sì.

### I quattro casi di A 31

Applichiamo le domande a quattro problemi reali o verosimili del vostro lavoro. Il laboratorio lo fa con un piccolo programma che rende esplicito l'albero di decisione.

1. **Al livello B il modello trasforma `perficione` in *perfezione*.** È un problema di norma, e la norma era scritta male: la tabella N4 contraddiceva il § 1. Strada: **prompting**, cioè correggere l'esempio. È ciò che il Prompt B v2.3 ha fatto.
2. **Un collaboratore chiede ogni giorno come si applica N8.** È un problema di conoscenza. La *Nota* entra nel contesto: **documenti nel contesto**, con l'istruzione di citare. Un RAG servirà quando le domande riguarderanno il registro delle decisioni di molti manoscritti.
3. **Al livello B il modello riduce `Colleggio` a *collegio*.** È un problema di norma, ma la norma è scritta bene, e il prompting è stato provato: la forma è fra quelle che si conservano, ed è nel profilo. Resta il prior, che le note editoriali hanno visto agire sulla stessa parola due volte, al livello A e al livello B. Oggi la strada è **prompting più controllo deterministico a valle**, perché gli esempi validati sono troppo pochi per un fine-tuning. Domani, con centinaia di unità validate, il fine-tuning diventa un'opzione da valutare.
4. **L'iniziale del toponimo cambia a ogni passata del livello A.** È un problema di lettura. Strada: **un modello addestrato sulla mano**, o comunque la lettura dell'editore sull'originale, come già prevede il protocollo.

### Verifica

<details><summary>Qual è l'ordine delle strade, e perché è quello?</summary>

Prompt, poi documenti (contesto o RAG), poi fine-tuning; per i problemi di lettura, un modello addestrato sulle immagini. È l'ordine del minimo intervento e della reversibilità: le prime strade costano poco e si disfano senza traccia, le ultime richiedono dati, calcolo e valutazione.
</details>

<details><summary>Perché, davanti a un errore di norma, la prima domanda è se la norma è scritta bene?</summary>

Perché il lotto 1 ha mostrato che al livello B la variabilità e molti errori nascevano da lacune o contraddizioni del prompt, come l'esempio `perficione` nella tabella N4. Se la norma è difettosa, nessun modello, per quanto adattato, la applicherà bene.
</details>

<details><summary>Che cosa fa un controllo deterministico a valle del livello B che il confronto fra modelli non può fare?</summary>

Confronta il risultato con un riferimento che non dipende da nessun modello, per esempio la diplomatica validata, e quindi intercetta anche gli errori su cui tutti i modelli concordano, come la riduzione di `Colleggio` al livello B. Al livello A il riferimento è l'immagine, e lì resta solo l'editore.
</details>

### Riepilogo in cinque righe

1. Le strade si ordinano per invasività e reversibilità: prompt, documenti, fine-tuning; HTR per la lettura.
2. Si sale di un gradino solo quando una valutazione mostra che il precedente non basta.
3. La prima domanda è il tipo di problema: lettura, norma o conoscenza.
4. Davanti a un errore di norma, si controlla prima la norma scritta.
5. Al livello B un controllo deterministico a valle intercetta anche gli errori su cui tutti i modelli concordano.

## Livello 2 · Approfondito

### I vincoli che cambiano la risposta

L'albero del livello 1 dà la strada tecnica. Ma un progetto reale ha anche vincoli che possono cambiarla. Ne contano soprattutto tre.

**La riservatezza.** Se i documenti contengono dati personali o sono sotto diritti che vietano di inviarli a terzi, ogni strada deve passare da un modello eseguito in proprio, o da un servizio con garanzie contrattuali adeguate. Per A 31 non è un problema. Per un carteggio del Novecento, in cui compaiono persone ancora in vita, lo è; il modulo 12 ne discute gli aspetti di governo.

**La ripetibilità.** Se il risultato deve essere citabile e ricostruibile a distanza di anni, come in un'edizione critica, il modello chiuso è uno strumento che non potete depositare. Le alternative sono dichiararne con cura l'ambiente (la garanzia V1) e conservare tutte le uscite, oppure affiancargli un modello a pesi aperti congelato.

**Il costo, nel senso giusto.** La lezione 11.2 ha mostrato che un lotto di 45 passate via API costa pochi euro o dollari, con prezzi ipotetici ma realistici. Il costo vero di un progetto di edizione non è il calcolo: è il **tempo dell'editore** che valida. Un intervento editoriale ogni 22 parole al livello A, uno ogni 63 al livello B. Una strada che abbassa la densità di intervento vale molto più del suo costo in token; una che la lascia invariata non vale niente, anche se è gratuita.

### Valutare senza barare: come si dividono le carte

Ogni salita di gradino va giustificata con una valutazione, e ogni valutazione dipende da come si separano gli esempi su cui si lavora da quelli su cui si misura. Il modulo 1 vi ha insegnato la regola: si misura su esempi non visti. Ma che cosa vuol dire «non visti», per un manoscritto?

Il laboratorio fa un esperimento sulla diplomatica validata di A 31: 131 righe in 10 facciate. Divide le righe in due modi e misura quante parole delle righe di prova compaiono già nelle righe di addestramento, cioè quanto avrebbe facile un modello che si limitasse a ricordare.

| divisione | parole di prova già viste |
|---|---|
| righe mescolate a caso (media di 200 sorteggi) | 68,7% (da 59,1% a 78,3%) |
| cc. 1v–2r tenute da parte | 60,6% |
| cc. 2v–3r tenute da parte | 66,8% |
| cc. 3v–4r tenute da parte | 72,7% |
| cc. 4v–5r tenute da parte | 61,0% |

Due osservazioni, entrambe oneste. La prima: mescolare le righe rende la prova un po' più facile, in media, che tenere da parte un'unità intera (68,7% contro una media di 65,3% sulle quattro unità). Su un campione così piccolo la differenza è modesta. Ma il lessico è solo il fenomeno più facile da misurare: la stessa carta condivide anche gli argomenti, i nomi, il richiamo (`Vin` a c. 1v e `cenzo` a c. 2r), le abitudini di una stessa sessione di scrittura. Una divisione per righe mette metà di questi legami da una parte e metà dall'altra. La divisione per unità contigue li tiene insieme, ed è quella da usare.

La seconda: guardate l'intervallo delle divisioni casuali, da 59% a 78%. Con 26 righe di prova, il risultato dipende moltissimo da quali righe capitano. Una valutazione su poche righe è rumorosa: è un'altra ragione, oltre a quella della lezione 11.5, per cui oggi un fine-tuning su A 31 non si potrebbe nemmeno valutare in modo affidabile.

### Oltre A 31: altri compiti delle DH

Lo stesso ragionamento si applica ad altri compiti tipici delle Digital Humanities. Qualche esempio, da prendere come esercizio di metodo e non come ricetta.

- **Riconoscere nomi di persona e di luogo** in un corpus di lettere: è un comportamento sistematico su molti testi; si comincia con il prompting e qualche esempio, e se il volume è grande e gli esempi annotati abbondano, un modello piccolo adattato può costare meno e girare in locale.
- **Codificare in TEI** un testo trascritto: è applicazione di norma (lo schema e le vostre convenzioni); prompting, con lo schema nel contesto, e soprattutto un **validatore** automatico a valle, che è il controllo deterministico per eccellenza.
- **Rispondere a domande su un archivio** di migliaia di schede: conoscenza; RAG con citazioni e richiamo misurato.
- **Trascrivere una nuova mano**: lettura; un modello HTR addestrato su quella mano, con l'LLM eventualmente a valle per la normalizzazione, esattamente come nella divisione fra livello A e livello B del vostro protocollo.

### Nel vostro lavoro: una decisione da scrivere

Il vostro protocollo ha un'abitudine preziosa: dichiara le scelte **prima** di eseguirle. Il PARAMETRI dichiara il K del pilota «prima dell'esecuzione», la procedura del lotto 2 «prima dell'esecuzione», i criteri di ricalibrazione. La stessa abitudine si applica alle scelte di questa lezione. Prima di aggiungere un recupero, o un modello locale, o un fine-tuning, scrivete una scheda di decisione: il problema, il tipo, le strade già provate con la loro misura, la strada scelta, la misura che dirà se ha funzionato, e il criterio per tornare indietro. È lo stesso gesto che rende la vostra θ non ritagliabile a posteriori.

### Verifica

<details><summary>Perché il costo in token raramente è il criterio decisivo in un progetto di edizione?</summary>

Perché è piccolo rispetto al costo del tempo dell'editore che valida: una strada si giudica da quanto abbassa la densità di intervento, non da quanto costa in chiamate.
</details>

<details><summary>Perché per valutare un metodo su A 31 conviene tenere da parte unità intere invece di righe mescolate?</summary>

Perché le righe di una stessa carta condividono lessico, nomi, argomento, richiami e abitudini della sessione di scrittura; mescolandole, parte di queste informazioni compare in addestramento e rende la prova più facile. Il laboratorio lo misura sul lessico: in media 68,7% di parole già viste contro 65,3%.
</details>

<details><summary>Che cosa vi dice l'intervallo da 59% a 78% delle divisioni casuali?</summary>

Che con un insieme di prova così piccolo il risultato dipende molto da quali righe capitano: una valutazione su poche righe è rumorosa e va presa con cautela.
</details>

## Livello 3 · Esperto

### Il punto di pareggio

Quando conviene un investimento fisso, come un modello locale o un fine-tuning, rispetto a un costo che cresce con l'uso, come le chiamate API? Il ragionamento è quello del punto di pareggio. Se F è il costo fisso, c₁ il costo per unità della strada con investimento e c₂ quello della strada senza, il pareggio è a

N* = F / (c₂ − c₁)

unità, purché c₂ > c₁. Il punto delicato è che c₁ e c₂ devono includere **il tempo di validazione** per unità, che dipende dalla densità di intervento di ciascuna strada. Una strada con F alto e densità più bassa può convenire anche se il calcolo è più caro; una con F basso e densità più alta può non convenire mai. Per un corpus di 120 manoscritti, come quello cui allude il PARAMETRI, N è grande e gli investimenti fissi diventano più ragionevoli: ma solo dopo averne misurato l'effetto sulla densità.

### Fonti indipendenti come strategia

Il lotto 1 ha prodotto un risultato che dialoga con la letteratura sui metodi d'insieme (*ensemble*): con due fonti dai bias allineati, la maggioranza semplice sbagliava in 16 righe su 36; con tre fonti, una delle quali con il bias opposto, non ha prodotto nessuna lezione falsa. È il principio per cui un insieme di classificatori migliora solo se gli errori dei membri sono poco correlati. Per le scelte di questa lezione ne segue un criterio in più: una strada nuova (un modello locale, un modello adattato, un sistema HTR) vale anche per quanto i suoi errori sono **diversi** da quelli delle fonti che già avete. Un modello adattato sulle vostre carte, per esempio, potrebbe avere un bias più vicino all'idioletto del testimone: utile proprio perché diverso dalle sessioni cieche.

### Distillazione e condizioni d'uso

Una tecnica di cui sentirete parlare è la **distillazione**: si addestra un modello piccolo sulle uscite di un modello grande, per ottenere un modello economico che ne imita il comportamento su un compito. Due cautele. Le uscite del modello grande non sono validate: il piccolo imparerebbe anche i suoi errori, compresa la regolarizzazione. E le condizioni d'uso di alcuni servizi chiusi limitano l'uso delle uscite per addestrare altri modelli. Per un progetto di edizione la regola è semplice: si addestra solo su ciò che l'editore ha validato.

### Che cosa dice la ricerca sul confronto fra le strade

I confronti sistematici fra prompting, recupero e fine-tuning sono ancora pochi e dipendono molto dal compito. Due indicazioni ricorrono. Per inserire conoscenze, il recupero tende a battere il fine-tuning (Ovadia e altri, 2023, già citati nella lezione 11.5). Per compiti di correzione di testi prodotti da OCR e HTR, diversi studi recenti hanno provato gli LLM come post-correttori, con risultati variabili secondo la lingua, il periodo e la qualità di partenza: un'indicazione in più che la lettura e la normalizzazione vanno valutate separatamente, come fa il vostro protocollo con i due livelli.

### Letture del livello 3

- Ovadia e altri, *Fine-Tuning or Retrieval? Comparing Knowledge Injection in LLMs*, 2023.
- Dietterich, *Ensemble Methods in Machine Learning*, 2000: perché un insieme migliora solo con errori poco correlati.
- Le guide dei fornitori sull'ottimizzazione dei risultati (per esempio la documentazione di Anthropic sul *prompt engineering* e quella di OpenAI sul fine-tuning), per la raccomandazione di partire dal prompting.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Nel repository: [PARAMETRI](REPO:docs/PARAMETRI.md), *Stato operativo*, paragrafo «Una conseguenza sull'architettura» | 15 min | la distinzione fra lettura e applicazione della norma | quale strada di questa lezione corrisponde a ciascuno dei due livelli? |
| 2 | Nel repository: [note editoriali](REPO:data/trascrizioni/A31_note-editoriali.md), *Che cosa misura la variabilità del livello B, rivisto* | 20 min | lacune e contraddizioni del prompt | quali dei tre difetti si riparano con il prompting, e come? |
| 3 | La documentazione di [Transkribus](https://www.transkribus.org) o di eScriptorium sull'addestramento di modelli HTR | 40 min | quante pagine trascritte servono per addestrare un modello su una mano | quante carte di A 31 servirebbero? |
| 4 | Ovadia e altri, 2023, introduzione e risultati | 40 min | il confronto fra recupero e fine-tuning | il risultato vale anche per comportamenti, o solo per conoscenze? |
| 5 | Dietterich, 2000, sezione 1 (introduzione) | 30 min | la condizione sugli errori dei membri dell'insieme | come si traduce nel criterio di «indipendenza dei bias» del vostro PARAMETRI? |

## Percorsi trasversali che passano da qui

- **L'AI in un progetto di ricerca** (moduli 11 → 12 → 13): è la lezione che trasforma l'ecosistema in decisioni di progetto; il modulo 12 ne riprende i vincoli di governo, e il progetto finale chiede di scrivere una scheda di decisione come quella proposta qui.
- **Misurare e fidarsi** (moduli 1 → 10 → 11): ogni salita di gradino è giustificata da una misura, e la misura vale quanto la separazione fra esempi di lavoro e di prova.

## Laboratorio 11.6 · Decidere, poi misurare

**Che cosa vi serve**: Python 3 e la copia del repository. **Tempo**: un'ora.

### Passo 1. L'albero di decisione

Salvate come `scegli.py` ed eseguite con `python3 scegli.py`. La soglia di 200 esempi validati è un'**ipotesi** dichiarata, non un valore stabilito: va sostituita con quella che giustificherete voi.

```python
# Quale strada? Un albero di decisione esplicito per i problemi di un progetto di edizione.
# Non è un oracolo: rende visibili le domande, nell'ordine in cui conviene porsele.

def scegli(caso):
    motivi = []
    if caso["dati_riservati"]:
        motivi.append("dati riservati: solo modelli eseguiti in locale o con garanzie contrattuali")
    if caso["tipo"] == "lettura":
        return "HTR o modello addestrato sulla mano", motivi + ["è un problema di immagine, non di norma"]
    if caso["tipo"] == "norma" and not caso["prompt_provato"]:
        return "prompting", motivi + ["la norma non è ancora scritta bene: si corregge il prompt"]
    if caso["tipo"] == "conoscenza":
        if caso["documenti_entrano_nel_contesto"]:
            return "documenti nel contesto", motivi + ["entrano interi: niente recupero da sbagliare"]
        return "RAG con citazioni", motivi + ["troppi documenti: si recupera, si cita, si controlla"]
    if caso["esempi_validati"] < 200:
        return "prompting + controllo a valle", motivi + [
            f"solo {caso['esempi_validati']} esempi validati: troppo pochi per adattare un modello"]
    return "fine-tuning (LoRA) su pesi aperti", motivi + [
        "il prompting non basta e ci sono esempi validati sotto la norma vigente"]

casi = {
    "perficione > perfezione al livello B": dict(tipo="norma", prompt_provato=False,
        dati_riservati=False, documenti_entrano_nel_contesto=True, esempi_validati=10),
    "collaboratore chiede come si applica N8": dict(tipo="conoscenza", prompt_provato=True,
        dati_riservati=False, documenti_entrano_nel_contesto=True, esempi_validati=10),
    "Colleggio > collegio al livello B": dict(tipo="norma", prompt_provato=True,
        dati_riservati=False, documenti_entrano_nel_contesto=True, esempi_validati=10),
    "iniziale del toponimo cambia a ogni passata": dict(tipo="lettura", prompt_provato=True,
        dati_riservati=False, documenti_entrano_nel_contesto=True, esempi_validati=10),
}
for nome, caso in casi.items():
    strada, motivi = scegli(caso)
    print(f"{nome}\n  -> {strada}")
    for m in motivi:
        print(f"     · {m}")
```

Uscita:

```
perficione > perfezione al livello B
  -> prompting
     · la norma non è ancora scritta bene: si corregge il prompt
collaboratore chiede come si applica N8
  -> documenti nel contesto
     · entrano interi: niente recupero da sbagliare
Colleggio > collegio al livello B
  -> prompting + controllo a valle
     · solo 10 esempi validati: troppo pochi per adattare un modello
iniziale del toponimo cambia a ogni passata
  -> HTR o modello addestrato sulla mano
     · è un problema di immagine, non di norma
```

Domanda: il valore `esempi_validati=10` conta le facciate validate sotto la *Nota* 1.0. È l'unità di misura giusta per un dataset di fine-tuning?

<details><summary>Risposta</summary>

Solo in parte. Una facciata può dare più esempi (per paragrafo o per riga), ma esempi presi dalla stessa facciata non sono indipendenti, come mostra il passo 4. Un conteggio onesto parla di unità indipendenti, e di parole, come fa già il foglio COPERTURA.
</details>

### Passo 2. Il futuro del caso `Colleggio`

Nel dizionario del caso `"Colleggio > collegio al livello B"` cambiate `esempi_validati=10` in `esempi_validati=300`. Eseguite. Il terzo caso diventa:

```
Colleggio > collegio al livello B
  -> fine-tuning (LoRA) su pesi aperti
     · il prompting non basta e ci sono esempi validati sotto la norma vigente
```

Domanda: il programma ora raccomanda il fine-tuning. Che cosa manca, nell'albero, perché la raccomandazione sia davvero giustificata?

<details><summary>Risposta</summary>

Manca la valutazione: l'albero sale di gradino perché gli esempi ci sono, non perché una misura ha mostrato che il prompting e il controllo a valle non bastano. Andrebbero aggiunte almeno due condizioni: la densità di intervento sulla classe interessata resta sopra θ dopo le correzioni del prompt, e c'è un insieme di prova separato per unità intere su cui confrontare il modello adattato con quello di base.
</details>

Rimettete `10`.

### Passo 3. Un caso vostro

Subito prima del ciclo `for nome, caso in casi.items():` aggiungete:

```python
casi["regesti di un carteggio del Novecento"] = dict(tipo="conoscenza", prompt_provato=True,
    dati_riservati=True, documenti_entrano_nel_contesto=False, esempi_validati=0)
```

Eseguite. In fondo all'uscita compare:

```
regesti di un carteggio del Novecento
  -> RAG con citazioni
     · dati riservati: solo modelli eseguiti in locale o con garanzie contrattuali
     · troppi documenti: si recupera, si cita, si controlla
```

Domanda: quali lezioni del modulo vi servono per realizzare davvero questa strada?

<details><summary>Risposta</summary>

La 11.4 per il recupero e le citazioni; la 11.3, perché la riservatezza richiede probabilmente un modello (e un modello di embedding) eseguito in locale, con la sua memoria e la sua quantizzazione; la 11.1 per scegliere un modello a pesi aperti con una licenza compatibile; la 11.2 se si sceglie invece un servizio con garanzie contrattuali, per stimarne il costo. Il modulo 12 per le questioni di governo dei dati personali.
</details>

### Passo 4. Come si dividono le carte

Salvate come `separa.py` ed eseguite con `python3 separa.py data/trascrizioni/A31_diplomatica.md`.

```python
# Dividere gli esempi fra addestramento e prova: righe mescolate o carte contigue?
# Misura quante parole della prova un modello "a memoria" avrebbe già visto.
import random, re, sys

testo = open(sys.argv[1], encoding="utf-8").read()
testo = testo.split("## Testo")[1]                       # solo il testo, non le convenzioni
carte = re.split(r"\*\*\((frontespizio|c\. \d+[rv])\)\*\*", testo)
righe = []                                               # (carta, riga)
for nome, corpo in zip(carte[1::2], carte[2::2]):
    for riga in corpo.split(" / "):
        parole = re.findall(r"[a-zàèéìòù]+", riga.lower())
        if parole:
            righe.append((nome, parole))
print(f"{len(righe)} righe in {len(set(c for c, _ in righe))} carte")

def copertura(prova, addestramento):
    visto = {p for _, ps in addestramento for p in ps}
    tutte = [p for _, ps in prova for p in ps]
    return 100 * sum(p in visto for p in tutte) / len(tutte), len(tutte)

# a) righe mescolate: il 20% delle righe, prese a caso, va in prova (200 sorteggi)
random.seed(31)
k = len(righe) // 5
risultati = []
for _ in range(200):
    mescolate = righe[:]
    random.shuffle(mescolate)
    risultati.append(copertura(mescolate[:k], mescolate[k:])[0])
print(f"righe mescolate:  già viste in media {sum(risultati) / 200:.1f}% "
      f"(da {min(risultati):.1f}% a {max(risultati):.1f}%)")

# b) carte contigue: ogni coppia di facciate affacciate, a turno, va in prova
nomi = list(dict.fromkeys(c for c, _ in righe))
for i in range(2, len(nomi) - 1, 2):            # 1v-2r, 2v-3r, 3v-4r, 4v-5r
    tenute = {nomi[i], nomi[i + 1]}
    prova = [r for r in righe if r[0] in tenute]
    addestr = [r for r in righe if r[0] not in tenute]
    c, n = copertura(prova, addestr)
    print(f"carte {nomi[i]}–{nomi[i + 1][3:]} in prova: {n:>3} parole, già viste {c:.1f}%")
```

Uscita:

```
131 righe in 10 carte
righe mescolate:  già viste in media 68.7% (da 59.1% a 78.3%)
carte c. 1v–2r in prova: 218 parole, già viste 60.6%
carte c. 2v–3r in prova: 232 parole, già viste 66.8%
carte c. 3v–4r in prova: 216 parole, già viste 72.7%
carte c. 4v–5r in prova: 210 parole, già viste 61.0%
```

Domanda: l'unità cc. 3v–4r ha una copertura più alta della media delle righe mescolate. Contraddice la regola di tenere da parte unità intere?

<details><summary>Risposta</summary>

No. La regola non dice che ogni unità sia più difficile di ogni sorteggio casuale; dice che, in media, mescolare le righe porta in addestramento informazioni legate alla prova. Una singola unità può avere un lessico più comune delle altre. Per questo si valuta su più unità, e si riportano tutte, non la più favorevole.
</details>

### Passo 5. La vostra scheda di decisione

Senza codice. Scegliete uno dei quattro casi del passo 1 e scrivete la scheda di decisione proposta al livello 2: problema, tipo, strade già provate e loro misura, strada scelta, misura di successo, criterio per tornare indietro. Datatela, come fa il PARAMETRI con le sue dichiarazioni.

<details><summary>Un esempio per il caso `Colleggio`</summary>

Problema: nell'unità 6 il modello riduce `Colleggio` a *collegio* al livello B (evento `B-012`), oltre che al livello A (`A-044`); la forma va conservata. Tipo: norma, prior del modello verso la forma standard. Strade provate: la *Nota* (le geminate della scrivente si conservano), la forma nel profilo del testimone (dal lotto 2). Misura attesa dal lotto 2: frequenza delle riduzioni delle forme elencate nel profilo, per modello. Strada scelta: controllo deterministico a valle che confronta, forma per forma e senza distinguere maiuscole, le occorrenze della lista «ciò che si conserva» fra diplomatica validata e uscita B, e segnala ogni scostamento all'editore. Misura di successo: nessuna regolarizzazione delle forme elencate arriva non segnalata alla validazione. Criterio per tornare indietro: il controllo produce più falsi allarmi di quanti interventi faccia risparmiare. Revisione: a fine lotto 2, con la decisione se raccogliere esempi per un fine-tuning.
</details>
