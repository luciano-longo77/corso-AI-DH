# Lezione 5.6 · Ricompense verificabili e modelli che ragionano

**Parte**: Modulo 5 · Addestrare un LLM · lezione 6 di 6
**Durata**: livello 1, 35 minuti · livello 2, 40 minuti · livello 3, 45 minuti · laboratorio, un'ora
**Percorsi**: P1, P4, P3

## Dove eravamo rimasti

Nella lezione precedente abbiamo visto il modello imparare dai giudizi. Abbiamo visto che il metodo funziona, e che ha un punto debole che non si può eliminare: il modello impara ciò che il giudice premia. Se il giudice non ha l'immagine, premia la riga senza buchi, e il modello impara a riempire i buchi.

Viene naturale una domanda: esistono compiti in cui il giudice non può sbagliare? Sì. Sono i compiti in cui la risposta si può **verificare**: un conto torna o non torna, un programma passa i suoi test o non li passa. Su questi compiti, negli ultimi anni, si è aperta una fase nuova dell'addestramento, quella che ha prodotto i cosiddetti **modelli di ragionamento**. È l'ultima fase del nostro percorso, e chiude il modulo con una lezione che vi servirà per tutta la Parte II del corso: più passate e più ragionamento aiutano moltissimo quando c'è un verificatore, e molto meno, a volte per niente, quando non c'è.

## Livello 1 · Essenziale

### Un giudice che non si può ingannare

Torniamo all'apprendimento per rinforzo della lezione 5.5, e cambiamo il giudice. Invece di un modello di ricompensa che imita persone, mettiamo un **controllo automatico**. Diamo al modello un problema di matematica di cui conosciamo il risultato: la ricompensa è 1 se la risposta finale coincide, 0 se no. Diamo un compito di programmazione: la ricompensa è 1 se il codice passa i test, 0 se no.

Questo giudice ha due proprietà preziose. Non ha gusti: non preferisce le risposte fluide o sicure di sé, guarda solo il risultato. E non si inganna con la forma: una risposta elegante e sbagliata prende zero. Si parla allora di **ricompense verificabili** (*verifiable rewards*).

### Che cosa nasce da questo addestramento

Il modello prova a risolvere moltissimi problemi. Su ciascuno produce, prima della risposta, un testo di lavoro: passaggi intermedi, tentativi, controlli. Questo testo si chiama **catena di pensiero** (*chain of thought*). Nessuno valuta la catena, solo il risultato finale. Ma le catene che portano al risultato giusto vengono rinforzate, e quelle che portano al risultato sbagliato indebolite.

Ed ecco il fatto sorprendente. Nel tempo, il modello sviluppa da solo delle strategie: scompone il problema, controlla i passaggi, si accorge di un errore e torna indietro, prova un'altra strada. Le catene diventano più lunghe. Nel 2024 OpenAI ha presentato la serie o1, i primi modelli descritti pubblicamente come addestrati in questo modo. Nel 2025 il laboratorio cinese DeepSeek ha descritto in un articolo dettagliato come un modello addestrato con questo solo tipo di rinforzo, partendo da un modello di base, avesse cominciato spontaneamente a scrivere ragionamenti più lunghi e a ricontrollare i propri passaggi.

### Pensare più a lungo

Ne nasce un'idea nuova, che si chiama **calcolo al momento dell'inferenza** (*test-time compute*). Fino a qui, per avere un modello più bravo, bisognava addestrarne uno più grande: la lezione 5.3. Adesso c'è una seconda strada: lasciare che lo stesso modello «pensi» più a lungo su un problema difficile, scrivendo una catena più lunga, o provando più soluzioni e scegliendo la migliore. Su problemi con una risposta controllabile il guadagno è grande.

### Due modi di usare più tentativi

Fermiamoci su quest'ultimo punto, «provare più soluzioni e scegliere la migliore», perché è qui che la lezione vi riguarda direttamente. Ci sono due modi di scegliere.

Il primo è **con un verificatore**. Si fanno più tentativi e si tiene quello che il controllo automatico approva. Basta che uno solo sia giusto.

Il secondo è **a maggioranza**. Si fanno più tentativi e si tiene la risposta più frequente. Non serve un verificatore, ma serve un'ipotesi: che gli errori delle diverse passate vadano in direzioni diverse, e che quindi si disperdano, mentre la risposta giusta si accumula.

Nel laboratorio di oggi c'è un programma che calcola esattamente quanto rende ciascuno dei due metodi. Immaginiamo una parola difficile, la nostra `segne`, che una singola passata legge bene il 40% delle volte. Ecco che cosa succede aumentando le passate:

| passate | con verificatore | maggioranza, errori sparsi | maggioranza, errori allineati |
|---|---|---|---|
| 1 | 40% | 40% | 40% |
| 5 | 92% | 45% | 32% |
| 9 | 99% | 59% | 31% |

Leggete le tre colonne una alla volta.

Con un verificatore, nove passate danno il 99%. È il mondo della matematica e del codice.

A maggioranza, con errori sparsi, cioè quando ogni passata sbaglia a modo suo, *segno*, *segni*, *sogne*, *segue*, la risposta giusta emerge lentamente: dal 40% al 59% con nove passate. Funziona, ma costa.

A maggioranza, con errori **allineati**, cioè quando le passate tendono tutte verso lo stesso errore, la forma attesa *segno*, succede l'opposto: **più passate fate, più la maggioranza sbaglia**. Dal 40% si scende al 31%. Il voto non corregge l'errore: lo ratifica.

### La trascrizione non ha un verificatore

Ora la domanda che conta. Qual è il verificatore della trascrizione diplomatica di A 31? L'immagine e la norma editoriale. E chi le confronta? Voi. Non esiste un programma che controlli automaticamente se a c. 4r c'è scritto `segne` o *segno*. Questo ha due conseguenze.

La prima: l'addestramento con ricompense verificabili, che ha reso i modelli così bravi in matematica, non ha avuto a disposizione un segnale altrettanto pulito per la lettura dei manoscritti. Le capacità che ha sviluppato, scomporre, controllare, applicare regole in ordine, si trasferiscono in parte, ma non riguardano la vista.

La seconda: **pensare più a lungo non fa vedere meglio un inchiostro sbiadito**. Il ragionamento lavora su ciò che il modello ha già estratto dall'immagine. Se l'informazione visiva è ambigua, altri passaggi di ragionamento possono solo scegliere fra le ipotesi, e spesso scelgono quella più probabile in astratto, cioè quella del prior. Dove invece il compito è applicare una norma scritta, come al livello B, il ragionamento aiuta molto.

### Il modulo in una tabella

Siamo alla fine del modulo, e possiamo mettere in fila le fasi con le loro impronte.

| fase | che cosa insegna | impronta tipica nel vostro lavoro |
|---|---|---|
| pre-addestramento | le frequenze della lingua e dei fatti: il prior | la forma attesa al posto della vergata: *segno* per `segne`, `fù` per `fu`; l'identificazione nota al posto del toponimo scritto |
| affinamento supervisionato | il formato e lo stile dell'assistente | preamboli e commenti; risposte sempre complete, dubbio raro |
| preferenze | ciò che il giudice premia | lacune riempite con la parola plausibile; sicurezza non calibrata |
| ricompense verificabili | ragionare dove il risultato si controlla | applicazione accurata delle norme scritte; nessun aiuto dove il problema è percettivo |

### Verifica

<details><summary>Che cos'è una ricompensa verificabile, e perché è più affidabile di un modello di ricompensa?</summary>

È una ricompensa data da un controllo automatico del risultato, come il confronto con la soluzione di un problema o l'esito dei test di un programma. Non ha preferenze di stile e non si lascia convincere da una risposta ben scritta ma sbagliata.
</details>

<details><summary>Perché, con errori allineati, più passate a maggioranza peggiorano il risultato?</summary>

Perché la lezione sbagliata più frequente, la forma attesa, raccoglie più voti di quella giusta in ogni passata. Aumentando le passate la legge dei grandi numeri rende sempre più probabile che vinca proprio lei.
</details>

<details><summary>Perché ragionare più a lungo aiuta poco a leggere un passo sbiadito?</summary>

Perché il ragionamento lavora sulle informazioni già estratte dall'immagine. Se l'immagine non distingue due letture, il ragionamento può solo scegliere fra di esse, e tende a scegliere la più probabile secondo il prior.
</details>

### Riepilogo in cinque righe

1. Dove la risposta si può controllare, l'apprendimento per rinforzo usa un giudice che non si inganna.
2. Da questo addestramento nascono catene di ragionamento lunghe, con controlli e ripensamenti.
3. Più calcolo al momento dell'inferenza aiuta molto se c'è un verificatore.
4. Senza verificatore, il voto a maggioranza funziona solo se gli errori sono indipendenti; se sono allineati, li ratifica.
5. Nella trascrizione il verificatore siete voi: il ragionamento aiuta ad applicare le norme, non a vedere.

## Livello 2 · Approfondito

### I numeri del laboratorio

Con il verificatore la formula è semplice: la probabilità che tutte le n passate sbaglino è 0,6 elevato alla n, e quindi la probabilità di avere almeno una passata giusta è 1 − 0,6ⁿ. Con cinque passate, 1 − 0,078 = 92%.

La maggioranza è più delicata, e il programma la calcola esattamente, enumerando tutte le combinazioni di voti. Notate un dettaglio della tabella completa che vedrete nel laboratorio: con tre passate e errori sparsi la maggioranza scende al 35%, *sotto* la passata singola. Perché? Perché con tre passate capita spesso che escano tre lezioni diverse, o una giusta e due sbagliate diverse: nessuna maggioranza, e il programma, onestamente, non decide. È la ragione per cui, con il voto, servono molte passate prima di guadagnare qualcosa.

Nel laboratorio sposterete poi l'equilibrio degli errori allineati. Se l'attrazione della forma attesa è più forte, 60% contro 30% per la giusta, la maggioranza scende dal 30% al 12% con nove passate. Se invece la giusta è la forma più frequente in ogni passata, 60% contro 30%, la maggioranza sale dal 60% al 79%. Il voto amplifica ciò che ogni passata fa più spesso. Se questo è giusto, lo rende più giusto; se è sbagliato, lo rende più sbagliato.

### Le unità 5 e 6 di A 31

Le [note editoriali](REPO:data/trascrizioni/A31_note-editoriali.md) contengono la versione reale di questo esperimento, ed è una delle pagine più istruttive di tutto il vostro lavoro.

All'unità cc. 3v-4r, livello A, quattro passate di due modelli. In **16 righe su 36** la lezione di maggioranza era sbagliata. In 3 righe nessuna passata aveva ragione. Le note concludono: «Una forma di consenso a maggioranza avrebbe prodotto un testo sbagliato in almeno otto punti». È la terza colonna della tabella: i due modelli regolarizzavano entrambi verso lo standard, e i loro errori si allineavano.

All'unità cc. 4v-5r si aggiunge una terza fonte, una sessione con contesto esteso sull'idioletto del testimone, e il quadro cambia. Questa fonte sbaglia nel verso opposto: produce più irregolarità di quante ce ne siano sulla pagina, `Ygnatio` per `Ignatio`. Su 11 righe non unanimi la maggioranza sarebbe stata giusta in 8, e nelle altre 3 non si sarebbe formata: nessuna lezione falsa. Le note ne danno la ragione esatta: «La ragione non è il numero delle passate, è la direzione dei bias». È la seconda colonna della tabella: errori sparsi, che si disperdono invece di sommarsi.

E c'è un dettaglio che il calcolo spiega da solo: il protocollo usa un numero **pari** di passate, K = 2, in cui nessuna lezione viene accolta per voto. Il voto è sostituito dalla verifica, cioè dall'editore che guarda l'originale. In termini di questa lezione: avendo a disposizione un verificatore, non c'è motivo di affidarsi alla maggioranza.

### Dove il ragionamento serve

La stessa unità cc. 3v-4r offre il contrasto fra i due livelli. Al livello A, lettura dall'immagine, le due passate di Claude divergono fra loro in 16 righe su 36. Al livello B, applicazione della norma, le quattro passate divergono da 1 a 3 punti su 216 parole, e tutte le divergenze cadono dove il Prompt B non prescrive. Le note lo dicono così: «La variabilità al livello B non misura il modello: misura i buchi del prompt».

È il quadro della lezione. Dove c'è una norma scritta, i modelli applicano regole in ordine, gestiscono eccezioni, si comportano quasi come un verificatore di sé stessi: è il terreno su cui l'addestramento al ragionamento ha lavorato. Dove c'è da vedere, la variabilità è alta e il prior decide.

### Il ragionamento scritto non è un verbale

Un'ultima cautela. La catena di pensiero che un modello mostra non è necessariamente il resoconto fedele di come ha preso la decisione. Diversi studi, fra cui uno di Anthropic del 2025 intitolato *Reasoning Models Don't Always Say What They Think*, hanno mostrato che i modelli possono usare un'informazione, per esempio un suggerimento inserito nella domanda, senza menzionarla nel ragionamento. Se un modello vi spiega perché ha letto `segne` invece di *segno*, la spiegazione può essere plausibile e non corrispondere a ciò che è successo dentro. Usate il ragionamento come materiale da controllare, non come prova.

### Verifica

<details><summary>Perché con tre passate e errori sparsi la maggioranza fa peggio di una passata sola?</summary>

Perché spesso le tre passate danno tre lezioni diverse, o una giusta e due sbagliate diverse, e allora non c'è maggioranza. Nel conto i pareggi non decidono, e la probabilità di una maggioranza giusta scende sotto quella della singola passata.
</details>

<details><summary>Perché all'unità cc. 4v-5r la maggioranza non avrebbe prodotto lezioni false, a differenza dell'unità cc. 3v-4r?</summary>

Perché la terza fonte sbagliava nel verso opposto rispetto alle passate cieche: gli errori non si allineavano più, e il voto o trovava la lezione giusta o non si formava. All'unità precedente le fonti regolarizzavano tutte verso lo standard, e il voto ratificava l'errore.
</details>

<details><summary>Perché il protocollo usa un numero pari di passate?</summary>

Perché nessuna lezione deve essere accolta per voto: con K pari un'eventuale divergenza resta aperta e va decisa sull'originale. La verifica umana prende il posto della maggioranza, che con errori allineati sarebbe dannosa.
</details>

## Livello 3 · Esperto

### Apprendimento per rinforzo con ricompense verificabili

L'obiettivo è lo stesso della lezione 5.5, con la ricompensa sostituita da un controllo:

r(x, y) = 1 se verifica(x, y), altrimenti 0

Un algoritmo diffuso è GRPO (*Group Relative Policy Optimization*), introdotto da Shao e colleghi nel 2024 nel lavoro *DeepSeekMath* e poi usato per DeepSeek-R1. Per ogni problema si campionano G risposte; il vantaggio di ciascuna è la sua ricompensa normalizzata rispetto al gruppo:

A_i = ( r_i − media(r) ) / deviazione standard(r)

Le risposte migliori della media del gruppo vengono rinforzate, le peggiori indebolite, con il solito freno KL verso il modello di partenza. Non serve un modello che stimi il valore atteso, come in PPO: fa da riferimento il gruppo stesso. Notate una conseguenza: se tutte le G risposte sono giuste, o tutte sbagliate, i vantaggi sono nulli e il problema non insegna nulla. L'apprendimento avviene sui problemi al limite delle capacità del modello.

### Maggioranza, giurie e dipendenza

Il voto fra catene di ragionamento campionate si chiama, nella letteratura, *self-consistency* (Wang e colleghi, 2022), e migliora molto i risultati su problemi aritmetici. La sua giustificazione è una versione del **teorema della giuria di Condorcet**: se ogni votante ha ragione con probabilità p > 1/2 su una scelta binaria, e i voti sono **indipendenti**, la probabilità che la maggioranza abbia ragione tende a 1 al crescere dei votanti; se p < 1/2, tende a 0. Le due ipotesi sono esattamente quelle che la trascrizione viola. Le passate di uno stesso modello non sono indipendenti, perché condividono il prior; e su una forma rara la lezione giusta può essere minoritaria. Con più di due alternative conta la pluralità, non la metà, come nel laboratorio, ma il principio non cambia.

### Verificatori appresi

Dove il controllo automatico non esiste, si può addestrare un verificatore: Cobbe e colleghi (2021) addestravano un modello a giudicare la correttezza delle soluzioni di problemi aritmetici, Lightman e colleghi (2023) un modello che giudica ogni passaggio, non solo il risultato (*process reward model*). Ma un verificatore appreso è di nuovo un modello di ricompensa, con i difetti della lezione 5.5. Snell e colleghi (2024) hanno studiato come ripartire in modo ottimale il calcolo al momento dell'inferenza fra tentativi paralleli e revisioni successive, trovando che la strategia migliore dipende dalla difficoltà del problema.

### Perché i modelli tirano a indovinare

Kalai e colleghi (2025), in *Why Language Models Hallucinate*, propongono una lettura che chiude il modulo. Le allucinazioni nascono statisticamente dal pre-addestramento, sui fatti della coda; ma persistono perché quasi tutte le valutazioni assegnano un punto alla risposta giusta e zero sia alla risposta sbagliata sia all'astensione. Con questi punteggi, tirare a indovinare conviene sempre. Il rimedio che suggeriscono è nel modo di valutare: penalizzare l'errore sicuro più dell'astensione dichiarata. È esattamente la logica del `[?]` nel Prompt A, e il tema del modulo 10.

### Letture del livello 3

- DeepSeek-AI, *DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning*, 2025.
- Zhihong Shao e altri, *DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models*, 2024 (GRPO).
- Xuezhi Wang e altri, *Self-Consistency Improves Chain of Thought Reasoning in Language Models*, 2022.
- Hunter Lightman e altri, *Let's Verify Step by Step*, 2023.
- Adam Tauman Kalai e altri, *Why Language Models Hallucinate*, 2025.
- Yanda Chen e altri, *Reasoning Models Don't Always Say What They Think*, Anthropic, 2025.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | OpenAI, *Learning to Reason with LLMs* (articolo del blog, settembre 2024) | 20 min | i due grafici: prestazioni contro calcolo di addestramento e contro calcolo al momento dell'inferenza | su quali tipi di compiti sono misurati i guadagni? |
| 2 | Andrej Karpathy, *Deep Dive into LLMs like ChatGPT* (YouTube, 2025), la parte sull'apprendimento per rinforzo e sui modelli che «pensano» | 40 min | la differenza fra domini verificabili e non verificabili | come tratta il caso della scrittura creativa, dove non c'è verificatore? |
| 3 | DeepSeek-AI, 2025, sezione su DeepSeek-R1-Zero | 45 min | la crescita della lunghezza delle risposte durante l'addestramento | quali due tipi di ricompensa usano, e perché non usano un modello di ricompensa? |
| 4 | Wang e altri, 2022, introduzione e prima figura | 30 min | il voto fra catene di ragionamento campionate | quale ipotesi sugli errori rende il voto efficace? |
| 5 | Kalai e altri, 2025, introduzione | 30 min | l'argomento sulle valutazioni che premiano il tirare a indovinare | come riscrivereste la valutazione di una trascrizione per non premiare la lettura sicura e sbagliata? |

## Percorsi trasversali che passano da qui

- **Capire perché il modello regolarizza e allucina** (moduli 3 → 4 → 5 → 6 → 12): la lezione chiude il quadro delle cause con la tabella delle fasi, e aggiunge la ragione per cui le allucinazioni persistono: valutazioni che premiano la risposta sicura più dell'astensione.
- **Misurare e fidarsi** (moduli 5 → 10): l'accordo fra passate non è una misura di correttezza quando gli errori sono allineati. Il modulo 10 costruirà su questo le misure di accordo e di affidabilità.
- **Costruire un agente per la trascrizione** (moduli 4 → 5 → 7 → 8 → 9): un agente moltiplica le passate e i controlli. Questa lezione dice dove metterli: dove c'è un verificatore vero, o dove gli errori delle fonti sono indipendenti.

## Laboratorio 5.6 · Quando più passate aiutano

**Che cosa vi serve**: Python 3; per il passo 4, una copia del repository del protocollo. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Copiate il programma in un file `verifica.py` ed eseguitelo con `python3 verifica.py`. Richiede un paio di secondi: con nove passate e cinque lezioni possibili le combinazioni da enumerare sono quasi due milioni.

```python
# Più passate aiutano? Dipende da due cose: se esiste un verificatore,
# e se gli errori delle passate vanno in direzioni diverse o nella stessa.
# Probabilità costruite per l'esempio; i conti sono esatti, non simulati.
from itertools import product
from math import prod

def con_verificatore(p, n):
    # problema verificabile (un conto, un programma con i suoi test):
    # si ritenta finché il controllo automatico non dà ragione, basta un successo
    return 1 - (1 - p) ** n

def maggioranza(dist, giusta, n):
    # probabilità che la lezione più votata sia quella giusta (i pareggi non decidono)
    esito_ok = 0.0
    for voti in product(dist, repeat=n):
        conteggio = {}
        for v in voti:
            conteggio[v] = conteggio.get(v, 0) + 1
        massimo = max(conteggio.values())
        vincitori = [v for v, c in conteggio.items() if c == massimo]
        if vincitori == [giusta]:
            esito_ok += prod(dist[v] for v in voti)
    return esito_ok

# Lettura con errori sparsi: ogni passata sbaglia in un modo suo
sparsi = {"segne": 0.4, "segno": 0.15, "segni": 0.15, "sogne": 0.15, "segue": 0.15}
# Lettura con errore allineato: tutte le passate tirano verso la forma attesa
allineati = {"segne": 0.4, "segno": 0.5, "segni": 0.1}

print(" passate | verificatore (p=0,4) | maggioranza, errori sparsi | maggioranza, errori allineati")
for n in [1, 3, 5, 7, 9]:
    print(f" {n:7d} | {con_verificatore(0.4, n):20.0%} | {maggioranza(sparsi, 'segne', n):26.0%} |"
          f" {maggioranza(allineati, 'segne', n):29.0%}")
```

Dovete ottenere esattamente questo:

```
 passate | verificatore (p=0,4) | maggioranza, errori sparsi | maggioranza, errori allineati
       1 |                  40% |                        40% |                           40%
       3 |                  78% |                        35% |                           35%
       5 |                  92% |                        45% |                           32%
       7 |                  97% |                        52% |                           32%
       9 |                  99% |                        59% |                           31%
```

Domanda: nella colonna degli errori allineati, la lezione giusta ha il 40% e quella sbagliata più frequente il 50%. Che cosa succederebbe con cento passate?

<details><summary>Risposta</summary>

La maggioranza giusta diventerebbe sempre più rara, avvicinandosi a zero. Con molte passate le frequenze osservate si avvicinano a quelle vere, 40% contro 50%, e la forma sbagliata più probabile vince quasi sempre. È il teorema della giuria di Condorcet al rovescio.
</details>

### Passo 2. Un'attrazione più forte

Cambiate la riga degli errori allineati in `allineati = {"segne": 0.3, "segno": 0.6, "segni": 0.1}`. L'ultima colonna deve diventare, dall'alto in basso, 30%, 22%, 16%, 15%, 12%. Domanda: in quale situazione reale di A 31 vi aspettate un'attrazione di questo tipo?

<details><summary>Risposta</summary>

Su tutte le forme che la R9 del Prompt A elenca: `segne`, `mesa`, `Colleggio`, `perficione`, e su `fu` senza accento. Sono forme leggibili, ma con una forma attesa molto vicina e molto più frequente nei dati di addestramento. Le note editoriali registrano che all'unità cc. 3v-4r tutte e quattro le passate scrivono `fù` per `fu`: è il caso estremo, attrazione al 100%.
</details>

### Passo 3. Quando l'attrazione aiuta

Ora rovesciate: `allineati = {"segne": 0.6, "segno": 0.3, "segni": 0.1}`. L'ultima colonna deve diventare 60%, 65%, 68%, 75%, 79%. Domanda: che cosa vi dice questo sul valore del voto per le forme comuni?

<details><summary>Risposta</summary>

Che dove la lezione giusta è anche la più frequente in ogni passata, il voto la rafforza. Il voto non è buono o cattivo in sé: amplifica la tendenza delle singole passate. Per le forme comuni, lette bene quasi sempre, funziona; per le forme rare attratte dallo standard, fallisce. E non si sa in anticipo in quale dei due casi ci si trova, se non guardando l'originale.
</details>

### Passo 4. Le impronte nel log

Questo programma conta gli eventi del log della prima applicazione per tipo d'errore e per livello. Copiatelo in `log.py` ed eseguitelo passando il percorso del file, per esempio `python3 log.py AI-assisted-transcription-protocol/Archive/data/csv/LOG_ERRORI.csv`.

```python
# Conta gli eventi del log della prima applicazione per tipo d'errore e per livello.
# Uso: python3 log.py percorso/di/Archive/data/csv/LOG_ERRORI.csv
import csv, sys
from collections import Counter

with open(sys.argv[1], encoding="utf-8-sig") as f:
    righe = list(csv.DictReader(f))

per_tipo = Counter((r["TIPO_ERRORE"], r["LIVELLO"]) for r in righe)
print(f"{len(righe)} eventi\n")
print(f"{'tipo di errore':34s} {'A':>4s} {'B':>4s}")
for tipo in sorted({t for t, _ in per_tipo}, key=lambda t: -(per_tipo[(t, 'A')] + per_tipo[(t, 'B')])):
    print(f"{tipo:34s} {per_tipo[(tipo, 'A')]:4d} {per_tipo[(tipo, 'B')]:4d}")
```

Sulla versione del file da cui è tratta questa lezione si ottiene:

```
135 eventi

tipo di errore                        A    B
confusione_grafica                   41   12
normalizzazione_indebita              8   22
maiuscola_minuscola_errata            7    2
omissione_testo                       7    1
scioglimento_abbreviazione_errato     4    1
grafia_errata                         3    2
duplicazione_testo                    3    2
stratificazione_genetica              4    1
segmentazione_riga_errata             2    1
unione_separazione_errata             2    1
illeggibile_non_segnalato             2    1
accentazione_errata                   2    0
scioglimento_abbreviazione_mancato    2    0
forma_lessicale_incoerente            0    1
caso_limite_testuale                  0    1
```

Ora prendete la tabella «Il modulo in una tabella» del livello 1 e assegnate ogni tipo d'errore alla fase che lo spiega meglio. Domanda: quale tipo è più frequente al livello A e quale al livello B, e che cosa vi dice la differenza?

<details><summary>Risposta</summary>

Al livello A domina la `confusione_grafica`, 41 eventi: errori di lettura, dove l'immagine è ambigua e il prior sceglie. Al livello B domina la `normalizzazione_indebita`, 22 eventi: il modello conosce bene le forme moderne e le sostituisce a quelle storiche, cioè il prior agisce su testo già leggibile. La prima famiglia è percettiva, la seconda è il pre-addestramento che lavora contro la norma. `illeggibile_non_segnalato` e `stratificazione_genetica` portano invece l'impronta dell'affinamento e delle preferenze: lacune riempite e fenomeni materiali non segnalati. Alcuni eventi non dipendono dall'addestramento: `B-047`, per esempio, registra carte saltate perché un'immagine mancava in ingresso. Una classificazione per causa aiuta a scegliere il rimedio: una regola nel prompt, il controllo sull'originale, la correzione della procedura.
</details>

### Passo 5. Progettate un verificatore

Ultimo passo, senza codice. Scrivete su un foglio quali controlli su una trascrizione diplomatica di A 31 si possono fare automaticamente, senza guardare l'immagine, e quali no. Pensate alle regole del Prompt A: nessun token aggiunto, cambio riga solo con `/`, nessun preambolo, accenti fedeli, forme della R9 conservate.

<details><summary>Che cosa osservare</summary>

Alcuni controlli sono automatizzabili perché riguardano la forma dell'uscita: assenza di preamboli e commenti, assenza dei segni `:` e `=` usati come marcatori di riga, presenza dei marcatori di carta, confronto fra due passate per elencare le righe divergenti. Altri si possono approssimare con elenchi: segnalare ogni occorrenza di *segno*, *Collegio*, *messa*, *perfezione* come sospetta, perché il testimone usa altre forme. Ma nessun controllo automatico dice se una lettura corrisponde all'immagine. Un verificatore automatico riduce il lavoro dell'editore, indicando dove guardare; non lo sostituisce. È il principio che ritroverete nella Parte II, quando costruirete un agente: gli strumenti di controllo servono a orientare la verifica umana, non a renderla superflua.
</details>
