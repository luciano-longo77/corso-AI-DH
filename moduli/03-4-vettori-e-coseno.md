# Lezione 3.4 · Dal numero al vettore: embedding e similarità coseno

**Parte**: Modulo 3 · Rappresentare il linguaggio · lezione 4 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, 40 minuti · laboratorio, 45 minuti
**Percorsi**: P5, P2

## Dove eravamo rimasti

Le prime tre lezioni del modulo ci hanno portato fino a un punto preciso: il testo è stato tagliato in token, e ogni token ha ricevuto un numero, la sua posizione nel vocabolario. Nella lezione 3.1 abbiamo insistito su un'avvertenza: quel numero è soltanto un indice, come una segnatura di biblioteca. Il token 29 non somiglia al 30 più che al 2.

E allora dove sta il significato? Oggi rispondiamo. Il numero serve ad andare a prendere, in una grande tabella dentro il modello, una lista di numeri reali che rappresenta il token. Questa lista si chiama **embedding**, ed è un **vettore**. Impareremo che cosa vuol dire, e soprattutto come si misura quanto due vettori si somigliano. È lo strumento matematico che userete di più in tutto il corso: lo ritroverete nell'attenzione (modulo 4), nella scelta della parola (modulo 6) e nella ricerca di documenti (moduli 8 e 11).

## Livello 1 · Essenziale

### Descrivere una parola con dei numeri

Cominciamo da un gioco. Volete descrivere alcune parole di A 31 con dei numeri, in modo che parole simili abbiano numeri simili. Come fate?

Un'idea semplice è questa: scegliete alcune caratteristiche, e date a ogni parola un voto per ciascuna. Per esempio tre caratteristiche: «quanto compare vicino a *madre*», «quanto compare vicino a *gran*», «quanto compare vicino a *casa*». Immaginate di contare in un piccolo corpus costruito per l'esercizio (i numeri qui sotto sono scelti a mano, per fare i conti facili) e di ottenere:

| parola | vicino a *madre* | vicino a *gran* | vicino a *casa* |
|---|---|---|---|
| `hauea` | 2 | 1 | 0 |
| `aveva` | 2 | 1 | 1 |
| `palermo` | 0 | 0 | 3 |

Ogni riga è un **vettore**: una lista ordinata di numeri. Il vettore di `hauea` è (2, 1, 0). Quello di `aveva` è (2, 1, 1). Quello di `palermo` è (0, 0, 3).

Già a occhio vedete che `hauea` e `aveva` si somigliano: hanno numeri alti nelle stesse posizioni. `palermo` invece ha numeri alti dove gli altri due hanno zero. Il nostro compito oggi è trasformare questo «a occhio» in un calcolo.

### Un vettore è una freccia

Prima del calcolo, un'immagine. Un vettore di due numeri, per esempio (3, 1), si può disegnare come una freccia su un foglio a quadretti: parte dall'origine, va 3 quadretti a destra e 1 in su. Un vettore di tre numeri è una freccia nello spazio, come la diagonale di una stanza: tanti metri lungo una parete, tanti lungo l'altra, tanti in altezza.

Gli embedding dei modelli veri hanno centinaia o migliaia di numeri. Non potete disegnarli, e non potete immaginarli: nessuno può. Ma non importa, perché tutto quello che ci serve (lunghezze, angoli, vicinanze) si calcola con le stesse formule che valgono per due o tre numeri. Ragionate sul foglio a quadretti, e fidatevi che la matematica regge anche in quattromila dimensioni.

In questa immagine, **una parola è un punto, o una freccia, in uno spazio**. Parole simili sono punti vicini, frecce che vanno nella stessa direzione.

### Primo strumento: il prodotto scalare

Il modo più semplice di confrontare due vettori è il **prodotto scalare** (*dot product*): si moltiplicano i numeri che stanno nella stessa posizione, e si sommano i risultati.

`hauea` · `aveva` = 2×2 + 1×1 + 0×1 = 4 + 1 + 0 = **5**

`hauea` · `palermo` = 2×0 + 1×0 + 0×3 = **0**

Che cosa misura? Pensateci così: ogni prodotto è grande solo se *entrambi* i numeri sono grandi. Quindi la somma è grande quando i due vettori hanno valori alti nelle stesse posizioni, cioè quando le due parole condividono le stesse caratteristiche. È zero quando non hanno niente in comune.

Il prodotto scalare è l'operazione più importante di questo corso. Tenetela a mente: nel modulo 4 vedrete che l'attenzione non è altro che una serie di prodotti scalari.

### Il problema della lunghezza

Ma il prodotto scalare ha un difetto. Supponete che `aveva` sia una parola dieci volte più frequente di `hauea`, e che quindi i suoi conteggi siano dieci volte più alti: (20, 10, 10) invece di (2, 1, 1). Le parole sono sempre altrettanto simili, perché compaiono negli stessi contesti nelle stesse proporzioni. Ma il prodotto scalare diventa 2×20 + 1×10 + 0×10 = **50**. Dieci volte tanto.

Il prodotto scalare mescola due cose: la *direzione* dei vettori, che ci interessa perché dice quali contesti la parola frequenta, e la loro *lunghezza*, che spesso dice soltanto quanto la parola è frequente. Per confrontare il significato, vorremmo guardare solo la direzione.

### Secondo strumento: il coseno

La soluzione è dividere il prodotto scalare per le lunghezze dei due vettori. Il risultato si chiama **similarità coseno**, perché è il coseno dell'angolo fra le due frecce.

Non spaventatevi della parola «coseno». Vi basta sapere tre valori:

- **1**: le due frecce vanno esattamente nella stessa direzione. Massima somiglianza.
- **0**: le due frecce sono ad angolo retto. Nessuna somiglianza.
- **−1**: le due frecce vanno in direzioni opposte.

La lunghezza di un vettore si calcola con il teorema di Pitagora: si elevano al quadrato i numeri, si sommano, si fa la radice. La lunghezza di `hauea` è √(4 + 1 + 0) = √5 ≈ 2,24; quella di `aveva` è √6 ≈ 2,45. Quindi:

coseno(`hauea`, `aveva`) = 5 ÷ (2,24 × 2,45) ≈ **0,91**

coseno(`hauea`, `palermo`) = 0 ÷ (qualunque cosa) = **0**

E se rifacciamo il calcolo con la versione dieci volte più frequente di `aveva`? Il prodotto scalare diventa 50, ma anche la lunghezza diventa dieci volte più grande, e il coseno resta **0,91**. Esattamente quello che volevamo: il coseno guarda solo la direzione.

### Dove stanno questi vettori nel modello

Ora possiamo tornare al modello. Dentro ogni modello linguistico c'è una grande tabella, la **tabella degli embedding**: una riga per ogni token del vocabolario, e ogni riga è un vettore. Quando il tokenizzatore produce il token numero 29, il modello va alla riga 29 della tabella e prende quel vettore. Da lì in avanti, tutto il lavoro del modello si fa su vettori, non su numeri d'indice.

Due differenze importanti rispetto al nostro gioco. La prima: i vettori veri non hanno caratteristiche leggibili come «vicino a *madre*». Sono centinaia o migliaia di numeri, e nessuna singola posizione ha, in genere, un significato che si possa nominare. La seconda: nessuno li scrive a mano. Sono **pesi** come gli altri, nel senso del modulo 2: all'inizio dell'addestramento sono numeri a caso, e la retropropagazione li aggiusta un poco alla volta. Alla fine, token usati in modo simile si ritrovano con vettori simili. Perché succeda proprio questo lo vediamo nella prossima lezione.

### Verifica

<details><summary>Che cosa misura il prodotto scalare fra due vettori?</summary>

Quanto i due vettori hanno valori alti nelle stesse posizioni. È grande se condividono le stesse caratteristiche, zero se non ne hanno in comune.
</details>

<details><summary>Perché per confrontare parole si preferisce il coseno al prodotto scalare?</summary>

Perché il prodotto scalare cresce anche con la lunghezza dei vettori, che spesso riflette solo la frequenza della parola. Il coseno divide per le lunghezze e guarda solo la direzione, cioè la somiglianza dei contesti.
</details>

<details><summary>Che cosa succede quando il modello riceve il token numero 29?</summary>

Va alla riga 29 della tabella degli embedding e prende il vettore che vi si trova. Da quel momento lavora sul vettore, non sul numero.
</details>

### Riepilogo in cinque righe

1. Un vettore è una lista ordinata di numeri, che si può pensare come una freccia o un punto in uno spazio.
2. Il prodotto scalare moltiplica i numeri posizione per posizione e somma: è alto se i vettori condividono le stesse caratteristiche.
3. Il coseno divide il prodotto scalare per le lunghezze: guarda solo la direzione e vale fra −1 e 1.
4. Ogni modello ha una tabella degli embedding, con un vettore per ogni token del vocabolario.
5. I vettori della tabella non si scrivono a mano: si imparano durante l'addestramento, come tutti gli altri pesi.

## Livello 2 · Approfondito

### Il calcolo, scritto per bene

Riprendiamo con le notazioni che useremo da qui in avanti. Due vettori a = (a₁, a₂, …, aₙ) e b = (b₁, b₂, …, bₙ).

- prodotto scalare: a · b = a₁b₁ + a₂b₂ + … + aₙbₙ
- lunghezza (o norma): ‖a‖ = √(a₁² + a₂² + … + aₙ²), cioè √(a · a)
- coseno: cos(a, b) = (a · b) ÷ (‖a‖ × ‖b‖)

Notate che la lunghezza è il prodotto scalare di un vettore con sé stesso, sotto radice. Tutto si riduce a prodotti scalari.

Il laboratorio rifà i nostri calcoli e ne aggiunge uno: aveva · palermo = 2×0 + 1×0 + 1×3 = 3, lunghezza di `palermo` 3, quindi coseno = 3 ÷ (2,449 × 3) ≈ **0,41**. `aveva` ha qualcosa in comune con `palermo` (il contesto *casa*), `hauea` no. In questo corpus giocattolo, l'unica differenza fra le due forme del verbo è un'occorrenza vicino a *casa*.

### Coseno uno: identici o intercambiabili?

Aggiungete al gioco `messina`, con vettore (0, 0, 2). Il coseno con `palermo` è esattamente 1, anche se le due città non sono la stessa cosa. Per il coseno sono indistinguibili, perché in questo corpus compaiono in contesti proporzionalmente identici.

È una lezione che vale anche per gli embedding veri. Un coseno molto alto non dice «queste due parole significano la stessa cosa». Dice «queste due parole si comportano allo stesso modo nei dati». Due città, due santi, due mesi dell'anno, due forme grafiche della stessa parola: per la rappresentazione sono tutti casi di «quasi intercambiabili». Ricordatevelo quando, nella lezione 3.6, parleremo di `Giesù` e `Gesù`.

### La tabella come moltiplicazione

Il laboratorio vi mostra anche un fatto tecnico che serve a capire come la tabella si impari. Prendere la riga numero k della tabella equivale a moltiplicare la tabella per un vettore fatto di tutti zeri e di un solo 1, in posizione k. Questo vettore si chiama **one-hot** («uno acceso»). Nel laboratorio, con il vocabolario di tre parole, il vettore one-hot (0, 1, 0) moltiplicato per la tabella restituisce (2, 1, 1), la riga di `aveva`.

Perché è importante? Perché trasforma la «consultazione di una tabella» in una moltiplicazione, cioè in un'operazione come tutte le altre della rete. E la retropropagazione, che sa trattare le moltiplicazioni, può quindi aggiustare anche i numeri della tabella. Nella pratica nessuno fa davvero quella moltiplicazione, che sarebbe uno spreco enorme: si legge la riga e basta. Ma matematicamente è la stessa cosa.

### Quanto è grande una tabella degli embedding

Facciamo un conto con un modello di cui i numeri sono pubblici. GPT-2 nella versione più piccola (2019) aveva un vocabolario di 50.257 token e vettori di 768 numeri. La tabella degli embedding ha quindi 50.257 × 768 = 38.597.376 numeri, circa 39 milioni di parametri, solo per «sapere» che cosa vuol dire ogni token prima di leggere il contesto. Nei modelli più grandi i vettori hanno migliaia di numeri, e la tabella è proporzionalmente più grande.

### Nel vostro lavoro: la vicinanza non è un'opinione dell'editore

Fermiamoci su `hauea` e `aveva`. Nel nostro gioco il coseno è 0,91: molto vicini. In un modello vero, con vettori imparati su enormi quantità di testo, è ragionevole aspettarsi che `aveva` e le sue varianti grafiche antiche siano anch'esse vicine, perché compaiono negli stessi contesti. Questo è il motivo per cui il modello capisce `hauea` senza alcun addestramento specifico su A 31.

Ma per il vostro lavoro la vicinanza ha un rovescio. Per la [Nota al testo](REPO:docs/Nota_al_testo.md), § 3 (classe N3), il testimone alterna `havea` e `haveva`, e l'alternanza si conserva al livello B, depurata della *h*. Per voi `avea` e `aveva` sono due dati distinti da registrare. Per una rappresentazione costruita sulla somiglianza dei contesti sono due punti quasi sovrapposti. Il coseno non conosce la differenza fra «stessa funzione» e «stessa forma», ed è precisamente la differenza su cui si fonda un'edizione.

### Verifica

<details><summary>Quanto vale la lunghezza del vettore (0, 0, 3)? E il coseno fra (0, 0, 3) e (0, 0, 2)?</summary>

La lunghezza è √9 = 3. Il coseno è (0 + 0 + 6) ÷ (3 × 2) = 1: i due vettori puntano nella stessa direzione.
</details>

<details><summary>Che cos'è un vettore one-hot e a che cosa serve?</summary>

Un vettore di zeri con un solo 1. Moltiplicato per la tabella degli embedding restituisce la riga corrispondente: mostra che la consultazione della tabella è una moltiplicazione, e quindi che i numeri della tabella si possono imparare con la retropropagazione.
</details>

<details><summary>Un coseno uguale a 1 fra due parole vuol dire che sono sinonimi?</summary>

No. Vuol dire che, nei dati da cui sono stati costruiti i vettori, si comportano allo stesso modo. Possono essere due città, due nomi propri o due grafie diverse della stessa parola.
</details>

## Livello 3 · Esperto

### Tre misure, una relazione

Nei sistemi reali si usano tre misure di vicinanza: il prodotto scalare, il coseno e la distanza euclidea ‖a − b‖. Non sono indipendenti. Sviluppando il quadrato si ottiene

‖a − b‖² = ‖a‖² + ‖b‖² − 2 (a · b)

Se i vettori sono normalizzati, cioè hanno lunghezza 1, allora ‖a − b‖² = 2 − 2 cos(a, b): distanza e coseno danno lo stesso ordinamento, e il prodotto scalare coincide con il coseno. Per questo molti sistemi di ricerca per similarità normalizzano i vettori una volta per tutte e poi usano il prodotto scalare, che è più veloce da calcolare. Nel transformer invece, in genere, query e chiavi non vengono riportate a lunghezza 1 prima del prodotto scalare dell'attenzione, e la lunghezza dei vettori porta informazione: è uno dei motivi del fattore √d_k che vedrete nella lezione 4.2.

### Lo spazio alto è quasi vuoto

C'è un fatto geometrico che va contro l'intuizione costruita sul foglio a quadretti. In molte dimensioni, due vettori presi a caso sono quasi perpendicolari. Il laboratorio lo verifica: con vettori a componenti casuali, il valore assoluto medio del coseno è circa 0,65 in 2 dimensioni, 0,24 in 10, 0,09 in 100, 0,02 in 1.000. In generale, per vettori casuali in d dimensioni il coseno si concentra intorno a zero con ampiezza dell'ordine di 1/√d.

Due conseguenze. La prima: in uno spazio di migliaia di dimensioni c'è posto per moltissime direzioni «quasi indipendenti», molte più delle dimensioni stesse; è una delle ragioni per cui una sola tabella riesce a codificare tante distinzioni diverse. La seconda: un coseno di 0,3 fra due embedding, che sul foglio sembrerebbe basso, in uno spazio ad alta dimensione può essere un segnale di somiglianza forte. I valori assoluti del coseno vanno sempre letti rispetto alla distribuzione di riferimento di quel modello, non rispetto all'intuizione.

### Ingresso e uscita

Un'ultima nota tecnica che vi servirà nel modulo 6. Molti modelli hanno due tabelle di dimensione V × d: quella degli embedding in ingresso e quella che, in uscita, trasforma il vettore finale in un punteggio per ogni token del vocabolario. Il punteggio è, ancora una volta, un prodotto scalare fra il vettore finale e la riga del token. Press e Wolf (2017) hanno mostrato che usare la *stessa* tabella per ingresso e uscita (*weight tying*) funziona bene e risparmia parametri; diversi modelli lo fanno, altri no. In entrambi i casi, la scelta della parola successiva è una gara di prodotti scalari: vince il token il cui vettore «punta» di più nella direzione del vettore finale.

### Letture del livello 3

- Jurafsky e Martin, *Speech and Language Processing*, 3ª ed. in bozza, capitolo 5 (*Embeddings*; nelle bozze precedenti era il capitolo 6, *Vector Semantics and Embeddings*), sezioni sul coseno.
- Press e Wolf, *Using the Output Embedding to Improve Language Models*, EACL 2017.
- Radford e altri, *Language Models are Unsupervised Multitask Learners*, 2019: la sezione 2.3 indica la dimensione del vocabolario, la tabella 2 le dimensioni dei quattro modelli GPT-2.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | 3Blue1Brown, *Essence of linear algebra* (YouTube), capitolo 1 sui vettori e capitolo sul prodotto scalare (*Dot products and duality*) | 30 min | l'interpretazione geometrica del prodotto scalare come proiezione | perché il prodotto scalare è zero fra due frecce ad angolo retto? |
| 2 | 3Blue1Brown, *Transformers, the tech behind LLMs* (titolo originale *But what is a GPT? Visual intro to transformers*; YouTube, serie *Neural networks*, capitolo 5), la parte sugli embedding | 25 min | la tabella degli embedding come matrice e l'idea di «direzioni» nello spazio | quante righe e quante colonne ha la tabella che mostra? |
| 3 | Jurafsky e Martin, capitolo 5, sezioni su vettori di parole e coseno | 45 min | l'esempio con i conteggi di contesto e il calcolo del coseno | il loro esempio è costruito come il nostro con `hauea` e `aveva`? |
| 4 | Jay Alammar, [*The Illustrated Word2vec*](https://jalammar.github.io/illustrated-word2vec/), prima parte, fino agli esempi sui vettori di parole | 30 min | la rappresentazione di una persona come vettore di tratti di personalità | che cosa corrisponde, nel suo esempio, alla nostra tabella con *madre*, *gran*, *casa*? |

## Percorsi trasversali che passano da qui

- **La matematica minima** (moduli 1, 2, 3, 4, 6): qui si introducono il prodotto scalare e il coseno, che tornano nell'attenzione (lezione 4.2) e nella scelta della parola (modulo 6).
- **Dal manoscritto al modello** (moduli 3, 4, 6): è il passaggio dal numero d'indice al vettore, il momento in cui un token acquista una rappresentazione su cui la rete può lavorare.

## Laboratorio 3.4 · Coseni a mano e a macchina

**Che cosa vi serve**: Python 3, carta e matita. **Tempo**: 45 minuti.

### Passo 1. Prima a mano

Prima di toccare il computer, calcolate a mano, con i vettori del livello 1: le tre lunghezze, i prodotti scalari `hauea`·`aveva`, `hauea`·`palermo`, `aveva`·`palermo`, e i tre coseni. Poi eseguite il programma e confrontate.

```python
# Vettori, prodotto scalare, lunghezza, coseno. Tutto a mano, solo libreria standard.
import math

# Tre parole descritte da quante volte compaiono vicino a tre parole-contesto:
#              madre gran casa
vettori = {"hauea":   [2, 1, 0],
           "aveva":   [2, 1, 1],
           "palermo": [0, 0, 3]}

def prodotto_scalare(a, b):
    return sum(x * y for x, y in zip(a, b))

def lunghezza(a):
    return math.sqrt(prodotto_scalare(a, a))

def coseno(a, b):
    return prodotto_scalare(a, b) / (lunghezza(a) * lunghezza(b))

for p in vettori:
    print(f"lunghezza di {p:8s} = {lunghezza(vettori[p]):.3f}")
print()
for a, b in [("hauea", "aveva"), ("hauea", "palermo"), ("aveva", "palermo")]:
    va, vb = vettori[a], vettori[b]
    print(f"{a:6s} · {b:8s} prodotto scalare = {prodotto_scalare(va, vb):2d}   coseno = {coseno(va, vb):.2f}")

# Il coseno ignora la lunghezza: moltiplichiamo i conteggi di 'aveva' per dieci,
# come se la parola fosse dieci volte più frequente.
aveva10 = [10 * x for x in vettori["aveva"]]
print("\naveva ×10:", aveva10)
print(f"hauea · aveva×10  prodotto scalare = {prodotto_scalare(vettori['hauea'], aveva10)}"
      f"   coseno = {coseno(vettori['hauea'], aveva10):.2f}")

# La tabella degli embedding: una riga per token. Prendere una riga equivale
# a moltiplicare la tabella per un vettore 'one-hot' (tutti zeri e un solo 1).
vocabolario = ["hauea", "aveva", "palermo"]
E = [vettori[p] for p in vocabolario]          # 3 righe (token) × 3 colonne (dimensioni)
one_hot = [0, 1, 0]                            # il token numero 1, cioè 'aveva'
riga = [sum(one_hot[i] * E[i][j] for i in range(3)) for j in range(3)]
print("\none-hot", one_hot, "× tabella =", riga, "= riga di", vocabolario[1])
```

Dovete ottenere esattamente questo:

```
lunghezza di hauea    = 2.236
lunghezza di aveva    = 2.449
lunghezza di palermo  = 3.000

hauea  · aveva    prodotto scalare =  5   coseno = 0.91
hauea  · palermo  prodotto scalare =  0   coseno = 0.00
aveva  · palermo  prodotto scalare =  3   coseno = 0.41

aveva ×10: [20, 10, 10]
hauea · aveva×10  prodotto scalare = 50   coseno = 0.91

one-hot [0, 1, 0] × tabella = [2, 1, 1] = riga di aveva
```

Domanda: dove avete sbagliato più facilmente nel calcolo a mano, e perché il computer non può sbagliare lì?

<details><summary>Risposta</summary>

Di solito nelle radici e negli arrotondamenti intermedi (√5 e √6). Se si arrotonda troppo presto, il coseno può uscire 0,90 o 0,92. Il programma porta tutte le cifre fino alla fine e arrotonda solo nella stampa. È una buona abitudine anche a mano: arrotondare solo il risultato finale.
</details>

### Passo 2. Una seconda città

Subito prima della riga `vocabolario = [...]` aggiungete:

```python
vettori["messina"] = [0, 0, 2]
print(f"palermo ~ messina coseno = {coseno(vettori['palermo'], vettori['messina']):.2f}")
```

Deve comparire `palermo ~ messina coseno = 1.00`. Domanda: in che senso questo risultato è giusto e in che senso è sbagliato?

<details><summary>Risposta</summary>

È giusto rispetto ai dati: nel corpus le due parole hanno contesti proporzionalmente identici, quindi sono intercambiabili. È sbagliato rispetto al mondo: Palermo e Messina sono città diverse. Il coseno misura il comportamento nei dati, non l'identità del referente.
</details>

### Passo 3. Frecce opposte e perpendicolari

Aggiungete subito dopo:

```python
a = [1.0, 0.5]; b = [-1.0, -0.5]; c = [-0.5, 1.0]
print(f"opposti {coseno(a, b):.2f}   perpendicolari {coseno(a, c):.2f}")
```

Deve comparire `opposti -1.00   perpendicolari 0.00`. Disegnate le tre frecce su un foglio a quadretti. Domanda: con vettori di conteggi, come quelli di `hauea` e `palermo`, si può ottenere un coseno negativo?

<details><summary>Risposta</summary>

No: i conteggi sono tutti positivi o nulli, quindi ogni prodotto è positivo o nullo e il coseno sta fra 0 e 1. Coseni negativi compaiono con gli embedding appresi, i cui numeri possono essere negativi.
</details>

### Passo 4. I vicini di ogni parola

Aggiungete, ancora prima di `vocabolario = [...]`:

```python
def vicini(parola):
    v = vettori[parola]
    altri = [(coseno(v, vettori[q]), q) for q in vettori if q != parola]
    return sorted(altri, reverse=True)
for p in vettori:
    print(p, [(q, round(s, 2)) for s, q in vicini(p)])
```

Dovete ottenere:

```
hauea [('aveva', 0.91), ('palermo', 0.0), ('messina', 0.0)]
aveva [('hauea', 0.91), ('palermo', 0.41), ('messina', 0.41)]
palermo [('messina', 1.0), ('aveva', 0.41), ('hauea', 0.0)]
messina [('palermo', 1.0), ('aveva', 0.41), ('hauea', 0.0)]
```

Domanda: questa funzione è, in piccolo, un motore di ricerca. Che cosa le manca per diventare la ricerca per similarità che vedremo nel modulo 11?

<details><summary>Risposta</summary>

Vettori migliori (appresi su molti dati invece che contati a mano su tre contesti), un modo di trasformare in vettore non solo parole ma interi brani e domande, e un indice che eviti di confrontare la domanda con tutti i vettori uno per uno quando sono milioni. L'idea di fondo, ordinare per coseno, è la stessa.
</details>

### Passo 5. Lo spazio alto

Create un nuovo file `spazio.py`:

```python
import math, random
random.seed(1)
def coseno(a, b):
    p = sum(x * y for x, y in zip(a, b))
    return p / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))
for d in [2, 10, 100, 1000]:
    cos = [abs(coseno([random.gauss(0, 1) for _ in range(d)],
                      [random.gauss(0, 1) for _ in range(d)])) for _ in range(200)]
    print(f"dimensioni {d:4d}: coseno medio (in valore assoluto) fra vettori a caso = {sum(cos) / len(cos):.3f}")
```

Dovete ottenere:

```
dimensioni    2: coseno medio (in valore assoluto) fra vettori a caso = 0.648
dimensioni   10: coseno medio (in valore assoluto) fra vettori a caso = 0.244
dimensioni  100: coseno medio (in valore assoluto) fra vettori a caso = 0.087
dimensioni 1000: coseno medio (in valore assoluto) fra vettori a caso = 0.024
```

Domanda: se in un modello con vettori di 1.000 numeri due parole hanno coseno 0,3, è tanto o poco?

<details><summary>Risposta</summary>

È tanto: è più di dieci volte il valore tipico fra due vettori a caso in quella dimensione. In uno spazio così grande quasi tutte le coppie sono vicine a zero, e un coseno di 0,3 indica una relazione reale. I valori del coseno vanno letti rispetto alla dimensione dello spazio, non con l'intuizione del foglio a quadretti.
</details>
