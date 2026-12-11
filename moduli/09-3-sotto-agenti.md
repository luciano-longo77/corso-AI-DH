# Lezione 9.3 · Sotto-agenti: che cosa isolano e che cosa no

**Parte**: Modulo 9 · Architetture e protocolli · lezione 3 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, un'ora · laboratorio, un'ora
**Percorsi**: P3, P4, P1

## Dove eravamo rimasti

Nella lezione precedente abbiamo visto cinque schemi per comporre le chiamate a un modello. Due di essi, la parallelizzazione e l'orchestratore con i suoi lavoratori, hanno bisogno di un ingrediente che finora abbiamo dato per scontato: più istanze del modello che lavorano **separatamente**, ciascuna nel proprio contesto. Abbiamo anche lasciato in sospeso una domanda: perché il protocollo di A 31, nel pilota, ha escluso il voto a maggioranza?

Oggi rispondiamo a entrambe le cose. L'ingrediente si chiama **sotto-agente**. E la risposta alla domanda sta in una distinzione sottile ma decisiva, che è il cuore di questa lezione: un sotto-agente rende indipendente il **contesto**, non gli **errori**.

## Livello 1 · Essenziale

### Partiamo da un collaboratore in archivio

Dovete sapere se dodici buste di un fondo conventuale contengono documenti sulla fondazione del monastero dell'Immaculata Concezione. Potete andare voi, e leggere tutto. Oppure mandate un collaboratore, che legge le dodici buste e vi riporta una relazione di una pagina.

Che cosa avete guadagnato? Tempo e attenzione: la vostra testa non è piena di dodici buste di carte irrilevanti, e potete pensare al quadro generale. Che cosa avete perso? Il dettaglio. Sapete solo ciò che il collaboratore ha ritenuto importante scrivere. E se ha letto male una data, in modo plausibile, voi non avete modo di accorgervene senza rifare il suo lavoro.

Tenete a mente questi due piatti della bilancia. Un sotto-agente è esattamente quel collaboratore.

### Che cos'è un sotto-agente

Un **sotto-agente** (*subagent*) è un'istanza del modello avviata da un agente principale con un compito circoscritto e **un contesto proprio**. All'inizio quel contesto contiene soltanto le istruzioni che il principale gli ha scritto: niente della conversazione precedente, niente dei file già letti dal principale. Il sotto-agente lavora, usa i suoi strumenti, e alla fine restituisce al principale **un solo risultato**, di solito un testo breve.

Ricordate dal modulo 8 che il contesto è l'unica memoria del modello. Allora un sotto-agente è, letteralmente, un modello con un'altra memoria. Tutto quello che legge e pensa resta nel suo contesto, e muore con lui. Al principale arriva solo la relazione finale.

### A che cosa serve: tre usi

1. **Proteggere il contesto del principale.** Le decine di file letti dal sotto-agente non entrano nella finestra del principale, che riceve solo la conclusione. È il collaboratore in archivio: la vostra testa resta libera.
2. **Parallelizzare.** Più sotto-agenti lavorano nello stesso momento, ciascuno su una parte. È il sezionamento della lezione 9.2.
3. **Rendere indipendenti le osservazioni.** Un sotto-agente non vede il lavoro degli altri, quindi non lo copia. Se volete tre letture della stessa riga, tre sotto-agenti vi danno tre letture che non si sono influenzate a vicenda.

### Il terzo uso, nel vostro protocollo

Questo terzo uso lo conoscete già. Aprite le [note editoriali](REPO:data/trascrizioni/A31_note-editoriali.md), tabella «Provenienza e versioni»: per le unità 1-4, Claude ha prodotto le sue passate «in contesti indipendenti (sub-agenti)»; per le unità 5-6, «in chat indipendenti». In entrambi i casi l'obiettivo era lo stesso: che la passata K2 non vedesse la K1, e quindi non la copiasse.

E fin qui tutto bene. Ma adesso viene la domanda vera. Due passate che non si vedono sono due **osservazioni indipendenti**?

### Contesto indipendente non vuol dire errori indipendenti

Pensate a due copisti formati nella stessa bottega. Li mettete in due stanze diverse, ciascuno con lo stesso esemplare. Non si parlano, non si vedono. Eppure, dove l'esemplare ha una grafia insolita, tutti e due tendono a «correggerla» nello stesso modo, perché hanno imparato le stesse abitudini dallo stesso maestro. Le stanze separate impediscono che uno copi dall'altro; non impediscono che sbaglino insieme.

Due sotto-agenti dello stesso modello sono quei due copisti. Il contesto è separato, ma i **pesi**, cioè tutto ciò che il modello ha imparato durante l'addestramento, sono identici. E con i pesi sono identiche le attese, quello che nel modulo 1 abbiamo chiamato il prior: la forma che il modello si aspetta di trovare.

Le vostre note editoriali lo dicono con una frase che vale la pena imparare a memoria: **«Claude K1 e K2 sono una sola osservazione ripetuta»**. Il sotto-agente isola la memoria di lavoro. Non isola le abitudini apprese.

### Che cosa succede al voto

Ecco perché il voto a maggioranza è pericoloso. Il voto funziona se gli errori si disperdono: se una passata sbaglia in un modo e un'altra in un altro, la lezione giusta, che è una sola, vince. Ma se le passate sbagliano **verso la stessa forma**, il voto non corregge l'errore: lo ratifica.

All'unità cc. 3v-4r, livello A, le note registrano che con quattro passate dei due modelli «in **16 righe su 36** la lezione di maggioranza era sbagliata». Un esempio: `fù` per `fu` lo fanno tutte e quattro le passate. E concludono: «una forma di consenso a maggioranza avrebbe prodotto un testo sbagliato in almeno otto punti». Il pilota a K = 2, in cui nessuna lezione viene accolta per voto, è la risposta.

### Vediamolo con una simulazione

Nel laboratorio c'è un programma che simula 2.000 unità da 36 righe. Su una parte delle righe un modello ha una «trappola»: lì la sua attesa lo porta, quasi sempre, alla stessa forma sbagliata. Sulle altre righe sbaglia raramente e a caso. Le probabilità le ho scelte io, non sono misurate su A 31; ma il meccanismo è quello. Ecco tre passate messe ai voti in due modi:

| | una passata giusta | maggioranza giusta | maggioranza sbagliata | nessuna maggioranza |
|---|---|---|---|---|
| tre passate dello stesso modello | 65,3% | 68,4% | **29,5%** | 2,1% |
| tre famiglie con attese diverse | 65,6% | 72,7% | **0,0%** | 27,3% |

Leggete con calma. Con lo stesso modello, il voto quasi non migliora una passata singola, e in tre righe su dieci si forma una maggioranza **sbagliata**: è l'errore che il voto ratifica. Con tre famiglie di modelli che sbagliano in direzioni diverse, la maggioranza sbagliata scompare del tutto. Non è che si ottenga sempre la risposta giusta: in più di un quarto delle righe il voto **si blocca**, perché non c'è maggioranza. Ma un blocco non è un errore: è un segnale che quella riga va all'editore.

### Lo stesso, sul vostro testimone

E sapete che cosa dicono le note all'unità cc. 4v-5r, con tre fonti di cui una, la sessione a contesto esteso, sbaglia nel verso opposto alle altre? Che sulle 11 righe non unanimi la maggioranza «sarebbe stata giusta in 8 e in 3 non si sarebbe formata affatto», «nessuna lezione falsa». Esattamente il comportamento della seconda riga della tabella. La conclusione delle note è la stessa di questa lezione: **la variabile decisiva non è K, è l'indipendenza dei bias fra le fonti**.

### Il costo del sotto-agente: il riassunto

Torniamo al collaboratore in archivio. Il principale riceve una relazione, e ogni relazione perde informazione. Se il sotto-agente sbaglia in modo plausibile, il principale non lo vede. Per questo i sistemi ben progettati chiedono ai sotto-agenti risultati **verificabili**: non «nella busta 7 c'è un documento sulla fondazione», ma «busta 7, fascicolo 3, c. 12r, prima riga: ...». Un percorso di file, un numero di riga, una citazione esatta. Il principale, o voi, potete controllare il punto senza rifare tutto il lavoro.

### Verifica

<details><summary>Che cosa contiene il contesto di un sotto-agente quando parte?</summary>

Solo le istruzioni che il principale gli ha scritto. Non contiene la conversazione del principale, né i file che il principale ha già letto, né il lavoro degli altri sotto-agenti.
</details>

<details><summary>Perché «Claude K1 e K2 sono una sola osservazione ripetuta», anche se le passate sono in contesti indipendenti?</summary>

Perché il contesto indipendente impedisce che una passata copi l'altra, ma le due passate usano gli stessi pesi, cioè le stesse attese apprese in addestramento. Dove l'attesa porta a una forma sbagliata, sbagliano insieme.
</details>

<details><summary>Nella simulazione, con tre famiglie dalle attese diverse, il voto si blocca in più di un quarto delle righe. È un difetto?</summary>

No: è un segnale utile. Il blocco indica le righe in cui le fonti non concordano, che sono quelle da mandare all'editore. Un voto che si blocca è meglio di un voto che forma con sicurezza una maggioranza sbagliata.
</details>

### Riepilogo in cinque righe

1. Un sotto-agente è un'istanza del modello con un contesto proprio, che restituisce solo un risultato finale.
2. Serve a proteggere il contesto del principale, a parallelizzare, a rendere indipendenti le osservazioni.
3. Ma l'indipendenza del contesto non è indipendenza degli errori: stessi pesi, stesse attese.
4. Il voto corregge errori dispersi e ratifica errori allineati; la variabile decisiva è l'indipendenza dei bias.
5. Il riassunto del sotto-agente perde informazione: chiedete risultati verificabili.

## Livello 2 · Approfondito

### Il contesto risparmiato, e quello speso

Facciamo i conti sul primo uso. Un esempio costruito: il principale deve esaminare 12 file da 3.000 token ciascuno. Se li legge lui, nel suo contesto entrano 36.000 token. Se delega a 12 sotto-agenti, ciascuno riceve istruzioni da 400 token e restituisce un riassunto da 300: nel contesto del principale entrano 12 × (400 + 300) = 8.400 token. Quattro volte meno.

Ma i sotto-agenti, i file, li leggono comunque. In totale si elaborano 8.400 token nel principale più 12 × (400 + 3.000) nei sotto-agenti: 49.200 token, più dei 36.000 della lettura diretta. **La delega non fa risparmiare: sposta il costo** dal contesto del principale, dove pesa sulla qualità, ai contesti dei sotto-agenti, dove pesa solo sul conto. Anthropic, nel resoconto sul proprio sistema di ricerca multi-agente, riporta che un sistema del genere consuma circa quindici volte i token di una conversazione semplice.

### Le istruzioni sono tutto ciò che il sotto-agente sa

Il sotto-agente parte vuoto. Quindi le istruzioni del principale devono contenere tutto: che cosa fare, su quale materiale, in quale formato restituire il risultato, entro quali limiti, che cosa **non** fare. Se il principale scrive «controlla le passate dell'unità 7», il sotto-agente non sa quale norma applicare, dove sono i file, che cosa contare come divergenza.

È un problema che conoscete benissimo: è il problema del Prompt B. Le note editoriali, all'unità cc. 3v-4r, concludono che «la variabilità al livello B non misura il modello: misura i buchi del prompt». Lo stesso vale per un sotto-agente: dove le istruzioni tacciono, i sotto-agenti divergono anche da sé stessi.

C'è anche una critica autorevole all'uso disinvolto dei sotto-agenti. Il gruppo che sviluppa l'agente Devin, in un testo intitolato *Don't Build Multi-Agents* (Cognition, 2025), sostiene che sotto-agenti che lavorano in parallelo senza condividere il contesto prendono decisioni implicite incompatibili, e che i risultati, ricomposti, non stanno insieme. La loro raccomandazione è preferire, di norma, un agente unico che lavora in sequenza con tutto il contesto; i sotto-agenti accettabili sono quelli a cui si affida una domanda ben delimitata, da leggere e riferire, non la costruzione di pezzi che devono combaciare.

### Nel vostro lavoro: le fonti scelte per la direzione del bias

Le note dell'unità cc. 4v-5r contengono un risultato che va oltre i sotto-agenti, e che riguarda il modulo 8: l'**inversione del bias**. Le passate cieche, che sono sotto-agenti o chat senza storia, hanno l'attesa della lingua standard: `Collegio` per `Colleggio`, `perfezione` per `perficione`. La sessione primaria a contesto esteso, piena di materiale sul testimone, ha l'attesa opposta, l'idioletto del testimone: `Ygnatio` per `Ignatio`, `Compagnia` per `compagnia`. Le note lo dicono così: «l'attesa che prevale sull'immagine. Il contesto non lo elimina, ne inverte il verso».

Per chi progetta, la conseguenza è precisa. Un sotto-agente cieco non è neutro: ha il bias del modello nudo. Una sessione ricca non è neutra: ha il bias del contesto. Scegliere le fonti di un loop vuol dire scegliere **direzioni di errore** diverse. È ciò che il lotto 2 dichiara in [PARAMETRI](REPO:docs/PARAMETRI.md): tre fonti al livello A, «la variabile decisiva è l'indipendenza dei bias».

### Verifica

<details><summary>Se la delega a sotto-agenti aumenta i token totali, perché conviene?</summary>

Perché il contesto del principale resta piccolo e pertinente, e un contesto piccolo si usa meglio (modulo 8). Si paga in token per guadagnare in qualità del lavoro del principale. Se il compito non ne ha bisogno, non conviene.
</details>

<details><summary>Che cosa ha in comune il problema delle istruzioni ai sotto-agenti con il Prompt B?</summary>

In entrambi i casi il modello sa solo ciò che il testo delle istruzioni gli dice. Dove le istruzioni tacciono o si contraddicono, le esecuzioni divergono: la variabilità misura i buchi delle istruzioni.
</details>

<details><summary>Perché la sessione a contesto esteso non è un «correttore» delle passate cieche?</summary>

Perché ha un bias proprio, opposto: produce più irregolarità di quante ce ne siano sulla pagina. Le note la trattano come una terza fonte da dichiarare come parte in causa, utile proprio perché sbaglia in un'altra direzione.
</details>

## Livello 3 · Esperto

### Quante osservazioni valgono n passate correlate

C'è una formula classica che rende precisa la frase delle note. Supponete di avere n passate, ciascuna con un errore di varianza σ², e che fra due passate qualsiasi la correlazione degli errori sia ρ. La varianza dell'errore medio è:

Var = σ² · ( ρ + (1 − ρ) / n )

Se ρ = 0, passate indipendenti, la varianza scende come 1/n: più passate, più precisione. Se ρ = 1, passate perfettamente correlate, la varianza resta σ² qualunque sia n. Si definisce allora il **numero effettivo di osservazioni**:

n_eff = n / ( 1 + (n − 1) · ρ )

Con ρ = 1, n_eff = 1 per qualunque n: «una sola osservazione ripetuta». Con ρ = 0,5 e n = 5, n_eff = 5 / 3, meno di due osservazioni. È la stessa formula che si usa in statistica per i campioni a grappolo, e spiega perché aggiungere passate dello stesso modello renda così poco.

### Il teorema della giuria, e la sua ipotesi

Il voto a maggioranza ha una giustificazione antica: il **teorema della giuria di Condorcet** (1785). Se ogni giurato ha probabilità p > 0,5 di avere ragione, e i giurati sono indipendenti, la probabilità che la maggioranza abbia ragione cresce con il numero dei giurati e tende a 1. Con tre giurati e p = 0,7 è p³ + 3p²(1 − p) = 0,784; il laboratorio lo verifica.

Ma il teorema ha due ipotesi, e i modelli le violano entrambe nelle righe difficili. L'indipendenza, come abbiamo visto. E p > 0,5: su una riga-trappola la probabilità che una passata abbia ragione è bassa, e allora il teorema si rovescia, e più giurati rendono **più probabile** la maggioranza sbagliata. Il laboratorio vi fa vedere un caso in cui il voto di tre passate dello stesso modello è peggiore di una passata sola.

### Che cosa dice la ricerca

Kim e altri, *Correlated Errors in Large Language Models* (2025), hanno misurato su larga scala quanto modelli diversi sbaglino le stesse domande dando la stessa risposta sbagliata. Hanno trovato una correlazione sostanziale, più forte fra modelli dello stesso sviluppatore e fra modelli più accurati. Per voi è un avvertimento: anche due famiglie diverse possono condividere le stesse attese, come mostra `fù` per `fu` in tutte le passate di Claude e di Gemini. Nella simulazione del laboratorio è la riga «tre famiglie, stessa forma attesa»: la maggioranza sbagliata torna al 18%.

### Progettare il ritorno del sotto-agente

Un'ultima indicazione tecnica. Il risultato di un sotto-agente conviene chiederlo **strutturato**: un formato fisso (per esempio JSON con campi obbligatori), con per ogni affermazione il riferimento che la rende verificabile. Il principale può allora controllare in codice che i campi ci siano e che i riferimenti esistano, che è un gate nel senso della lezione 9.2. È lo stesso principio del vostro log a dodici campi, con i vocabolari chiusi: ciò che ha una struttura si controlla, ciò che è prosa si può solo rileggere.

### Letture del livello 3

- Anthropic, *How we built our multi-agent research system*, 2025: sotto-agenti per la ricerca in ampiezza, istruzioni, costi.
- Cognition (W. Yan), *Don't Build Multi-Agents*, 2025: la critica, con l'argomento della condivisione del contesto.
- Kim e altri, *Correlated Errors in Large Language Models*, 2025.
- Sul numero effettivo di osservazioni: qualunque manuale di campionamento, alla voce «effetto del disegno» (*design effect*).

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | [Note editoriali](REPO:data/trascrizioni/A31_note-editoriali.md), «L'inversione del bias e l'indipendenza delle fonti» | 30 min | la tabella delle attese e il confronto fra unità 5 e 6 | perché il voto all'unità 6 non ha prodotto lezioni false? |
| 2 | Anthropic, [*How we built our multi-agent research system*](https://www.anthropic.com/engineering/multi-agent-research-system) | 40 min | come il principale scrive le istruzioni ai sotto-agenti | quali elementi delle loro istruzioni mancherebbero in «controlla l'unità 7»? |
| 3 | Cognition, [*Don't Build Multi-Agents*](https://cognition.ai/blog/dont-build-multi-agents) | 25 min | l'esempio dei pezzi che non combaciano | in quali compiti del vostro progetto il rischio non si pone? |
| 4 | Kim e altri, 2025, introduzione e figure principali | 40 min | come misurano la correlazione degli errori | come misurereste la correlazione fra Claude e Gemini sul vostro log? |
| 5 | [PARAMETRI](REPO:docs/PARAMETRI.md), lotto 2, «Fonti» | 15 min | la motivazione delle tre fonti | è una scelta di K o una scelta di bias? |

## Percorsi trasversali che passano da qui

- **Capire perché il modello regolarizza e allucina** (moduli 1 → 5 → 6 → 9): qui la regolarizzazione verso la forma attesa diventa un problema di architettura, perché si ripete identica in tutte le passate dello stesso modello.
- **Costruire un agente per la trascrizione** (moduli 7 → 8 → 9): i sotto-agenti sono il modo in cui un agente protegge il proprio contesto, e il modo in cui il vostro loop ottiene passate separate.
- **Misurare e fidarsi** (moduli 9 → 10): il numero effettivo di osservazioni e i limiti del voto preparano la valutazione dell'accordo nel modulo 10.

## Laboratorio 9.3 · Quando il voto aiuta e quando ratifica

**Che cosa vi serve**: Python 3. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Copiate il programma in `voto_indipendenza.py` ed eseguitelo.

```python
# Sotto-agenti, voto a maggioranza e indipendenza degli errori.
# Simulazione costruita: 36 righe per unità, come le unità di A 31,
# ma probabilità scelte a mano, non misurate.
import random
from collections import Counter

RIGHE = 36
Q_TRAPPOLA = 0.30     # quota di righe in cui il prior di una famiglia "attende" una forma sbagliata
P_ERR_TRAPPOLA = 0.90 # su quelle righe la passata cade nella forma attesa
P_ERR_CASO = 0.10     # sulle altre righe sbaglia ogni tanto, in modo casuale

def unita(rng, famiglie):
    """Per ogni famiglia di modelli, l'insieme delle righe-trappola di questa unità."""
    return {f: {i for i in range(RIGHE) if rng.random() < Q_TRAPPOLA} for f in famiglie}

def passata(rng, trappole_famiglia, forma_attesa):
    lezioni = []
    for i in range(RIGHE):
        if i in trappole_famiglia and rng.random() < P_ERR_TRAPPOLA:
            lezioni.append(forma_attesa)             # lo stesso errore, sempre
        elif rng.random() < P_ERR_CASO:
            lezioni.append(f"svista{rng.randint(1, 50)}")  # errore casuale
        else:
            lezioni.append("giusta")
    return lezioni

def voto(lezioni):
    (forma, n), = Counter(lezioni).most_common(1)
    if n <= len(lezioni) // 2:              # serve più della metà dei voti
        return "nessuna maggioranza"
    return "giusta" if forma == "giusta" else "sbagliata"

def esperimento(nome, famiglie_delle_passate, attesa_comune=False, prove=2000, seme=1):
    rng = random.Random(seme)
    esiti, singola = Counter(), 0
    for _ in range(prove):
        trappole = unita(rng, dict.fromkeys(famiglie_delle_passate))   # ordine stabile
        # attesa_comune: tutte le famiglie, se sbagliano, sbagliano verso la stessa forma
        passate = [passata(rng, trappole[f], "attesa" if attesa_comune else "attesa_" + f)
                   for f in famiglie_delle_passate]
        singola += sum(l == "giusta" for l in passate[0])
        for i in range(RIGHE):
            esiti[voto([p[i] for p in passate])] += 1
    tot = prove * RIGHE
    print(f"{nome:31s} una passata {singola / tot:5.1%} | maggioranza giusta "
          f"{esiti['giusta'] / tot:5.1%}  sbagliata {esiti['sbagliata'] / tot:5.1%}  "
          f"assente {esiti['nessuna maggioranza'] / tot:5.1%}")

esperimento("3 passate, stesso modello", ["C", "C", "C"])
esperimento("3 famiglie, attese diverse", ["C", "G", "X"])
esperimento("3 famiglie, stessa forma attesa", ["C", "G", "X"], attesa_comune=True)
esperimento("2 dello stesso + 1 diverso", ["C", "C", "G"])

p = 0.70
print(f"\nformula per passate indipendenti, p = {p}: "
      f"p³ + 3p²(1−p) = {p**3 + 3 * p**2 * (1 - p):.3f}")

# Quanto contesto risparmia il principale delegando a sotto-agenti?
FILE, TOKEN_FILE, TOKEN_RIASSUNTO, TOKEN_ISTRUZIONI = 12, 3000, 300, 400
diretto = FILE * TOKEN_FILE
delegato = FILE * (TOKEN_ISTRUZIONI + TOKEN_RIASSUNTO)
print(f"\ncontesto del principale: legge tutto {diretto} token, "
      f"delega a {FILE} sotto-agenti {delegato} token")
print(f"token elaborati in totale con la delega: {delegato + FILE * (TOKEN_ISTRUZIONI + TOKEN_FILE)}")
```

Dovete ottenere:

```
3 passate, stesso modello       una passata 65.3% | maggioranza giusta 68.4%  sbagliata 29.5%  assente  2.1%
3 famiglie, attese diverse      una passata 65.6% | maggioranza giusta 72.7%  sbagliata  0.0%  assente 27.3%
3 famiglie, stessa forma attesa una passata 65.6% | maggioranza giusta 72.7%  sbagliata 18.0%  assente  9.4%
2 dello stesso + 1 diverso      una passata 65.7% | maggioranza giusta 68.5%  sbagliata 24.2%  assente  7.3%

formula per passate indipendenti, p = 0.7: p³ + 3p²(1−p) = 0.784

contesto del principale: legge tutto 36000 token, delega a 12 sotto-agenti 8400 token
token elaborati in totale con la delega: 49200
```

Domanda: nella terza riga le famiglie sono diverse, eppure il 18% delle righe ha una maggioranza sbagliata. Che cosa simula questa riga, nel vostro testimone?

<details><summary>Risposta</summary>

Il caso in cui modelli di famiglie diverse condividono la stessa attesa, come `fù` per `fu`, prodotto da tutte e quattro le passate di Claude e di Gemini all'unità cc. 3v-4r. Cambiare famiglia aiuta solo se cambia anche la direzione dell'errore.
</details>

### Passo 2. Togliete le trappole

Cambiate `Q_TRAPPOLA = 0.30` in `Q_TRAPPOLA = 0.0` e `p = 0.70` in `p = 0.90`. Ora restano solo errori casuali, con una passata giusta circa nove volte su dieci. Tutte e quattro le righe devono dare una passata intorno all'`89.9%` e una maggioranza giusta intorno al `97.2%`-`97.3%`, e la formula deve dare `0.972`. Domanda: perché ora le quattro configurazioni si equivalgono?

<details><summary>Risposta</summary>

Perché senza trappole non c'è più nulla che renda correlati gli errori: ogni svista è casuale e indipendente, e la famiglia del modello non conta. È il caso del teorema di Condorcet, e la simulazione coincide con la formula.
</details>

### Passo 3. Solo trappole

Rimettete i valori originali, poi cambiate `P_ERR_CASO = 0.10` in `P_ERR_CASO = 0.0`: ora le passate sbagliano soltanto sulle trappole. Nella prima riga dovete leggere `una passata 72.9% | maggioranza giusta 70.7%  sbagliata 29.3%`. Domanda: come è possibile che il voto di tre passate sia peggiore di una passata sola?

<details><summary>Risposta</summary>

Su una riga-trappola ogni passata dello stesso modello sbaglia con probabilità 0,9: lì p è molto sotto 0,5, e il teorema della giuria si rovescia. La maggioranza sbaglia più spesso della singola passata, perché basta che due su tre cadano nella trappola. Quando gli errori sono tutti sistematici, ripetere lo stesso modello e votare peggiora le cose.
</details>

### Passo 4. Più passate dello stesso modello

Rimettete i valori originali e aggiungete in fondo alle chiamate di `esperimento` queste due righe:

```python
esperimento("5 passate, stesso modello", ["C"] * 5)
esperimento("5 famiglie, attese diverse", ["C", "G", "X", "Y", "Z"])
```

Dovete leggere:

```
5 passate, stesso modello       una passata 65.9% | maggioranza giusta 70.0%  sbagliata 29.4%  assente  0.7%
5 famiglie, attese diverse      una passata 65.7% | maggioranza giusta 77.6%  sbagliata  0.0%  assente 22.4%
```

Domanda: confrontate con le prime due righe del passo 1. Che cosa hanno comprato le due passate in più, nei due casi?

<details><summary>Risposta</summary>

Con lo stesso modello quasi niente: la maggioranza sbagliata resta al 29%, perché le passate in più ripetono le stesse trappole. Con famiglie diverse la maggioranza giusta sale dal 72,7% al 77,6% e i blocchi scendono: ogni fonte nuova porta informazione nuova. È il numero effettivo di osservazioni del livello 3, visto all'opera.
</details>

### Passo 5. Calcolate il numero effettivo

Senza programma: con n = 5 passate e correlazione ρ = 0,8, quante osservazioni indipendenti valgono? E con ρ = 0,2?

<details><summary>Risposta</summary>

n_eff = 5 / (1 + 4 · 0,8) = 5 / 4,2, circa 1,2. Con ρ = 0,2: 5 / 1,8, circa 2,8. Cinque passate molto correlate valgono poco più di una; cinque passate poco correlate valgono quasi tre.
</details>

### Passo 6. Scrivete le istruzioni per un sotto-agente

Scrivete, come se doveste affidarlo a un sotto-agente, il compito «confronta le due passate Claude dell'unità cc. 5v-6r al livello A e segnala le righe divergenti». Il sotto-agente parte vuoto: deve trovare nelle istruzioni dove sono i file, che cosa conta come divergenza, in che formato restituire il risultato, che cosa non deve fare. Poi date il testo a un modello in una chat nuova, senza altro contesto, e guardate se riesce a eseguirlo o se vi fa domande.

<details><summary>Che cosa osservare</summary>

Le istruzioni buone indicano: i percorsi dei due file; che la divergenza si conta riga per riga, carattere per carattere, marcatori compresi; che non si decide quale lezione sia giusta; che il risultato è un elenco con numero di riga e le due lezioni affiancate. Ogni domanda che il modello vi fa è un buco delle istruzioni, come le divergenze del livello B sono i buchi del Prompt B.
</details>
