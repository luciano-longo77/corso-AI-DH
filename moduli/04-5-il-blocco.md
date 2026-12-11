# Lezione 4.5 · Il blocco completo: MLP, residui, normalizzazione

**Parte**: Modulo 4 · Il transformer · lezione 5 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, 45 minuti · laboratorio, 50 minuti
**Percorsi**: P2, P5, P6

## Dove eravamo rimasti

Abbiamo ormai tutti i pezzi dell'attenzione. Ogni token guarda gli altri (lezione 4.2), lo fa con molte teste, per ragioni diverse (lezione 4.3), e sa dove si trova e a che distanza sono gli altri (lezione 4.4).

Ma l'attenzione fa una cosa sola: **raccoglie**. Prende informazioni dagli altri token e le mescola con una media pesata. Oggi vediamo che cosa succede dopo la raccolta, e come si costruisce un modello impilando decine di volte lo stesso meccanismo senza che crolli. Il concetto della lezione: **il blocco transformer**, l'unità che si ripete, con il suo canale centrale, il flusso residuo.

## Livello 1 · Essenziale

### Raccogliere non basta

Pensate a come lavorate voi su c. 2r. Prima raccogliete: `cenzo` viene dopo `Vin`, nell'elenco dei fratelli, dopo «il 3(z)o». Poi *elaborate*: ah, allora è *Vincenzo*, un nome proprio, il terzo dei quattro fratelli, e più avanti il testo dirà che i primi tre entrarono nella Compagnia di Gesù. Questo secondo momento non è più guardare la pagina: è collegare quello che avete raccolto a quello che sapete.

L'attenzione fa solo il primo momento. E c'è un motivo tecnico per cui non può fare il secondo: è fatta di medie pesate, cioè di somme e moltiplicazioni per numeri. Ricordate dal modulo 2 che una rete senza funzioni non lineari, per quanti strati abbia, equivale a una sola trasformazione lineare. Per «elaborare» serve una non linearità.

### La rete MLP: ogni token pensa da solo

Per questo, dopo l'attenzione, ogni blocco contiene una piccola rete neurale del tipo che conoscete dal modulo 2, chiamata **MLP** (*multilayer perceptron*, percettrone a più strati) o anche rete *feed-forward*. Fa tre cose:

1. **allarga** il vettore del token: nel transformer originale da 512 a 2048 numeri, quattro volte tanto;
2. applica una **funzione non lineare** a ciascun numero, per esempio azzera i negativi (la ReLU del modulo 2);
3. **restringe** di nuovo il vettore alla misura di partenza.

La differenza fondamentale con l'attenzione: la MLP lavora su **ogni token separatamente**. Non guarda i vicini. È il momento in cui ogni token, dopo aver raccolto, pensa per conto suo.

E dove sta, allora, quello che il modello «sa»? Gli studi di interpretabilità suggeriscono che buona parte delle associazioni fattuali, come il legame fra un nome e le cose che gli si collegano, sia immagazzinata proprio negli strati MLP (Geva e altri, 2021; Meng e altri, 2022). Lo strato largo funziona un po' come una grande tabella di schede: ogni neurone si accende per certi schemi del vettore in ingresso e, quando si accende, aggiunge al vettore una certa informazione.

### Il flusso residuo: il margine annotato

Ora arriva il pezzo più importante della lezione, e forse il meno noto. Un modello grande impila decine di blocchi. Se ogni blocco *sostituisse* il vettore del token con uno nuovo, dopo decine di sostituzioni dell'informazione iniziale non resterebbe niente. È il problema del taccuino della lezione 4.1, in verticale invece che in orizzontale.

La soluzione è la **connessione residua**: ogni parte del blocco, attenzione e MLP, non sostituisce il vettore ma gli **somma** il proprio contributo.

Pensate a un esemplare di un libro antico passato per molte mani. Il testo stampato resta lì, sempre leggibile. Ogni lettore aggiunge in margine le sue postille: uno annota un rimando, un altro corregge un refuso, un terzo aggiunge una data. Le postille si accumulano, ma non cancellano il testo né le postille precedenti. Chi apre il libro alla fine vede tutto insieme.

Il vettore di ogni token, attraverso i blocchi, è come quell'esemplare. Lo si chiama **flusso residuo** (*residual stream*): un canale che attraversa tutto il modello, in cui l'embedding iniziale resta presente e ogni attenzione e ogni MLP scrivono le loro postille.

### Che cosa succede senza

Nel laboratorio lo misuriamo. Prendiamo quattro token, con vettori di partenza casuali, e li facciamo passare per 32 blocchi con pesi casuali, una volta con le connessioni residue e una volta senza. Poi chiediamo: dopo n blocchi, `cenzo` e `il` sono ancora distinguibili? La misura è la similarità coseno del modulo 3: 1 vuol dire che i due vettori puntano nella stessa direzione.

| blocchi | con residui | senza residui |
|---|---|---|
| 0 | −0,32 | −0,32 |
| 2 | 0,02 | 0,92 |
| 8 | −0,15 | **1,00** |
| 32 | 0,45 | **1,00** |

Senza residui, dopo otto blocchi `cenzo` e `il` sono diventati **lo stesso vettore**. L'attenzione continua a fare medie delle medie, e alla fine tutto si mescola in un'unica poltiglia. Con i residui, i due token restano distinti anche dopo 32 blocchi, perché ciascuno conserva il proprio testo sotto le postille.

### La normalizzazione: regolare il volume

Il terzo accorgimento è più modesto ma indispensabile. Sommando postille su postille, i numeri del flusso tendono a crescere, o a oscillare molto da un token all'altro. Prima di ogni attenzione e di ogni MLP, quindi, il blocco prende una copia del vettore e la **normalizza**: la riporta a una scala standard, come si regola il volume prima di registrare. Il flusso principale non viene toccato; si normalizza solo la copia che la parte del blocco legge. Si chiama **normalizzazione di strato** (*layer normalization*) o, nella variante più semplice che usa il nostro programma, **RMSNorm**.

### Il blocco completo, e la pila

Mettiamo tutto insieme. Un blocco fa:

1. normalizza una copia del vettore, la passa all'attenzione a più teste, **somma** il risultato al vettore;
2. normalizza una copia del nuovo vettore, la passa alla MLP, **somma** il risultato.

Il modello intero è: embedding dei token (con l'informazione di posizione), poi decine di blocchi uguali nella struttura ma ciascuno con i suoi pesi, poi un'ultima normalizzazione e una matrice che trasforma il vettore dell'ultima posizione in un punteggio per ogni token del vocabolario. Questi punteggi si chiamano **logit**, e la softmax li trasforma nella distribuzione di probabilità del token successivo, che studierete nel modulo 6.

### Che cosa sono i «miliardi di parametri»

Ora potete contarli. Quasi tutti i parametri stanno nei blocchi: in ciascuno, circa 4 × d × d per le tabelle dell'attenzione (lo avete visto nella lezione 4.3) e 8 × d × d per la MLP, che allarga a 4d e poi restringe. Totale, circa **12 × d × d per blocco**. Le MLP pesano il doppio dell'attenzione.

Il programma del laboratorio fa il conto per due architetture descritte pubblicamente. Per GPT-2 nella versione piccola, con d = 768 e 12 blocchi, ottiene 124.439.808 parametri. Per GPT-3, con d = 12.288 e 96 blocchi, ottiene circa 174,6 miliardi; l'articolo dichiara 175 miliardi. Nessuno di questi numeri contiene una regola leggibile: tutto quello che il modello fa nasce da queste matrici, moltiplicate blocco dopo blocco.

### Verifica

<details><summary>Che cosa fa la MLP che l'attenzione non può fare?</summary>

Applica una trasformazione non lineare al vettore di ogni token, separatamente. L'attenzione raccoglie dagli altri con medie pesate, che sono operazioni lineari nei valori; la MLP elabora ciò che è stato raccolto.
</details>

<details><summary>Che cosa vuol dire che una connessione è «residua»?</summary>

Che l'uscita di una parte del blocco viene sommata al vettore d'ingresso invece di sostituirlo. Così l'informazione precedente resta nel flusso e ogni parte aggiunge il suo contributo.
</details>

<details><summary>Perché i parametri di un blocco sono circa 12 × d × d?</summary>

Perché l'attenzione ha quattro matrici d × d (W_Q, W_K, W_V, W_O, sommando tutte le teste) e la MLP due matrici d × 4d, cioè 8 × d × d.
</details>

### Riepilogo in cinque righe

1. L'attenzione raccoglie; la MLP, token per token e con una non linearità, elabora.
2. Le connessioni residue sommano i contributi invece di sostituire il vettore: nasce il flusso residuo.
3. Senza residui, dopo pochi blocchi i token diventano indistinguibili.
4. La normalizzazione riporta a scala standard la copia del vettore che ogni parte legge.
5. Un blocco vale circa 12 × d × d parametri, due terzi nella MLP; i modelli impilano decine di blocchi.

## Livello 2 · Approfondito

### L'esperimento completo

Ecco la tabella intera del laboratorio. Le colonne A misurano quanto `cenzo` somiglia ancora a sé stesso all'ingresso; le colonne B quanto somiglia a `il`.

| blocchi | con residui, A | con residui, B | senza residui, A | senza residui, B |
|---|---|---|---|---|
| 0 | 1,00 | −0,32 | | |
| 1 | 0,92 | −0,06 | −0,21 | −0,43 |
| 2 | 0,92 | 0,02 | 0,56 | 0,92 |
| 4 | 0,86 | −0,09 | 0,22 | 0,91 |
| 8 | 0,55 | −0,15 | 0,37 | 1,00 |
| 16 | 0,35 | 0,00 | 0,77 | 1,00 |
| 32 | 0,47 | 0,45 | −0,79 | 1,00 |

Leggiamola. Con i residui, `cenzo` cambia gradualmente (A scende da 1 a circa 0,5) ma resta un individuo, distinto da `il` (B intorno a zero per molti blocchi). Senza residui, già dopo un blocco `cenzo` non somiglia più a sé stesso, e dall'ottavo blocco è identico a `il`. A quel punto la colonna A senza residui non significa più niente: oscilla perché tutti i token sono diventati lo stesso vettore, che vaga.

Una precisazione onesta: i blocchi del programma hanno pesi casuali, non addestrati. Un modello vero impara a scrivere nel flusso cose utili. Ma l'esperimento mostra un fatto strutturale: l'attenzione, che fa medie, tende di per sé a rendere i token sempre più simili, e i residui sono ciò che impedisce il collasso.

### Quanto scrive ogni parte

Nel programma c'è una costante, `CONTRIBUTO`, che vale 0,2: riduce i pesi delle matrici che scrivono nel flusso, W_O e la seconda matrice della MLP. È una scelta che imita i modelli veri. Nell'articolo di GPT-2, per esempio, gli autori scrivono di aver ridotto all'inizializzazione i pesi degli strati residui di un fattore 1/√N, con N il numero di strati residui. Il senso è questo: se ognuno di molti blocchi scrive tanto, la somma dei contributi sommerge il testo originale.

Nel laboratorio porterete `CONTRIBUTO` a 1,0. Con i residui, la colonna A crolla subito (0,33 dopo un blocco) e la colonna B sale fino a 0,84: i residui aiutano ancora, ma le postille scritte in grande coprono il testo.

### Le scelte che cambiano da un modello all'altro

Lo schema del blocco è stabile dal 2017, ma i dettagli no. Tre esempi.

- **La posizione della normalizzazione.** Nel transformer originale si normalizzava *dopo* la somma residua (*post-norm*). Dal GPT-2 in poi è diffusa la normalizzazione *prima* di ogni parte, sulla copia (*pre-norm*), che rende più stabile l'addestramento di pile profonde. Il nostro programma usa la seconda.
- **La funzione non lineare.** L'originale usava la ReLU, GPT-2 e BERT la GELU, una versione «morbida» della ReLU. Molti modelli recenti usano varianti dette *gated*, come SwiGLU, in cui una parte del vettore allargato fa da «rubinetto» per l'altra.
- **La normalizzazione.** La *layer normalization* sottrae la media e divide per la deviazione standard; la RMSNorm divide soltanto per la radice della media dei quadrati, ed è più economica.

### L'ultimo passo: dal vettore alla parola

Alla fine della pila, il vettore dell'ultima posizione viene moltiplicato per una matrice che ha una colonna per ogni token del vocabolario: ne escono i logit. In GPT-2 quella matrice è la stessa tabella degli embedding usata all'ingresso, riusata al contrario: per questo nel conto dei parametri del programma non compare una matrice d'uscita separata. Il token che il modello ritiene più probabile è quello il cui embedding somiglia di più, nel senso del prodotto scalare, al vettore finale.

### I conti dei parametri

| modello | d | blocchi | parametri contati dal programma | quota nei blocchi |
|---|---|---|---|---|
| GPT-2 piccolo | 768 | 12 | 124.439.808 | 68,3% |
| GPT-3 | 12.288 | 96 | 174.604.259.328 | 99,6% |

Nel modello piccolo quasi un terzo dei parametri sta fuori dai blocchi, soprattutto nella tabella degli embedding: 50.257 token per 768 numeri. Nel modello grande la tabella è una briciola: crescendo d, i blocchi crescono con il quadrato e il vocabolario solo linearmente. Il nostro conto per GPT-3 si discosta di poco dai 175 miliardi dichiarati perché semplifica alcuni dettagli; quello per GPT-2 piccolo coincide con il conteggio sui pesi pubblicati.

### Nel vostro lavoro: la conoscenza che spinge

Le note editoriali registrano che Gemini scrive `segno` per `segne` «stabilmente, due volte su due», e commentano che in casi come questo il modello «non è incerto: è sicuro, e completa la forma attesa». Il Prompt A, nella regola R9, lo dice in forma di principio: «La forma attesa non è la forma scritta».

La lezione 4.3 vi ha mostrato una spinta che viene dal *contesto*: la copia di ciò che è già nella pagina. Questa lezione ve ne mostra una seconda, che viene dai *pesi*. *segno* è una parola italiana frequentissima, e un modello l'ha incontrata innumerevoli volte in addestramento; *segne* è una forma rara. Se, come suggeriscono gli studi citati, le associazioni lessicali e fattuali stanno in buona parte nelle MLP, allora ogni blocco può aggiungere al flusso residuo una postilla del tipo «qui ci si aspetta *segno*». È un'interpretazione meccanica, non una misura fatta su quei modelli. Ma spiega bene perché le due spinte, contesto e conoscenza, vadano contrastate con strumenti diversi: la prima con ciò che mettete nel prompt, la seconda solo con un segnale forte dall'immagine e con la validazione sull'originale.

### Verifica

<details><summary>Nell'esperimento, perché senza residui la colonna B arriva a 1,00?</summary>

Perché l'attenzione fa medie di vettori e, applicata molte volte senza che nulla conservi l'informazione di partenza, rende tutti i token uguali. I residui conservano in ogni token il suo vettore d'origine.
</details>

<details><summary>Perché nei modelli veri si riducono all'inizio i pesi che scrivono nel flusso residuo?</summary>

Perché i contributi di molti blocchi si sommano: se ciascuno è grande, la somma sommerge l'informazione iniziale e rende instabile l'addestramento. Nel laboratorio, con `CONTRIBUTO` = 1,0, i token diventano molto più simili fra loro.
</details>

<details><summary>Perché in GPT-3 quasi tutti i parametri stanno nei blocchi, e in GPT-2 piccolo no?</summary>

Perché i blocchi crescono con il quadrato di d e la tabella degli embedding solo linearmente. Con d grande, la tabella diventa una frazione trascurabile.
</details>

## Livello 3 · Esperto

### Le formule del blocco

Nella forma pre-norm, per ogni blocco ℓ:

x ← x + MultiTesta(Norm(x))
x ← x + MLP(Norm(x))

con MLP(x) = W₂ · φ(W₁ · x + b₁) + b₂, dove W₁ porta da d a 4d (in genere), φ è la non linearità e W₂ riporta a d. Nella variante SwiGLU: MLP(x) = W₂ · ( Swish(W₁ · x) ⊙ (W₃ · x) ), con tre matrici invece di due; per mantenere il conto dei parametri si riduce in genere la larghezza interna.

Le normalizzazioni, per un vettore x di d componenti con media μ e deviazione standard σ:

LayerNorm(x) = γ ⊙ (x − μ) / σ + β
RMSNorm(x) = γ ⊙ x / √( (1/d) Σ xᵢ² )

con γ e β parametri appresi di d componenti ciascuno. Nel nostro programma γ = 1 e non c'è β.

### Il flusso residuo come canale di comunicazione

Srotolando le somme, il vettore finale di un token è

x_finale = embedding + Σ (contributi di tutte le teste di tutti i blocchi) + Σ (contributi di tutte le MLP)

Ogni componente legge dal flusso con una proiezione lineare (preceduta dalla normalizzazione) e vi scrive con una somma. Elhage e altri (2021) propongono di vedere il flusso come un canale di comunicazione, con sottospazi usati da componenti diversi per passarsi informazioni: è la cornice in cui si descrivono la composizione fra teste della lezione 4.3 e i circuiti. Un corollario pratico è la *logit lens* (proposta in un post pubblico del 2020 firmato nostalgebraist): applicando la matrice d'uscita al flusso a metà pila, si può vedere quale token il modello «preferirebbe» a quel punto, e come la previsione si forma strato dopo strato.

### Il collasso senza residui

Dong, Cordonnier e Loukas (2021) hanno dimostrato che una pila di sole attenzioni, senza residui né MLP, perde «rango» con la profondità a velocità doppiamente esponenziale: le righe della matrice dei token convergono verso un unico vettore. È il fenomeno della colonna B. Gli autori mostrano anche che i residui sono il fattore decisivo per evitarlo, più delle MLP.

### Dove sta la conoscenza

Geva e altri (2021) leggono la MLP come una memoria chiave-valore: le righe di W₁ fanno da chiavi che si attivano su schemi dell'ingresso, le colonne di W₂ da valori che vengono scritti nel flusso. Meng e altri (2022), con il metodo ROME, localizzano associazioni fattuali in strati MLP intermedi e mostrano che modificando un solo strato si può cambiare un singolo fatto «ricordato» dal modello. Sono risultati ottenuti su modelli aperti di dimensioni modeste; quanto valgano tali e quali per i modelli più grandi è oggetto di ricerca.

### Parametri e calcolo

Con N parametri nei blocchi, il passaggio in avanti costa circa 2 · N operazioni per token, più il termine dell'attenzione che cresce con la lunghezza del contesto (Kaplan e altri, 2020, che stimano in circa 6 · N per token il costo dell'addestramento). È il collegamento fra il conto di questa lezione e i costi del modulo 11.

### Letture del livello 3

- Elhage e altri, *A Mathematical Framework for Transformer Circuits*, 2021, sezione sul flusso residuo.
- Geva, Schuster, Berant e Levy, *Transformer Feed-Forward Layers Are Key-Value Memories*, 2021.
- Meng, Bau, Andonian e Belinkov, *Locating and Editing Factual Associations in GPT*, 2022.
- Dong, Cordonnier e Loukas, *Attention is Not All You Need: Pure Attention Loses Rank Doubly Exponentially with Depth*, 2021.
- Xiong e altri, *On Layer Normalization in the Transformer Architecture*, 2020.

## Percorso di studio guidato

Seguite quest'ordine. Il tempo è indicativo.

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | 3Blue1Brown, *How might LLMs store facts* (YouTube, serie *Neural networks*, capitolo 7) | 25 min | l'esempio della MLP che «aggiunge» un fatto al vettore | che cosa corrisponde, nel video, alle righe di W₁ e alle colonne di W₂? |
| 2 | [Jay Alammar, *The Illustrated Transformer*](https://jalammar.github.io/illustrated-transformer/), sezione «The Residuals» | 15 min | dove stanno somma e normalizzazione nel blocco originale | è post-norm o pre-norm? |
| 3 | Andrej Karpathy, *Let's build GPT: from scratch, in code, spelled out* (YouTube, 2023), le parti su feed-forward, residui e layer norm | 45 min | come cambia la perdita aggiungendo un pezzo alla volta | quale accorgimento produce il miglioramento più netto? |
| 4 | Elhage e altri, 2021, sezione sul flusso residuo | 45 min | l'idea dei sottospazi | perché gli autori parlano di «larghezza di banda» del flusso? |
| 5 | Meng e altri, 2022, introduzione e figure | 40 min | come localizzano un fatto in uno strato | che cosa vuol dire «modificare un fatto» in un modello? |

## Percorsi trasversali che passano da qui

- **Dal manoscritto al modello** (moduli 3 → 4 → 6): qui il vettore del token attraversa tutto il modello, e all'uscita diventa un punteggio per ogni parola possibile: il ponte con il modulo 6.
- **La matematica minima** (moduli 1 → 2 → 4 → 5): somme, normalizzazioni, il conto 12 × d × d; e la similarità coseno del modulo 3 usata come strumento di misura.
- **L'AI in un progetto di ricerca** (moduli 4 → 5 → 11 → 12): il numero di parametri determina il costo di ogni token generato; i fornitori dei modelli commerciali, in genere, non lo pubblicano.

## Laboratorio 4.5 · Trentadue blocchi e un conto

**Che cosa vi serve**: Python 3 e un browser. **Tempo**: 50 minuti.

### Passo 1. Eseguite il programma

Copiate il programma in un file `blocco.py` ed eseguitelo con `python3 blocco.py`.

```python
# Il blocco transformer: flusso residuo, normalizzazione, MLP.
# Parte 1: impiliamo molti blocchi con pesi casuali (seme fisso) e misuriamo
#          quanto il vettore di 'cenzo' resta riconoscibile, con e senza
#          connessioni residue.
# Parte 2: contiamo i parametri di due architetture descritte pubblicamente.
import math, random

random.seed(4)
D = 8                       # dimensione del vettore di ogni token (piccola)
token = ["il", "3(z)o", "Vin", "cenzo"]
X0 = [[random.gauss(0, 1) for _ in range(D)] for _ in token]

def matrice(r, c, scala):
    return [[random.gauss(0, scala) for _ in range(c)] for _ in range(r)]

def matmul(A, B):
    return [[sum(a * b for a, b in zip(r, c)) for c in zip(*B)] for r in A]

def softmax(v):
    m = max(v); e = [math.exp(x - m) for x in v]; s = sum(e)
    return [x / s for x in e]

def rmsnorm(x):             # riporta ogni vettore a "lunghezza media" 1
    r = math.sqrt(sum(v * v for v in x) / len(x) + 1e-6)
    return [v / r for v in x]

def attenzione(X, Wq, Wk, Wv, Wo):
    Q, K, V = matmul(X, Wq), matmul(X, Wk), matmul(X, Wv)
    out = []
    for i in range(len(X)):
        p = softmax([sum(a * b for a, b in zip(Q[i], K[j])) / math.sqrt(D)
                     for j in range(i + 1)])            # maschera causale
        out.append([sum(p[j] * V[j][c] for j in range(i + 1)) for c in range(D)])
    return matmul(out, Wo)

def mlp(X, W1, W2):         # D -> 4D -> D, con ReLU in mezzo, token per token
    H = [[max(0.0, h) for h in riga] for riga in matmul(X, W1)]
    return matmul(H, W2)

CONTRIBUTO = 0.2           # quanto "scrive" ogni parte nel flusso (piccolo, come
                           # nelle inizializzazioni dei modelli veri)
def blocco_casuale():
    s = 1 / math.sqrt(D)
    return ([matrice(D, D, s) for _ in range(3)] + [matrice(D, D, CONTRIBUTO * s)],
            matrice(D, 4 * D, s), matrice(4 * D, D, CONTRIBUTO / math.sqrt(4 * D)))

def coseno(a, b):
    return sum(x * y for x, y in zip(a, b)) / math.sqrt(
        sum(x * x for x in a) * sum(y * y for y in b))

blocchi = [blocco_casuale() for _ in range(32)]

def pila(n, residui):
    X = [riga[:] for riga in X0]
    for (Wq, Wk, Wv, Wo), W1, W2 in blocchi[:n]:
        a = attenzione([rmsnorm(x) for x in X], Wq, Wk, Wv, Wo)
        X = [[x + d for x, d in zip(xr, ar)] for xr, ar in zip(X, a)] if residui else a
        m = mlp([rmsnorm(x) for x in X], W1, W2)
        X = [[x + d for x, d in zip(xr, mr)] for xr, mr in zip(X, m)] if residui else m
    return X

print("A: coseno fra 'cenzo' dopo n blocchi e 'cenzo' all'ingresso")
print("B: coseno fra 'cenzo' e 'il' dopo n blocchi (1 = indistinguibili)")
print(f"{'blocchi':>8s} {'con residui A':>14s} {'B':>6s} {'senza residui A':>16s} {'B':>6s}")
print(f"{0:8d} {1.0:14.2f} {coseno(X0[3], X0[0]):6.2f}")
for n in (1, 2, 4, 8, 16, 32):
    con, senza = pila(n, True), pila(n, False)
    print(f"{n:8d} {coseno(con[3], X0[3]):14.2f} {coseno(con[3], con[0]):6.2f}"
          f" {coseno(senza[3], X0[3]):16.2f} {coseno(senza[3], senza[0]):6.2f}")

def parametri(d, strati, vocab, contesto):
    per_strato = (4 * d * d + 4 * d          # attenzione: W_Q, W_K, W_V, W_O e bias
                  + 8 * d * d + 5 * d        # MLP d -> 4d -> d e bias
                  + 4 * d)                   # due normalizzazioni (peso e bias)
    return vocab * d + contesto * d + strati * per_strato + 2 * d

print("\nparametri, contati dalla configurazione pubblicata")
for nome, d, L, V, n in (("GPT-2 piccolo", 768, 12, 50257, 1024),
                         ("GPT-3", 12288, 96, 50257, 2048)):
    tot = parametri(d, L, V, n)
    blocchi_soli = L * 12 * d * d
    print(f"  {nome:14s} d={d:5d} strati={L:3d}  totale {tot:>15,d}"
          f"  di cui nei blocchi (12·d²·strati) {blocchi_soli / tot:.1%}")
```

Dovete ottenere esattamente questo:

```
A: coseno fra 'cenzo' dopo n blocchi e 'cenzo' all'ingresso
B: coseno fra 'cenzo' e 'il' dopo n blocchi (1 = indistinguibili)
 blocchi  con residui A      B  senza residui A      B
       0           1.00  -0.32
       1           0.92  -0.06            -0.21  -0.43
       2           0.92   0.02             0.56   0.92
       4           0.86  -0.09             0.22   0.91
       8           0.55  -0.15             0.37   1.00
      16           0.35   0.00             0.77   1.00
      32           0.47   0.45            -0.79   1.00

parametri, contati dalla configurazione pubblicata
  GPT-2 piccolo  d=  768 strati= 12  totale     124,439,808  di cui nei blocchi (12·d²·strati) 68.3%
  GPT-3          d=12288 strati= 96  totale 174,604,259,328  di cui nei blocchi (12·d²·strati) 99.6%
```

I numeri sono identici a ogni esecuzione perché il seme casuale è fisso (`random.seed(4)`). Domanda: nella funzione `pila`, quale espressione realizza la connessione residua?

<details><summary>Risposta</summary>

`[[x + d for x, d in zip(xr, ar)] ...]`: il contributo dell'attenzione `a` viene sommato al vettore `X`, componente per componente. La riga analoga fa lo stesso con la MLP. Senza residui, invece, `X` viene sostituito da `a` e poi da `m`.
</details>

### Passo 2. Postille troppo grandi

Cambiate `CONTRIBUTO = 0.2` in `CONTRIBUTO = 1.0`. Le colonne «con residui» devono diventare: A `0.33`, `0.28`, `0.13`, `-0.49`, `-0.02`, `0.31`; B `0.20`, `-0.07`, `0.45`, `0.84`, `0.65`, `0.73`. Le colonne «senza residui» non cambiano. Domanda: perché le colonne senza residui restano uguali?

<details><summary>Risposta</summary>

Senza residui ogni parte sostituisce il vettore con la propria uscita, e la parte successiva ne legge una copia normalizzata: moltiplicare quell'uscita per una costante cambia la sua grandezza ma non la sua direzione, e la normalizzazione cancella la differenza. Con i residui, invece, la grandezza del contributo decide quanto pesa rispetto a ciò che c'era già.
</details>

### Passo 3. Un terzo modello

Rimettete `CONTRIBUTO = 0.2`. Nell'elenco dei modelli, prima della riga di GPT-3, aggiungete:

```python
                         ("GPT-2 grande", 1280, 36, 50257, 1024),
```

Dovete ottenere una riga nuova: `GPT-2 grande   d= 1280 strati= 36  totale     774,030,080  di cui nei blocchi (12·d²·strati) 91.4%`. Domanda: l'articolo di GPT-2 (Radford e altri, 2019) indicava per questo modello 762 milioni di parametri, e 117 milioni per il piccolo. Il conteggio sui pesi pubblicati dà invece circa 774 e 124 milioni. Che cosa vi insegna questa discrepanza?

<details><summary>Risposta</summary>

Che anche i numeri «ufficiali» vanno controllati contro la cosa stessa, quando è disponibile. Il programma conta i pesi così come sono descritti dalla configurazione, e coincide con il conteggio sui pesi pubblicati; la cifra nell'articolo era stata calcolata in altro modo. È una buona abitudine filologica applicata ai modelli: si cita il testimone, non la sua descrizione.
</details>

### Passo 4. Un conto a mente, poi a macchina

Supponete un modello ipotetico con d = 4096 e 32 blocchi. Stimate a mente l'ordine di grandezza dei parametri dei blocchi con 12 × d × d × blocchi. Poi verificate:

```
python3 -c "print(f'{12*4096**2*32:,}')"
```

Dovete ottenere `6,442,450,944`, circa 6,4 miliardi. Domanda: se a questo modello aggiungete un vocabolario di 100.000 token, quanto pesa la tabella degli embedding rispetto ai blocchi?

<details><summary>Risposta</summary>

100.000 × 4096 = 409,6 milioni, circa il 6% dei parametri dei blocchi. Se la matrice d'uscita non è condivisa con quella d'ingresso, come accade in molti modelli recenti, il peso del vocabolario raddoppia.
</details>

### Passo 5. Leggere la scheda di un modello vero

Aprite nel browser il file di configurazione di GPT-2 sul sito Hugging Face: [huggingface.co/openai-community/gpt2/blob/main/config.json](https://huggingface.co/openai-community/gpt2/blob/main/config.json). Cercate i campi `n_embd`, `n_layer`, `n_head`, `n_ctx`, `vocab_size` e confrontateli con i numeri del programma. Poi aprite il `config.json` di un modello a pesi aperti più recente, di vostra scelta fra quelli pubblicati senza restrizioni di accesso, e cercate campi come `hidden_size`, `num_hidden_layers`, `num_attention_heads`, `num_key_value_heads`, `intermediate_size`, `vocab_size`.

<details><summary>Che cosa osservare</summary>

Per GPT-2 i numeri devono coincidere con quelli del programma: 768, 12, 12, 1024, 50257. Nel modello recente guardate tre cose: se `intermediate_size` è quattro volte `hidden_size` o no (le MLP di tipo SwiGLU usano spesso un altro rapporto); se `num_key_value_heads` è minore di `num_attention_heads` (è la condivisione di chiavi e valori fra teste, che vedremo nella lezione 4.6); e se c'è un parametro legato a RoPE, come `rope_theta`, che è la «velocità» delle lancette della lezione 4.4. Con questi campi potete rifare il conto dei parametri con il metodo del programma, adattandolo.
</details>
