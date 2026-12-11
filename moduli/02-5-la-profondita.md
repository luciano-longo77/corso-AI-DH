# Lezione 2.5 · Il prezzo della profondità: gradienti che svaniscono e i loro rimedi

**Parte**: Modulo 2 · Reti neurali e retropropagazione · lezione 5 di 6
**Durata**: livello 1, 30 minuti · livello 2, 35 minuti · livello 3, 45 minuti · laboratorio, 45 minuti
**Percorsi**: P5, P2

## Dove eravamo rimasti

Nella lezione precedente abbiamo seguito la retropropagazione passo per passo. Ogni strato riceve da quello sopra un delta, lo moltiplica per i propri fattori e lo passa sotto. E alla fine dell'esempio numerico è comparsa un'osservazione di passaggio: il gradiente del primo strato era circa cinque volte più piccolo di quello del secondo.

Con due strati è un dettaglio. Ma la lezione 2.3 vi ha detto che il potere delle reti viene dalla profondità, dalle molte ridescrizioni in fila. Un modello linguistico ha decine di strati. Che cosa succede a quel delta dopo venti, quaranta, ottanta moltiplicazioni? Oggi lo vediamo, e vediamo i quattro rimedi che hanno reso possibili le reti profonde. Li ritroverete tutti, uno per uno, dentro il transformer.

## Livello 1 · Essenziale

### Una tradizione per copie

Pensate a una tradizione manoscritta molto lunga. L'archetipo viene copiato, la copia viene copiata, e così via per venti generazioni. Ogni copista è bravo, ma non perfetto: conserva, diciamo, il novanta per cento di ciò che riceve. Dopo venti copie, quanto resta? Il novanta per cento del novanta per cento, venti volte: circa il dodici per cento. Se ogni copista conservasse solo un quarto, dopo venti copie non resterebbe in pratica nulla.

È esattamente ciò che accade al delta della retropropagazione, ma all'indietro. Ricordate le ruote dentate: lungo una catena gli effetti si moltiplicano. Il delta che arriva al primo strato è il prodotto dei fattori di tutti gli strati sopra. E se quei fattori sono minori di uno, il prodotto si rimpicciolisce a ogni passaggio.

### Il gradiente che svanisce

Con la sigmoide il problema è particolarmente grave. Abbiamo visto che la sua pendenza non supera mai 0,25, e la raggiunge solo nel punto centrale: appena la sigmoide si allontana dallo zero, la pendenza crolla. Ogni strato di sigmoidi moltiplica dunque il delta per un quarto, o meno.

Nel laboratorio misuriamo questo effetto su una catena di neuroni in fila. Con la sigmoide e i pesi a 1, il fattore complessivo vale 0,23 dopo uno strato, 0,0006 dopo cinque, 0,0000003 dopo dieci, e dopo venti un numero con tredici zeri dopo la virgola.

Che cosa significa in pratica? Che i primi strati della rete ricevono un gradiente praticamente nullo. La discesa del gradiente li sposta di niente. **Non imparano.** Gli ultimi strati si addestrano, i primi restano con i loro pesi casuali iniziali, e la rete profonda si comporta come una rete bassa costruita sopra una trasformazione a caso. Si chiama **gradiente che svanisce** (*vanishing gradient*), ed è stato per circa due decenni l'ostacolo principale alle reti profonde.

### Il gradiente che esplode

C'è anche il problema opposto. Se i fattori per cui si moltiplica il delta sono maggiori di uno, il prodotto cresce a ogni strato. Con fattori di 1,5, dopo venti strati il gradiente è più di tremila volte quello di partenza. I pesi dei primi strati ricevono allora spinte enormi, saltano lontanissimo, e l'addestramento diventa instabile: la perdita fa salti, e a volte diventa un numero non rappresentabile. È il **gradiente che esplode** (*exploding gradient*).

Il punto, dunque, non è che i fattori siano piccoli o grandi: è che una catena lunga di moltiplicazioni è **instabile per natura**. Solo fattori molto vicini a uno la attraversano senza danni. Tutti i rimedi che vedremo sono modi di tenere i fattori vicini a uno.

### Primo rimedio: un'attivazione che non schiaccia

La ReLU, ricordate, lascia passare i positivi così come sono. La sua pendenza, per i valori positivi, è esattamente **1**. Un delta che attraversa un neurone ReLU acceso non viene rimpicciolito affatto. Nel laboratorio, una catena di ReLU con pesi a 1 mantiene il fattore a 1 dopo uno, cinque, dieci, venti strati.

È uno dei motivi principali per cui la ReLU e le sue varianti hanno sostituito la sigmoide negli strati nascosti. Il prezzo, lo sapete dalla lezione 2.2, è il neurone morto: dove la ReLU è spenta, la pendenza è zero, e lì il delta si interrompe del tutto.

### Secondo rimedio: la scorciatoia

Il rimedio più importante si chiama **connessione residua** (*residual connection*), e l'idea è di una semplicità disarmante. Invece di far **sostituire** a ogni strato la rappresentazione che riceve, gli si fa **aggiungere** qualcosa:

uscita dello strato = ingresso dello strato + correzione calcolata dallo strato

Pensate alla differenza fra due modi di rivedere un testo. Nel primo ogni revisore riscrive tutto da capo, e il testo originale esiste solo attraverso le sue riscritture. Nel secondo ogni revisore lascia il testo com'è e aggiunge le sue correzioni a margine: il testo di base attraversa intatto tutte le revisioni, e ogni revisore aggiunge il suo contributo. La connessione residua è il secondo modo.

E per il gradiente il secondo modo è una benedizione. Il delta ha ora due strade per scendere: attraverso la correzione dello strato, dove può rimpicciolirsi, e attraverso il testo che passa intatto, dove non si rimpicciolisce mai. Nel laboratorio, la stessa catena di sigmoidi che con venti strati dava un fattore di 10⁻¹³, con le connessioni residue dà 1,79. Il gradiente arriva al primo strato.

### Terzo e quarto rimedio: la scala giusta

Gli altri due rimedi riguardano la **grandezza** dei numeri che attraversano la rete.

La **normalizzazione** (*normalization*) riporta, a ogni strato, i valori a una scala standard: sottrae la media e divide per la dispersione. Qualunque cosa sia successa negli strati precedenti, ogni strato riceve numeri di grandezza ragionevole. È come un copista che, prima di copiare, riporta il foglio a un formato standard.

L'**inizializzazione** accurata sceglie i pesi iniziali casuali, ma con una **scala calibrata** sul numero di ingressi di ogni neurone. Un neurone che somma cento ingressi ha bisogno di pesi più piccoli di uno che ne somma dieci, altrimenti la somma esplode. Nel laboratorio vedrete che, con venti strati larghi cento neuroni, pesi troppo piccoli spengono il segnale fino a 10⁻¹⁰, pesi troppo grandi lo gonfiano oltre il milione, e la scala calibrata lo mantiene stabile.

### Tutti e quattro nel transformer

Tenete a mente questi quattro rimedi, perché nel modulo 4 li ritroverete insieme in ogni blocco del transformer: un'attivazione della famiglia della ReLU nello strato MLP, una connessione residua intorno all'attenzione e intorno all'MLP, una normalizzazione prima di ciascuno dei due, e un'inizializzazione calibrata. Non sono ornamenti: senza di essi un transformer con decine di strati non si addestrerebbe.

### Verifica

<details><summary>Perché il gradiente svanisce in una rete profonda di sigmoidi?</summary>

Perché il delta che scende viene moltiplicato a ogni strato per la pendenza della sigmoide, che non supera 0,25. Il prodotto di molti fattori minori di uno tende a zero, e i primi strati ricevono gradienti nulli: non imparano.
</details>

<details><summary>Che cosa fa una connessione residua, detto con l'immagine della revisione?</summary>

Fa sì che ogni strato aggiunga una correzione al testo che riceve invece di riscriverlo. Il testo di base attraversa intatto tutti gli strati, e il gradiente può risalire lungo questa via senza rimpicciolirsi.
</details>

<details><summary>Perché la scala dei pesi iniziali deve dipendere dal numero degli ingressi?</summary>

Perché un neurone somma tutti i suoi ingressi pesati: con molti ingressi, pesi grandi producono somme enormi, che crescono strato dopo strato; pesi troppo piccoli producono somme che si spengono. La scala va calibrata perché la grandezza del segnale resti stabile.
</details>

### Riepilogo in cinque righe

1. Il delta della retropropagazione è un prodotto di fattori, uno per strato: in una rete profonda svanisce o esplode.
2. Con la sigmoide, la cui pendenza non supera 0,25, i primi strati di una rete profonda non imparano.
3. La ReLU ha pendenza 1 sui positivi e non schiaccia il gradiente.
4. Le connessioni residue fanno aggiungere invece di sostituire, e aprono al gradiente una via diretta.
5. Normalizzazione e inizializzazione calibrata tengono la scala dei numeri stabile: tutti e quattro i rimedi sono nel transformer.

## Livello 2 · Approfondito

### La tabella della catena

Il primo programma del laboratorio costruisce una catena di neuroni, uno per strato, e calcola di quanto cambia l'uscita muovendo un pochino l'ingresso. È proprio il fattore per cui il gradiente viene moltiplicato risalendo la catena.

| strati | sigmoide, peso 1 | sigmoide, peso 4 | ReLU, peso 1 | ReLU, peso 1,5 | sigmoide con residuo |
|---|---|---|---|---|---|
| 1 | 0,235 | 0,420 | 1 | 1,5 | 1,24 |
| 2 | 0,053 | 0,047 | 1 | 2,25 | 1,46 |
| 5 | 0,0006 | 0,00002 | 1 | 7,59 | 1,77 |
| 10 | 3,5 × 10⁻⁷ | 5,5 × 10⁻¹¹ | 1 | 57,7 | 1,79 |
| 20 | 1,1 × 10⁻¹³ | 3,6 × 10⁻²² | 1 | 3.330 | 1,79 |

Guardate la seconda colonna, perché contiene una sorpresa. Con peso 4 ci si potrebbe aspettare di compensare il fattore 0,25 della sigmoide: 4 per 0,25 fa 1. Al primo strato infatti il fattore è più alto, 0,42. Ma poi crolla più in fretta che con peso 1. Perché? Perché con peso 4 la somma pesata diventa grande, la sigmoide va **in saturazione**, nella zona piatta vicino a 1, e lì la sua pendenza non è 0,25 ma quasi zero. Aumentare i pesi non salva la sigmoide: la spinge dove è ancora più piatta.

La quarta colonna è il caso opposto: con ReLU e peso 1,5 ogni strato moltiplica per 1,5, e dopo venti strati il fattore supera tremila. L'ultima colonna mostra il residuo all'opera: il fattore sale un po' e poi si assesta, perché a ogni strato vale «uno più qualcosa», mai «qualcosa e basta».

### Perché la scala giusta è la radice di 2 su N

Il secondo programma fa passare un vettore casuale attraverso venti strati di cento neuroni ReLU, con pesi casuali presi da una distribuzione normale di scala s, e misura la grandezza tipica del segnale:

| scala dei pesi | strato 1 | strato 5 | strato 10 | strato 20 |
|---|---|---|---|---|
| 0,05 | 0,4 | 0,006 | 0,00003 | 7 × 10⁻¹⁰ |
| √(2/N) = 0,141 | 1,13 | 1,08 | 1,04 | 0,73 |
| 0,3 | 2,4 | 46 | 1.910 | 2,5 milioni |
| 0,3 con normalizzazione | 1 | 1 | 1 | 1 |

Da dove viene la scala giusta? Un neurone somma N ingressi, ciascuno moltiplicato per un peso casuale. Se ingressi e pesi sono indipendenti, la varianza della somma è N volte la varianza di un singolo prodotto: con pesi di scala s, cresce come N × s². La ReLU poi azzera circa metà dei valori, e dimezza l'energia del segnale. Perché la grandezza resti costante da uno strato all'altro serve dunque N × s² / 2 = 1, cioè s = √(2/N). Con N = 100 fa 0,141: la riga stabile della tabella. È l'inizializzazione proposta da He e colleghi nel 2015, e la sua sorella per attivazioni simmetriche come la tangente iperbolica, √(1/N), è dovuta a Glorot e Bengio (2010).

Notate anche l'ultima riga: con pesi sbagliati, la normalizzazione rimette tutto a posto a ogni strato. È uno dei motivi per cui le reti con normalizzazione sono molto meno sensibili alla scelta dell'inizializzazione.

### Nel vostro lavoro: il testo che passa intatto

L'immagine della revisione a margine non è solo un'analogia didattica: è un principio che il vostro protocollo applica già, per ragioni diverse. Il livello B non si fa dall'immagine, ma dalla diplomatica validata: le [note editoriali](REPO:data/trascrizioni/A31_note-editoriali.md) dicono, per l'unità cc. 4v-5r, «quattro passate dalla diplomatica validata». E la *Nota al testo* insiste che «si normalizza il **nesso**, non la parola»: l'intervento si aggiunge alla forma del testimone, non la sostituisce. Le note arrivano a distinguere le classi che «si rigenerano dal diplomatico applicando la Nota» da quelle che comportano una decisione di lettura, e registrano solo queste: «si scrive ciò che non è rigenerabile».

È la stessa architettura di una connessione residua: un testo di base che attraversa intatto la catena, e strati che vi aggiungono correzioni identificabili. Nella rete serve a far passare il gradiente; nel protocollo serve a far passare la responsabilità, perché ogni correzione resta separabile dal testo su cui è stata fatta. In entrambi i casi il beneficio è lo stesso: si può sempre risalire da ciò che si vede alla fine fino a ciò che c'era all'inizio.

### Verifica

<details><summary>Perché con la sigmoide e peso 4 il gradiente svanisce più in fretta che con peso 1?</summary>

Perché pesi grandi producono somme grandi, e la sigmoide va in saturazione: nella zona piatta la sua pendenza è quasi zero, molto meno di 0,25. Il guadagno del peso è più che annullato dalla perdita di pendenza.
</details>

<details><summary>Da dove viene la scala √(2/N)?</summary>

Dalla richiesta che la varianza del segnale resti costante da uno strato all'altro: la somma di N prodotti fa crescere la varianza come N × s², la ReLU la dimezza, quindi N × s² / 2 = 1.
</details>

<details><summary>Perché la normalizzazione rende la rete meno sensibile all'inizializzazione?</summary>

Perché a ogni strato riporta i valori a media zero e dispersione uno, qualunque sia la scala dei pesi che li ha prodotti. Gli errori di scala non si accumulano da uno strato all'altro.
</details>

## Livello 3 · Esperto

### La formula del prodotto, e quella della somma

In una catena senza residui, con hₖ = φ(wₖ·hₖ₋₁), la derivata dell'uscita rispetto all'ingresso è il prodotto

∂h_L/∂h₀ = ∏ₖ φ′(zₖ)·wₖ

che tende a zero o a infinito in modo esponenziale nel numero di strati, salvo che i fattori stiano vicinissimi a 1. Con una connessione residua, hₖ = hₖ₋₁ + F(hₖ₋₁), ogni fattore diventa (1 + F′(hₖ₋₁)). Sviluppando il prodotto di L fattori di questo tipo si ottiene una somma di 2^L termini, uno per ogni sottoinsieme di strati attraversati: fra questi c'è il termine 1, il cammino che salta tutti gli strati. Veit, Wilber e Belongie (2016) hanno proposto di leggere così le reti residue: come un insieme di molte reti più basse, in cui gran parte del gradiente durante l'addestramento passa per cammini relativamente corti.

Nelle reti vere, che hanno vettori invece di numeri, i fattori sono matrici (le jacobiane degli strati), e ciò che conta è come il loro prodotto agisce sulla grandezza dei vettori. Il ragionamento qualitativo resta lo stesso.

### Le tappe

Il problema del gradiente che svanisce fu analizzato da Sepp Hochreiter nella sua tesi del 1991 e da Bengio, Simard e Frasconi nel 1994, soprattutto per le reti ricorrenti, che leggono una sequenza un elemento alla volta e sono quindi «profonde» quanto la sequenza è lunga. La risposta per quelle reti fu la **LSTM** (Hochreiter e Schmidhuber, 1997), che introduce una cella di memoria aggiornata per somma: un antenato della connessione residua. Per le reti profonde a strati, le tappe decisive sono l'inizializzazione di Glorot e Bengio (2010), la diffusione della ReLU, la *batch normalization* (Ioffe e Szegedy, 2015) e le **reti residue** di He, Zhang, Ren e Sun (2016), che addestrarono reti per immagini da 152 strati.

Contro l'esplosione si usa anche un rimedio più brutale, il **taglio del gradiente** (*gradient clipping*, discusso fra gli altri da Pascanu, Mikolov e Bengio, 2013): se la norma del gradiente supera una soglia, lo si riscala. È diffuso nell'addestramento dei modelli linguistici.

### La normalizzazione nei transformer

I transformer usano la **layer normalization** (Ba, Kiros e Hinton, 2016), che normalizza ciascun vettore sulle sue componenti, indipendentemente dagli altri esempi del lotto. Nel transformer originale la normalizzazione stava dopo la somma residua; molti modelli successivi la mettono prima di ciascun sotto-blocco, lasciando la via residua del tutto libera, e Xiong e altri (2020) hanno mostrato che questa disposizione rende l'addestramento più stabile. Molti modelli descritti pubblicamente usano la variante semplificata **RMSNorm** (Zhang e Sennrich, 2019), che divide per la radice della media dei quadrati senza sottrarre la media.

### Letture del livello 3

- Glorot e Bengio, *Understanding the Difficulty of Training Deep Feedforward Neural Networks*, AISTATS 2010.
- He, Zhang, Ren e Sun, *Delving Deep into Rectifiers*, ICCV 2015 (l'inizializzazione √(2/N)).
- He, Zhang, Ren e Sun, *Deep Residual Learning for Image Recognition*, CVPR 2016.
- Ba, Kiros e Hinton, *Layer Normalization*, 2016.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Michael Nielsen, *Neural Networks and Deep Learning*, capitolo 5, «Why are deep neural networks hard to train?» | 60 min | la misura della «velocità di apprendimento» di ciascuno strato | perché, secondo Nielsen, il problema non è solo che il gradiente svanisce ma che è instabile? |
| 2 | Andrej Karpathy, *Building makemore Part 3: Activations & Gradients, BatchNorm* (YouTube, 2022) | 1 ora e mezza | gli istogrammi delle attivazioni e dei gradienti strato per strato | che cosa succede agli istogrammi quando Karpathy cambia la scala dell'inizializzazione? |
| 3 | He e altri, *Deep Residual Learning for Image Recognition*, 2016, introduzione e figura 1 | 30 min | il fenomeno per cui una rete più profonda ha errore di addestramento maggiore | perché quel fenomeno non è sovradattamento? |
| 4 | [TensorFlow Playground](https://playground.tensorflow.org/), dataset a spirale, sei strati nascosti, attivazione sigmoide e poi ReLU | 20 min | la velocità con cui la perdita scende nei due casi | con la sigmoide, gli strati vicini all'ingresso cambiano durante l'addestramento? |

## Percorsi trasversali che passano da qui

- **La matematica minima** (moduli 1 → 2 → 3 → 4 → 5 → 6): un prodotto di molti fattori cresce o si annulla in modo esponenziale; è la stessa matematica che, nella generazione, rende minuscola la probabilità di una frase lunga.
- **Dal manoscritto al modello** (moduli 2 → 3 → 4 → 6): la via residua è la strada su cui viaggia la rappresentazione di ogni token attraverso tutti gli strati del transformer; senza di essa non ci sarebbero modelli profondi da cui far leggere un manoscritto.

## Laboratorio 2.5 · Misurare il gradiente in profondità

**Che cosa vi serve**: Python 3, nient'altro. **Tempo**: 45 minuti.

### Passo 1. La catena

Copiate il programma in `profondita.py` ed eseguitelo.

```python
# Il gradiente attraverso una catena di strati: svanisce, esplode, o passa.
# Ogni strato ha un solo neurone: h_nuovo = att(w * h + b).
# Misuriamo di quanto cambia l'uscita muovendo l'ingresso (la derivata dy/dx):
# è il fattore per cui il gradiente viene moltiplicato risalendo la catena.
import math
sig = lambda z: 1 / (1 + math.exp(-z))

def catena(x, strati, w, att, residuo=False):
    h, deriv = x, 1.0
    for _ in range(strati):
        z = w * h
        if att == "sigmoide":
            a = sig(z); da = a * (1 - a)
        else:                                   # ReLU
            a = max(0.0, z); da = 1.0 if z > 0 else 0.0
        if residuo:                             # h_nuovo = h + att(w*h)
            h, deriv = h + a, deriv * (1 + da * w)
        else:
            h, deriv = a, deriv * da * w
    return deriv

print("strati   sigmoide w=1   sigmoide w=4    ReLU w=1    ReLU w=1.5   sigmoide+residuo w=1")
for n in (1, 2, 5, 10, 20):
    print(f"{n:5d}   {catena(0.5, n, 1, 'sigmoide'):12.2e}   {catena(0.5, n, 4, 'sigmoide'):12.2e}"
          f"   {catena(0.5, n, 1, 'relu'):10.2e}   {catena(0.5, n, 1.5, 'relu'):10.2e}"
          f"   {catena(0.5, n, 1, 'sigmoide', residuo=True):12.2e}")
```

Dovete ottenere (i numeri sono in notazione scientifica: `3.48e-07` significa 3,48 × 10⁻⁷):

```
strati   sigmoide w=1   sigmoide w=4    ReLU w=1    ReLU w=1.5   sigmoide+residuo w=1
    1       2.35e-01       4.20e-01     1.00e+00     1.50e+00       1.24e+00
    2       5.34e-02       4.68e-02     1.00e+00     2.25e+00       1.46e+00
    5       6.08e-04       2.14e-05     1.00e+00     7.59e+00       1.77e+00
   10       3.48e-07       5.49e-11     1.00e+00     5.77e+01       1.79e+00
   20       1.14e-13       3.59e-22     1.00e+00     3.33e+03       1.79e+00
```

Domanda: in una rete di venti strati di sigmoidi, se l'ultimo strato riceve un gradiente di 1, che cosa riceve il primo? Che cosa significa per il suo apprendimento?

<details><summary>Risposta</summary>

Circa 10⁻¹³: con qualunque passo di apprendimento ragionevole, lo spostamento dei pesi del primo strato è invisibile. Il primo strato resta con i suoi pesi casuali, e tutto il lavoro lo fanno gli strati alti.
</details>

### Passo 2. Una ReLU che rimpicciolisce

Nella riga che stampa, sostituite `catena(0.5, n, 1.5, 'relu')` con `catena(0.5, n, 0.9, 'relu')` (se volete, correggete anche l'intestazione). La quarta colonna deve diventare `9.00e-01`, `8.10e-01`, `5.90e-01`, `3.49e-01`, `1.22e-01`. Domanda: la ReLU risolve da sola il problema?

<details><summary>Risposta</summary>

No. La ReLU ha pendenza 1, ma il fattore di ogni strato è pendenza per peso, e con pesi di 0,9 il gradiente si riduce al 12% dopo venti strati, esattamente come la tradizione per copie dell'inizio della lezione. La ReLU elimina lo schiacciamento della sigmoide, ma la scala dei pesi conta ancora: è per questo che servono anche l'inizializzazione calibrata e la normalizzazione.
</details>

### Passo 3. Il segnale in una rete larga

Rimettete il programma com'era. Ora un secondo programma, `inizializzazione.py`, con venti strati di cento neuroni.

```python
# Un segnale attraversa 20 strati larghi 100 neuroni (ReLU), con pesi casuali.
# Guardiamo quanto è "grande" il segnale (radice della media dei quadrati) strato per strato,
# al variare della scala dei pesi iniziali, e con la normalizzazione.
import math, random
random.seed(0)
N, STRATI = 100, 20
x0 = [random.gauss(0, 1) for _ in range(N)]
rms = lambda v: math.sqrt(sum(a * a for a in v) / len(v))

def normalizza(v):
    m = sum(v) / len(v)
    s = math.sqrt(sum((a - m) ** 2 for a in v) / len(v)) + 1e-5
    return [(a - m) / s for a in v]

def attraversa(scala, norm=False):
    random.seed(1)
    h, misure = x0, []
    for k in range(1, STRATI + 1):
        W = [[random.gauss(0, scala) for _ in range(N)] for _ in range(N)]
        h = [max(0.0, sum(w * a for w, a in zip(riga, h))) for riga in W]
        if norm:
            h = normalizza(h)
        if k in (1, 5, 10, 20):
            misure.append(rms(h))
    return misure

print("scala dei pesi            strato 1   strato 5  strato 10  strato 20")
for nome, scala, norm in (("0,05 (troppo piccola)", 0.05, False),
                          (f"radice di 2/N = {math.sqrt(2 / N):.3f}", math.sqrt(2 / N), False),
                          ("0,3 (troppo grande)", 0.3, False),
                          ("0,3 con normalizzazione", 0.3, True)):
    print(f"{nome:24s}" + "".join(f"{m:11.3g}" for m in attraversa(scala, norm)))
```

Dovete ottenere:

```
scala dei pesi            strato 1   strato 5  strato 10  strato 20
0,05 (troppo piccola)           0.4    0.00594   3.17e-05   6.76e-10
radice di 2/N = 0.141          1.13       1.08       1.04      0.726
0,3 (troppo grande)             2.4       46.2   1.91e+03   2.47e+06
0,3 con normalizzazione           1          1          1          1
```

Domanda: la riga stabile scende un po' a 0,726 al ventesimo strato. È un difetto della formula?

<details><summary>Risposta</summary>

No: la formula garantisce che la grandezza resti costante *in media*, su moltissime reti casuali. Una singola rete, con cento neuroni per strato, ha fluttuazioni casuali che si accumulano. Lo scostamento è piccolo e lento, mentre con le scale sbagliate l'errore è esponenziale: milioni o miliardesimi.
</details>

### Passo 4. Cambiate la larghezza

Mettete `N, STRATI = 400, 20`. Ci vorrà qualche secondo. Dovete ottenere:

```
scala dei pesi            strato 1   strato 5  strato 10  strato 20
0,05 (troppo piccola)         0.643      0.161     0.0264   0.000797
radice di 2/N = 0.071         0.909      0.913      0.846      0.816
0,3 (troppo grande)            3.86   1.26e+03    1.6e+06   2.91e+12
0,3 con normalizzazione           1          1          1          1
```

Domanda: perché la scala 0,05, prima disastrosa, ora va meno male, e la scala 0,3 molto peggio?

<details><summary>Risposta</summary>

Perché la scala giusta dipende dalla larghezza: con 400 ingressi è √(2/400) ≈ 0,071. La scala 0,05 ora è più vicina a quella giusta, e il segnale si spegne più lentamente; 0,3 ne è ancora più lontana, e il segnale esplode più in fretta. La stessa scala fissa può andare bene per una rete e malissimo per un'altra: per questo la formula è scritta in funzione di N.
</details>

### Passo 5. Una prova sul transformer

Aprite in una conversazione un modello linguistico qualsiasi e chiedetegli di descrivere, strato per strato, che cosa c'è in un blocco di un transformer di tipo GPT. Poi confrontate la risposta con i quattro rimedi di questa lezione.

<details><summary>Che cosa osservare</summary>

Nella risposta dovreste ritrovare: una normalizzazione (layer normalization o RMSNorm), una connessione residua intorno all'attenzione, un'altra normalizzazione e un'altra connessione residua intorno allo strato MLP, e nello strato MLP un'attivazione come GELU o SwiGLU. L'inizializzazione di solito non viene menzionata, perché non si vede nell'architettura ma solo nel codice di addestramento. Se il modello vi dà dettagli precisi su un modello specifico (numero di strati, dimensioni), verificateli su una fonte pubblicata: è esattamente il tipo di informazione su cui un modello può produrre numeri plausibili e sbagliati.
</details>
