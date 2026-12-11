# Lezione 6.2 · Scegliere un token alla volta: la decodifica

**Parte**: Modulo 6 · Generare e vedere · lezione 2 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, 45 minuti · laboratorio, un'ora
**Percorsi**: P2, P1

## Dove eravamo rimasti

Nella lezione precedente abbiamo seguito il vettore finale del transformer fino alla sua trasformazione in una classifica: un logit per ogni token del vocabolario, e poi, con la softmax, una distribuzione di probabilità. Nel nostro esempio «e» aveva il 42%, «et» il 24%, e una lunga coda di candidati si spartiva il resto.

Ma una distribuzione non è ancora una parola scritta. Qualcuno, a un certo punto, deve *scegliere*. E dopo aver scelto, deve scegliere di nuovo, per il token successivo, e poi ancora. Questa lezione racconta come avviene la scelta, e perché il modo in cui si sceglie conta quasi quanto il modello stesso. Il nome tecnico di tutto questo è **decodifica** (in inglese *decoding*).

## Livello 1 · Essenziale

### Un copista che non può tornare indietro

Immaginate un copista che lavora con una regola ferrea: scrive una parola alla volta, a inchiostro, e non può cancellare. Prima di ogni parola si chiede: «che cosa viene adesso?», sceglie, scrive. Poi si chiede di nuovo «che cosa viene adesso?», ma questa volta la domanda tiene conto anche della parola appena scritta. Se ha sbagliato, l'errore resta lì, sulla carta, e la parola successiva verrà scelta *dopo* quell'errore.

Un modello linguistico genera esattamente così. Si chiama generazione **autoregressiva**: il modello produce un token, lo aggiunge in fondo al testo, ricalcola tutto con il testo allungato, produce il token successivo. Il ciclo si ripete finché il modello non sceglie un token speciale che significa «ho finito», oppure finché non si raggiunge un limite di lunghezza.

Tenete a mente due cose di questa immagine. La prima: ogni scelta è *locale*, riguarda solo il token successivo. Il modello non progetta la frase intera e poi la scrive: la scrive un pezzo alla volta. La seconda: ogni scelta entra nel contesto delle successive. Il modello non può tornare indietro.

### Due modi di scegliere

Data la distribuzione, ci sono due modi fondamentali di scegliere il token.

Il primo è il più ovvio: prendere sempre il favorito, il token con la probabilità più alta. Si chiama decodifica **greedy**, che in inglese vuol dire «avida»: il modello afferra sempre il boccone più grosso che ha davanti, senza pensare al dopo. È deterministica: con la stessa distribuzione sceglie sempre lo stesso token.

Il secondo è **campionare**: estrarre un token a sorte, ma con un'urna truccata in modo che ogni token abbia la sua probabilità di uscire. Se «e» ha il 42%, esce circa 42 volte su cento; «et», circa 24 volte su cento. È come lanciare un dado a cui sono state assegnate facce di grandezza diversa. Con il campionamento due generazioni dallo stesso testo possono dare risultati diversi.

Gli assistenti che usate in chat in genere campionano, con qualche correttivo che vedremo nella lezione 6.3. Perché non usano il greedy, che sembra più sicuro? Lo vediamo fra un momento.

### Il favorito a ogni passo non è la frase favorita

Ecco il punto più controintuitivo della lezione. Scegliere ogni volta il token migliore *non* garantisce la frase migliore.

Facciamo un esempio, costruito a mano ma del tutto realistico nella forma. Un modello deve scrivere l'inizio della riga che conoscete dal simulatore in cima alla pagina. Al primo passo le probabilità sono: «E» 50%, «Et» 40%, «Hor» 10%. Il greedy prende «E».

Ma guardate che cosa succede al secondo passo. Dopo «E», il modello è incerto: «così» 50%, «quando» 25%, «poi» 25%. Dopo «Et», invece, è sicurissimo: «così» al 90%. La forma latineggiante, nel modello giocattolo, porta con sé una continuazione molto prevedibile.

Ora calcoliamo la probabilità delle due frasi intere. La probabilità di una sequenza è il prodotto delle probabilità dei suoi token, ciascuna calcolata dato quello che precede. Per «E così»: 0,50 × 0,50 = 0,25. Per «Et così»: 0,40 × 0,90 = 0,36. La seconda frase è più probabile della prima, eppure il greedy non la trova mai, perché al primo passo «Et» non era il favorito.

Il greedy è miope. Guarda solo il passo successivo, e può infilarsi in una strada che sembrava la migliore all'inizio e si rivela mediocre dopo.

### Allora perché non cercare la frase migliore?

Si potrebbe pensare: calcoliamo la probabilità di tutte le frasi possibili e prendiamo la più alta. Il problema è il numero. Con un vocabolario di 50.000 token, le frasi di 20 token sono 50.000 elevato alla 20: un numero di 94 cifre. Nessun calcolatore le può elencare.

Esistono compromessi, come la ricerca a fascio che vedremo al livello 2, che tengono in gara poche frasi promettenti invece di una sola. Ma c'è una sorpresa ulteriore, che vedremo al livello 3: anche quando si trova davvero la frase più probabile, quella frase spesso non è un buon testo. Tende a essere piatta, generica, e a volte ripetitiva. Per questo gli assistenti campionano.

### Che cosa vuol dire per voi

Per chi trascrive, la conseguenza principale è questa: **ogni token scelto diventa contesto per i successivi**. Se il modello, a un certo punto della riga, ha scritto una forma regolarizzata, le parole seguenti verranno generate *dopo* quella forma, cioè in un contesto che ora contiene una forma standard in più. Non è garantito che questo produca altri errori, ma il meccanismo lo rende possibile: una scelta sbagliata non resta isolata, entra nelle premesse di tutto ciò che segue.

E c'è una seconda conseguenza, più sottile. Il testo che il modello vi restituisce non è «la lettura più probabile della pagina». È *una* sequenza, prodotta da una catena di scelte locali, ciascuna con la sua componente di caso o di miopia.

### Verifica

<details><summary>Che cosa vuol dire che la generazione è autoregressiva?</summary>

Che il modello produce un token alla volta, lo aggiunge al testo e usa il testo allungato per produrre il token successivo. Ogni scelta diventa parte del contesto delle scelte seguenti.
</details>

<details><summary>Perché il greedy non trova sempre la frase più probabile?</summary>

Perché sceglie il favorito a ogni passo senza guardare avanti. Un token meno probabile al primo passo può aprire una continuazione molto più probabile, e il prodotto delle probabilità della sequenza intera può risultare più alto.
</details>

<details><summary>Che differenza c'è fra greedy e campionamento quanto a ripetibilità?</summary>

Il greedy, con la stessa distribuzione, sceglie sempre lo stesso token: è deterministico. Il campionamento estrae a sorte secondo le probabilità, quindi due generazioni possono divergere.
</details>

### Riepilogo in cinque righe

1. Il modello genera un token alla volta e ogni token scelto entra nel contesto dei successivi.
2. La decodifica è la regola con cui, dalla distribuzione, si sceglie il token.
3. Il greedy prende sempre il favorito ed è deterministico; il campionamento estrae a sorte secondo le probabilità.
4. Il favorito a ogni passo non dà necessariamente la sequenza più probabile.
5. Il testo restituito è una sequenza fra molte possibili, non «la» lettura più probabile.

## Livello 2 · Approfondito

### Il modello giocattolo, per intero

Nel laboratorio c'è un programma che contiene un «modello» ridotto all'osso: una tabella che, date le ultime due parole scritte, dà le probabilità della parola successiva. Un modello vero calcola queste probabilità con il transformer, e guarda tutto il contesto, non solo due parole; ma il ciclo di generazione è identico. Le frasi possibili, di tre parole, sono nove. Eccole con le loro probabilità:

| sequenza | calcolo | probabilità |
|---|---|---|
| Et così l'anima | 0,40 × 0,90 × 0,60 | **0,216** |
| E così l'anima | 0,50 × 0,50 × 0,70 | 0,175 |
| Et così l'alma | 0,40 × 0,90 × 0,40 | 0,144 |
| E quando l'anima | 0,50 × 0,25 × 1 | 0,125 |
| E poi l'anima | 0,50 × 0,25 × 1 | 0,125 |
| Hor così l'anima | 0,10 × 1 × 1 | 0,100 |
| E così l'alma | 0,50 × 0,50 × 0,30 | 0,075 |
| Et quando l'anima | 0,40 × 0,05 × 1 | 0,020 |
| Et poi l'anima | 0,40 × 0,05 × 1 | 0,020 |

Il greedy produce «E così l'anima», 0,175. La sequenza più probabile è «Et così l'anima», 0,216.

### Mille generazioni

Che cosa succede se campioniamo mille volte? Il programma lo fa, e conta:

| volte su 1000 | sequenza |
|---|---|
| 242 | Et così l'anima |
| 163 | E così l'anima |
| 143 | Et così l'alma |
| 122 | E poi l'anima |
| 120 | E quando l'anima |
| 110 | Hor così l'anima |
| 61 | E così l'alma |
| 24 | Et poi l'anima |
| 15 | Et quando l'anima |

Guardate due cose. La prima: le frequenze seguono da vicino le probabilità della tabella precedente, con le oscillazioni del caso (242 contro 216 attesi, 163 contro 175). La seconda, più interessante: la *singola sequenza* più frequente comincia con «Et», ma le sequenze che cominciano con «E», sommate, sono di più (163 + 122 + 120 + 61 = 466 contro 424). Il campionamento rispetta le probabilità della frase intera, e quindi produce più spesso di ogni altra la frase che il greedy non trova mai. Ma la produce meno di una volta su quattro.

### La ricerca a fascio

Fra il greedy (una sola strada) e l'elenco completo (tutte le strade) c'è un compromesso: la **ricerca a fascio** (*beam search*). Si tengono in gara le k sequenze migliori; a ogni passo si prolungano tutte in tutti i modi possibili, e fra i prolungamenti si tengono di nuovo le k migliori. Con k = 1 è il greedy. Nel laboratorio, con k = 2, il fascio conserva «Et» al primo passo, perché è secondo, e al secondo passo scopre che «Et così» (0,36) batte «E così» (0,25). Trova la sequenza migliore.

La ricerca a fascio è stata per anni lo standard della traduzione automatica, dove c'è in genere una risposta «giusta» e il testo è breve. Negli assistenti conversazionali si usa poco, per le ragioni del livello 3.

### Nel vostro lavoro: che cosa c'è dietro una passata

Nel protocollo, la sezione «Controllo del non-determinismo (loop)» dice: «Decodifica deterministica ove possibile. Dove l'interfaccia o l'API lo consente, si adotta una decodifica a bassa/nulla temperatura» ([protocollo/Protocollo_v1.2.md](REPO:protocollo/Protocollo_v1.2.md)). Decodifica deterministica vuol dire, in sostanza, greedy. Ora potete vedere che cosa si guadagna e che cosa si perde.

Si guadagna ripetibilità: due passate greedy con la stessa distribuzione producono lo stesso testo (con le eccezioni numeriche della lezione 6.4). Si perde qualcosa che per voi è importante: il greedy sceglie *sempre* il favorito. Se il favorito è la forma regolarizzata, la scriverà ogni volta. Le note editoriali di A 31 mostrano un caso che somiglia molto a questo: all'unità cc. 4v-5r le due passate cieche di Claude sono risultate identiche carattere per carattere, e concordi anche su tre dei propri sei errori, fra cui `Collegio` per `Colleggio`. Non sappiamo con quale decodifica giri l'interfaccia di chat; sappiamo che il risultato si è comportato come un greedy: stabile e sbagliato negli stessi punti.

C'è anche una lezione sul «testo restituito». Quando ricevete una trascrizione, state guardando *una* delle sequenze possibili. Una seconda passata vi mostra un'altra estrazione dalla stessa urna, non una seconda opinione indipendente. È il motivo per cui il protocollo, dopo il primo lotto, scrive che «due passate dello stesso modello che coincidono valgono come una sola osservazione» ([docs/PARAMETRI.md](REPO:docs/PARAMETRI.md)).

### Verifica

<details><summary>Con un fascio di larghezza 1, che cosa si ottiene?</summary>

Il greedy: a ogni passo si tiene solo la sequenza migliore.
</details>

<details><summary>Nelle mille generazioni la sequenza più frequente comincia con «Et», ma le sequenze con «E» sono di più. Come è possibile?</summary>

Perché la probabilità di «E» (50%) si divide fra molte continuazioni (così, quando, poi, e due forme di «anima»), mentre quella di «Et» (40%) si concentra quasi tutta su «così». La singola sequenza con «Et» è la più probabile, ma l'insieme delle sequenze con «E» pesa di più.
</details>

<details><summary>Perché due passate greedy identiche non vi dicono che la lettura è giusta?</summary>

Perché il greedy sceglie sempre il favorito: due passate identiche mostrano soltanto che la distribuzione non è cambiata. Se il favorito è la forma sbagliata, lo sarà in entrambe.
</details>

## Livello 3 · Esperto

### La probabilità di una sequenza

Un modello autoregressivo fattorizza la probabilità di una sequenza x₁ … x_n come

P(x₁ … x_n) = Π_t P(x_t | x₁ … x_{t−1})

e in log-probabilità, più comoda:

log P(x₁ … x_n) = Σ_t log P(x_t | x₁ … x_{t−1})

La decodifica che cerca la sequenza di massima probabilità (*MAP decoding*) risolve argmax_x log P(x), un problema la cui dimensione cresce come V^n. Il greedy è l'approssimazione più semplice; la ricerca a fascio con larghezza k ne è una generalizzazione che costa circa k volte di più.

Un difetto noto della ricerca a fascio e della massima probabilità in generale: poiché ogni token aggiunto moltiplica per un numero minore di 1, le sequenze brevi sono favorite. Nella pratica si normalizza il punteggio per la lunghezza, con una correzione scelta a mano.

### La degenerazione del testo più probabile

Holtzman e altri (2019) hanno mostrato che il testo prodotto massimizzando la probabilità, con il greedy o con la ricerca a fascio, è sistematicamente diverso dal testo umano: più ripetitivo e più prevedibile. Il testo umano, misurato con la probabilità che il modello stesso gli assegna, non sta mai nella zona di massima probabilità: contiene continuamente scelte un po' sorprendenti. Massimizzare la probabilità produce dunque un testo *innaturale*, e talvolta cicli di ripetizione da cui il modello non esce, perché ogni ripetizione rende più probabile la successiva. Il campionamento rimedia, ma pesca a volte nella coda dei token assurdi. Di qui i filtri della lezione 6.3.

Per la trascrizione questa osservazione ha un rovescio interessante. Il testo di un manoscritto, rispetto all'italiano che il modello conosce meglio, è *ancora più* sorprendente del testo umano ordinario: grafie latineggianti, oscillazioni, forme dialettali. Una decodifica che cerca la probabilità massima va esattamente nella direzione opposta a quella in cui sta il testimone.

### Vincoli e varianti

Due sviluppi pratici usano lo stesso ciclo.

- **Decodifica vincolata.** Se l'uscita deve rispettare un formato, per esempio un JSON con certi campi, si può porre a meno infinito, prima della softmax, il logit di ogni token che violerebbe il formato. È la maschera della lezione 4.2 applicata al vocabolario invece che alle posizioni. Le funzioni di «uscita strutturata» delle API si basano su idee di questo tipo.
- **Decodifica speculativa.** Un modello piccolo e veloce propone alcuni token, il modello grande li verifica in un solo passaggio e accetta o corregge. Con la regola di accettazione giusta, la distribuzione dei testi prodotti è esattamente quella del modello grande (Leviathan e altri, 2023; Chen e altri, 2023). Cambia la velocità, non il risultato in distribuzione.

E i modelli «che ragionano»? Generano prima una lunga sequenza di token di ragionamento e poi la risposta, ma sempre con lo stesso ciclo autoregressivo. Il ragionamento diventa contesto per la risposta, esattamente come ogni token diventa contesto per il successivo.

### Letture del livello 3

- Ari Holtzman e altri, *The Curious Case of Neural Text Degeneration*, 2019 (ICLR 2020): sezioni 1-3, con le figure sulla probabilità del testo umano.
- Yaniv Leviathan, Matan Kalman, Yossi Matias, *Fast Inference from Transformers via Speculative Decoding*, ICML 2023.
- Charlie Chen e altri, *Accelerating Large Language Model Decoding with Speculative Sampling*, DeepMind, 2023.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | [Patrick von Platen, *How to generate text*](https://huggingface.co/blog/how-to-generate), blog di Hugging Face, fino alla sezione «Sampling» | 40 min | le figure ad albero del greedy e del beam search | nel suo esempio, quale sequenza il greedy perde, e con quale probabilità? |
| 2 | Andrej Karpathy, *Let's build GPT: from scratch, in code, spelled out* (YouTube, 2023), la funzione `generate` | 30 min | il ciclo che aggiunge un token e ricomincia | dove, nel codice, il token scelto rientra nel contesto? |
| 3 | Holtzman e altri, 2019, figura 2 e sezione 3 | 40 min | la curva della probabilità per token del testo umano contro quella del beam search | perché il testo umano «oscilla» e quello del beam no? |
| 4 | Il programma del laboratorio | 30 min | il confronto fra greedy e fascio | con quali probabilità iniziali il greedy trova la sequenza migliore? |
| 5 | [docs/PARAMETRI.md](REPO:docs/PARAMETRI.md), sezione «Ruolo del loop K» | 20 min | la frase sulle due passate che valgono come una | come la spieghereste con l'immagine dell'urna? |

## Percorsi trasversali che passano da qui

- **Dal manoscritto al modello** (moduli 3 → 4 → 6): il vettore era diventato distribuzione nella lezione 6.1; qui la distribuzione diventa una sequenza di parole, un token alla volta.
- **Capire perché il modello regolarizza e allucina** (moduli 1 → 5 → 6 → 12): la decodifica deterministica sceglie sempre il favorito, e sulle forme rare il favorito è spesso la forma regolarizzata; ogni scelta, poi, diventa contesto per le successive.

## Laboratorio 6.2 · Il copista miope

**Che cosa vi serve**: Python 3, nient'altro. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Copiate il programma in un file `decodifica.py` ed eseguitelo.

```python
# Generare un token alla volta: greedy, campionamento, ricerca a fascio.
# Il "modello" è una tabella costruita a mano: per ogni contesto (le ultime
# parole scritte) dà le probabilità della parola successiva. Un LLM vero
# calcola queste probabilità con il transformer, ma il ciclo è identico.
import random, math

modello = {
    ("<inizio>",):          {"E": 0.50, "Et": 0.40, "Hor": 0.10},
    ("<inizio>", "E"):      {"così": 0.50, "quando": 0.25, "poi": 0.25},
    ("<inizio>", "Et"):     {"così": 0.90, "quando": 0.05, "poi": 0.05},
    ("<inizio>", "Hor"):    {"così": 1.00},
    ("E", "così"):          {"l'anima": 0.70, "l'alma": 0.30},
    ("Et", "così"):         {"l'anima": 0.60, "l'alma": 0.40},
    ("Hor", "così"):        {"l'anima": 1.00},
    ("E", "quando"):        {"l'anima": 1.00},
    ("E", "poi"):           {"l'anima": 1.00},
    ("Et", "quando"):       {"l'anima": 1.00},
    ("Et", "poi"):          {"l'anima": 1.00},
}
LUNGHEZZA = 3

def distribuzione(testo):
    contesto = tuple(testo[-2:])           # il modello guarda le ultime due parole
    return modello[contesto]

def greedy():
    testo = ["<inizio>"]
    for _ in range(LUNGHEZZA):
        p = distribuzione(testo)
        testo.append(max(p, key=p.get))    # sempre il favorito
    return testo[1:]

def campiona(rng):
    testo = ["<inizio>"]
    for _ in range(LUNGHEZZA):
        p = distribuzione(testo)
        r, cum = rng.random(), 0.0
        for parola, prob in p.items():
            cum += prob
            if r < cum:
                break
        testo.append(parola)
    return testo[1:]

def probabilita(seq):
    testo, prob = ["<inizio>"], 1.0
    for parola in seq:
        prob *= distribuzione(testo)[parola]
        testo.append(parola)
    return prob

def tutte():                               # elenca tutte le sequenze possibili
    sequenze = [["<inizio>"]]
    for _ in range(LUNGHEZZA):
        sequenze = [s + [w] for s in sequenze for w in distribuzione(s)]
    return [s[1:] for s in sequenze]

g = greedy()
print("greedy:   ", " ".join(g), f"  p = {probabilita(g):.3f}")
migliore = max(tutte(), key=probabilita)
print("migliore: ", " ".join(migliore), f"  p = {probabilita(migliore):.3f}")

rng = random.Random(7)
print("\ncinque generazioni per campionamento:")
for _ in range(5):
    s = campiona(rng)
    print("  ", " ".join(s), f"  p = {probabilita(s):.3f}")
```

Dovete ottenere esattamente questo:

```
greedy:    E così l'anima   p = 0.175
migliore:  Et così l'anima   p = 0.216

cinque generazioni per campionamento:
   E così l'anima   p = 0.175
   E quando l'anima   p = 0.125
   E quando l'anima   p = 0.125
   E così l'anima   p = 0.175
   E poi l'anima   p = 0.125
```

Domanda: nelle cinque generazioni la sequenza migliore non compare mai. Che cosa ne concludete?

<details><summary>Risposta</summary>

Niente di sicuro: cinque estrazioni sono poche, e la sequenza migliore ha una probabilità di circa il 22%, quindi l'assenza in cinque prove capita in circa un caso su tre (0,784 elevato alla 5 fa circa 0,30). È la prima lezione sul campionamento: poche passate non bastano a stimare una distribuzione.
</details>

### Passo 2. Mille generazioni

Aggiungete in fondo:

```python
# Passo 2: mille generazioni
from collections import Counter
rng = random.Random(1)
conta = Counter(" ".join(campiona(rng)) for _ in range(1000))
print("\nmille generazioni:")
for seq, n in conta.most_common():
    print(f"{n:4d}  {seq}")
```

In fondo all'output deve comparire:

```
mille generazioni:
 242  Et così l'anima
 163  E così l'anima
 143  Et così l'alma
 122  E poi l'anima
 120  E quando l'anima
 110  Hor così l'anima
  61  E così l'alma
  24  Et poi l'anima
  15  Et quando l'anima
```

Domanda: confrontate i conteggi con le probabilità della tabella del livello 2. Qual è lo scarto più grande?

<details><summary>Risposta</summary>

«Et così l'anima»: 242 osservati contro 216 attesi, 26 in più. Tutti gli altri scarti sono più piccoli. Su mille estrazioni scarti di questa grandezza sono normali; cambiate il seme `random.Random(1)` per vederne di diversi.
</details>

### Passo 3. La ricerca a fascio

Aggiungete ancora:

```python
# Passo 3: ricerca a fascio
def fascio(larghezza):
    fasci = [["<inizio>"]]
    for _ in range(LUNGHEZZA):
        candidati = [f + [w] for f in fasci for w in distribuzione(f)]
        candidati.sort(key=lambda s: probabilita(s[1:]), reverse=True)
        fasci = candidati[:larghezza]
    return fasci[0][1:]

for k in (1, 2):
    b = fascio(k)
    print(f"fascio di larghezza {k}:", " ".join(b), f"  p = {probabilita(b):.3f}")
```

Le ultime due righe devono essere:

```
fascio di larghezza 1: E così l'anima   p = 0.175
fascio di larghezza 2: Et così l'anima   p = 0.216
```

Domanda: perché basta un fascio di larghezza 2?

<details><summary>Risposta</summary>

Perché la sequenza migliore comincia con il secondo candidato del primo passo. Con due posti in gara, «Et» sopravvive al primo passo; al secondo, «Et così» (0,36) supera «E così» (0,25) e la strada giusta resta in testa fino alla fine.
</details>

### Passo 4. Cambiate il primo passo

Nella prima riga della tabella cambiate le probabilità in `{"E": 0.50, "Et": 0.30, "Hor": 0.20}` e rieseguite. Le prime due righe devono diventare:

```
greedy:    E così l'anima   p = 0.175
migliore:  Hor così l'anima   p = 0.200
```

Domanda: «Hor» era il terzo candidato, con appena il 20%. Come ha fatto a vincere?

<details><summary>Risposta</summary>

Perché dopo «Hor» il modello giocattolo è certo di tutto il resto: «così» al 100%, «l'anima» al 100%. La probabilità della sequenza resta 0,20. Le altre strade, invece, perdono probabilità a ogni passo, dividendola fra più continuazioni. Una scelta iniziale poco probabile ma seguita da passi «obbligati» può battere una scelta iniziale forte seguita da passi incerti.
</details>

### Passo 5. Il conto che rende impossibile cercare tutto

Rimettete la tabella originale. In un interprete Python calcolate quante sequenze di 20 token esistono con un vocabolario di 50.000 voci:

```python
print(f"{50000**20:.2e}", len(str(50000**20)))
```

Dovete ottenere `9.54e+93 94`. Domanda: nel nostro programma `tutte()` elenca 9 sequenze. Quante ne elencherebbe se ogni contesto avesse tre continuazioni possibili e la lunghezza fosse 20?

<details><summary>Risposta</summary>

3 elevato alla 20, circa 3,5 miliardi. Già con tre continuazioni l'elenco completo diventa impraticabile per frasi di lunghezza normale; con decine di migliaia di continuazioni, come in un modello vero, è fuori questione. Per questo esistono il greedy, il fascio e il campionamento.
</details>
