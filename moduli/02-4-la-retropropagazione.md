# Lezione 2.4 · La retropropagazione: risalire la catena dell'errore

**Parte**: Modulo 2 · Reti neurali e retropropagazione · lezione 4 di 6
**Durata**: livello 1, 35 minuti · livello 2, 40 minuti · livello 3, 45 minuti · laboratorio, 45 minuti
**Percorsi**: P5, P1

## Dove eravamo rimasti

Nella lezione precedente avete visto una rete partire da pesi a caso e arrivare, dopo diecimila giri, a risolvere lo XOR, inventandosi nello strato nascosto un NOR e un NAND che nessuno le aveva chiesto. Ma vi ho chiesto di trattare come una scatola chiusa due righe del programma, quelle che si chiamavano `dy` e `dh`. Erano le righe che calcolavano, a ogni giro, di quanto e in che direzione spostare ciascun peso.

Oggi apriamo quella scatola. Dentro c'è l'algoritmo che ha reso possibile tutto il resto: la **retropropagazione** (*backpropagation*). Senza di essa le reti neurali sarebbero rimaste quello che erano nel 1969: macchine interessanti che nessuno sapeva addestrare.

## Livello 1 · Essenziale

### Chi ha sbagliato?

Partiamo dal vostro lavoro. All'unità cc. 4v-5r di A 31, il testo validato del livello B non coincide con nessuna delle quattro passate. Tre passate su quattro hanno scritto *perfezione* dove il testimone ha `perficione`. Di chi è la colpa?

Le [note editoriali](REPO:data/trascrizioni/A31_note-editoriali.md) fanno un lavoro di attribuzione molto preciso. Non si fermano a «il modello ha sbagliato». Risalgono la catena: le passate hanno seguito la tabella della classe N4, che dava proprio `perficione` > *perfezione* come esempio; quella tabella contraddiceva il § 1 del Prompt B, che vieta di cambiare la qualità di una vocale. Il difetto non era nella lettura e nemmeno, a rigore, nelle passate: era in una riga del prompt. E la riparazione è andata lì: l'esempio della tabella è stato sostituito con `devocione` > *devozione*.

Tenete a mente questo gesto: **dall'errore che si vede alla fine, risalire all'anello della catena che lo ha prodotto, e correggere quello**. In una rete neurale il problema è identico, solo moltiplicato per milioni. Si chiama **problema dell'attribuzione del merito** (*credit assignment problem*), e la retropropagazione è la sua soluzione.

### Perché è difficile

Nella rete XOR, un peso del primo strato non tocca mai l'uscita direttamente. Modifica un neurone nascosto, che a sua volta entra nel neurone di uscita, che produce la risposta, che viene confrontata con quella attesa. Se la risposta è sbagliata, quanto di quell'errore è colpa di quel peso? E in che direzione bisogna spostarlo?

Ricordate il modulo 1: per scendere serve il **gradiente**, cioè, per ogni parametro, di quanto cambierebbe la perdita muovendo un pochino quel parametro. Per la retta erano due numeri, facili da calcolare. Per una rete sono tanti numeri quanti sono i pesi, e ciascun peso influisce sulla perdita attraverso una catena di passaggi.

### Il metodo ingenuo

C'è un modo ovvio di calcolare il gradiente, e conviene vederlo per capire perché non si usa. Prendete un peso, spostatelo di pochissimo in su, ricalcolate tutta la rete e guardate la perdita. Poi spostatelo di pochissimo in giù, ricalcolate di nuovo. La differenza fra le due perdite, divisa per lo spostamento, è la pendenza per quel peso. Si chiama metodo delle **differenze finite**.

Funziona: nel laboratorio lo useremo come controllo. Ma costa due calcoli completi della rete **per ogni peso**. La rete XOR ha 13 parametri: 26 calcoli per un solo passo di discesa. Un modello linguistico con qualche miliardo di parametri ne richiederebbe miliardi, per un solo passo, e l'addestramento ne fa centinaia di migliaia. Impossibile.

### La regola della catena

La soluzione viene da una regola che forse ricordate dal liceo, la **regola della catena** (*chain rule*). La spiego con un'immagine meccanica.

Tre ruote dentate in fila. La ruota A fa girare la B: per ogni giro di A, B fa 3 giri. La B fa girare la C: per ogni giro di B, C ne fa 2. Quanti giri fa C per ogni giro di A? Sei, cioè 3 per 2. **Gli effetti lungo una catena si moltiplicano.**

Ora sostituite le ruote con i passaggi di una rete: un peso influisce su un neurone nascosto, il neurone nascosto sull'uscita, l'uscita sulla perdita. Se sapete quanto ciascun anello reagisce al precedente, la sensibilità della perdita al peso è il prodotto di quelle reazioni. Ogni reazione, presa da sola, è facile da calcolare: è la pendenza di una somma pesata o di una sigmoide.

### Andare all'indietro

E qui sta l'idea che dà il nome all'algoritmo. Le catene di una rete non sono separate: si intrecciano. Tutti i pesi del primo strato passano per lo stesso neurone di uscita, per la stessa perdita. Se calcolaste ogni catena da capo, rifareste mille volte gli stessi conti.

La retropropagazione li fa una volta sola, partendo dalla fine.

1. **Passaggio in avanti** (*forward pass*). Si calcola la rete normalmente, dall'ingresso all'uscita, e ci si annota tutti i valori intermedi: le uscite di ogni neurone.
2. Si calcola la perdita e **quanto la perdita è sensibile all'uscita**: se l'uscita crescesse un pochino, la perdita salirebbe o scenderebbe, e di quanto?
3. **Passaggio all'indietro** (*backward pass*). Si risale strato per strato. Ogni strato riceve da quello sopra un numero che dice «quanto la perdita è sensibile alla tua uscita». Con quel numero fa due cose: calcola il gradiente dei propri pesi, e calcola il numero da passare allo strato sotto.
4. Alla fine si hanno i gradienti di tutti i pesi, e si fa un passo di discesa, come nel modulo 1.

Quel numero che viaggia all'indietro, strato per strato, si chiama spesso **delta** (δ), ed è il cuore dell'algoritmo. Ogni strato lo riceve, lo moltiplica per i propri fattori e lo passa sotto. Proprio come le ruote dentate, ma percorse dalla fine all'inizio.

### Perché è una rivoluzione

Il punto decisivo è il **riuso**. Il delta di uno strato si calcola una volta sola, e serve per tutti i pesi di quello strato e per tutto ciò che sta sotto. Il risultato è che il passaggio all'indietro costa più o meno quanto quello in avanti, un piccolo multiplo, **qualunque sia il numero dei parametri**. Due calcoli invece di miliardi.

L'idea matematica circolava in forme diverse dagli anni Sessanta e Settanta; fu un articolo di Rumelhart, Hinton e Williams su «Nature», nel 1986, a mostrare che con essa le reti a più strati imparano rappresentazioni interne utili, e a renderla celebre. Oggi nessuno la scrive a mano: le librerie come PyTorch e JAX la fanno in automatico, con la **differenziazione automatica**. Chi costruisce un modello scrive solo il passaggio in avanti; il passaggio all'indietro la libreria lo ricava da sola.

### Verifica

<details><summary>Che cos'è il problema dell'attribuzione del merito?</summary>

Capire quanta parte dell'errore finale è dovuta a ciascun parametro, anche a quelli che influiscono sull'uscita solo attraverso molti passaggi intermedi, e in che direzione spostarli.
</details>

<details><summary>Perché le differenze finite non si usano per addestrare le reti?</summary>

Perché richiedono due calcoli completi della rete per ogni parametro. Con miliardi di parametri, un solo passo di discesa costerebbe miliardi di calcoli.
</details>

<details><summary>Che cosa viaggia all'indietro nella retropropagazione?</summary>

Per ogni strato, un numero (il delta) che dice quanto la perdita è sensibile all'uscita di quello strato. Ogni strato lo usa per calcolare il gradiente dei propri pesi e il delta da passare allo strato sotto.
</details>

### Riepilogo in cinque righe

1. Per addestrare una rete serve il gradiente della perdita rispetto a ogni peso, anche a quelli lontani dall'uscita.
2. La regola della catena dice che gli effetti lungo una catena si moltiplicano.
3. La retropropagazione calcola la rete in avanti, poi risale strato per strato passando all'indietro un delta.
4. Il delta di ogni strato si calcola una volta e si riusa: il passaggio all'indietro costa quanto un piccolo multiplo di quello in avanti.
5. Oggi la retropropagazione è automatica: chi scrive un modello descrive solo il calcolo in avanti.

## Livello 2 · Approfondito

### L'esempio fatto a mano

Prendiamo la rete più piccola che abbia due strati: un ingresso x, un neurone nascosto h, un neurone di uscita y, entrambi con la sigmoide, e la perdita L = (y − t)², dove t è il valore atteso. Tutti i pesi valgono 0,5, le distorsioni 0, l'ingresso è x = 1 e l'atteso t = 1.

**In avanti.** Il neurone nascosto calcola 0,5 × 1 = 0,5 e la sigmoide dà h = 0,6225. L'uscita calcola 0,5 × 0,6225 = 0,311 e la sigmoide dà y = 0,5772. La perdita è (0,5772 − 1)² = 0,1788.

**Il delta dell'uscita.** Quanto è sensibile la perdita alla somma pesata del neurone di uscita? Due fattori in catena: la pendenza della perdita rispetto a y, che è 2 × (y − t) = −0,846, e la pendenza della sigmoide, che è y × (1 − y) = 0,244. Il prodotto è δ₂ = −0,2064. Il segno negativo dice che aumentando quella somma la perdita scenderebbe: giusto, perché y è troppo basso.

**I gradienti dell'ultimo strato.** Il peso w₂ moltiplica h, quindi il suo gradiente è δ₂ × h = −0,1285. La distorsione b₂ si somma e basta, quindi il suo gradiente è δ₂ stesso.

**Il delta che scende.** Ora il neurone nascosto. La sua uscita entra nell'uscita attraverso il peso w₂, e la sua somma passa per una sigmoide con pendenza h × (1 − h) = 0,235. Quindi δ₁ = δ₂ × w₂ × 0,235 = −0,0242. Notate: δ₂ non si ricalcola, si **riusa**.

**I gradienti del primo strato.** w₁ moltiplica x = 1, quindi il suo gradiente è δ₁ × 1 = −0,0242; lo stesso per b₁.

Il programma del laboratorio fa questi conti e poi li controlla con il metodo ingenuo, spostando ogni peso di un milionesimo. I due metodi coincidono fino alla sesta cifra decimale. Poi fa un passo di discesa con passo 1: la perdita scende da 0,1788 a 0,1248.

### Leggere i gradienti

Tre osservazioni che valgono per qualunque rete.

**Il segno dice la direzione.** Tutti i gradienti sono negativi, quindi la discesa aumenterà tutti i pesi. Se l'atteso fosse t = 0, l'uscita sarebbe troppo alta e tutti i gradienti diventerebbero positivi: nel laboratorio, il gradiente di w₂ passa da −0,128 a +0,175.

**Chi non ha partecipato non ha colpa.** Se l'ingresso è x = 0, il gradiente di w₁ è esattamente zero: quel peso moltiplicava zero, non ha contribuito all'uscita, e nessuna parte dell'errore gli viene attribuita. La distorsione b₁, che c'è sempre, riceve invece il suo gradiente. È l'attribuzione del merito nella forma più pura.

**Più si scende, più il gradiente si rimpicciolisce.** Il gradiente di w₁ è circa cinque volte più piccolo di quello di w₂. A ogni strato il delta viene moltiplicato per la pendenza della sigmoide, che non supera mai 0,25. Con due strati è un fastidio; con venti è un disastro. È l'argomento della prossima lezione.

### Il controllo del gradiente

Il metodo ingenuo, inutilizzabile per addestrare, ha un'altra vita: serve a **controllare** la retropropagazione scritta a mano. Nel laboratorio introdurrete di proposito un errore, dimenticando la pendenza della sigmoide nel delta che scende. La retropropagazione dà allora −0,103 per w₁, le differenze finite danno −0,024: il disaccordo denuncia subito il difetto. E notate un dettaglio inquietante: anche con l'errore, il passo di discesa abbassa la perdita, da 0,1788 a 0,1212. Una retropropagazione sbagliata può sembrare funzionare. Solo il controllo lo rivela.

### Nel vostro lavoro: l'editore come retropropagazione

Rileggete le note dell'unità cc. 4v-5r con questi occhi. Il testo validato del livello B nasce da «sei punti contesi e sei soluzioni prese da passate diverse», e le note risalgono da ciascun errore al componente che lo ha prodotto. Distinguono tre difetti del prompt di natura diversa: una **contraddizione interna** (§ 1 contro la tabella N4), una **sotto-specificazione** (`Padri Predicatori` in due elenchi), una **lacuna** (quale delle due occorrenze del richiamo è testo). E per ciascuno indicano dove intervenire: togliere un esempio, rendere visibile un criterio, aggiungere una regola.

È, alla lettera, attribuzione del merito: dall'errore osservato in uscita all'anello della catena che lo ha causato, con la direzione della correzione. Due differenze, però, contano. La prima: la retropropagazione distribuisce la responsabilità su tutti i pesi in proporzione al loro contributo, mentre voi cercate *la* causa. La seconda, più importante: voi non potete retropropagare fino ai pesi del modello. La catena che controllate si ferma al prompt e alla norma. Per questo, come vedremo nella lezione 2.6, l'unico modo che avete di correggere un modello è cambiare il suo ingresso.

### Verifica

<details><summary>Nell'esempio numerico, perché δ₁ è molto più piccolo di δ₂?</summary>

Perché δ₁ = δ₂ × w₂ × h(1 − h): il delta viene moltiplicato per il peso (0,5) e per la pendenza della sigmoide (0,235). Due fattori minori di uno lo rimpiccioliscono di circa otto volte.
</details>

<details><summary>Se l'ingresso x vale zero, quale gradiente si annulla e perché?</summary>

Quello di w₁, perché il gradiente di un peso è il delta del suo neurone moltiplicato per il suo ingresso. Se l'ingresso è zero, il peso non ha contribuito all'uscita e non riceve responsabilità.
</details>

<details><summary>Perché un errore nella retropropagazione può passare inosservato?</summary>

Perché un gradiente sbagliato ma con il segno giusto fa comunque scendere la perdita, e l'addestramento sembra funzionare. Solo il confronto con le differenze finite rivela il difetto.
</details>

## Livello 3 · Esperto

### Le formule

Per la rete minima h = σ(w₁·x + b₁), y = σ(w₂·h + b₂), L = (y − t)², la regola della catena dà:

∂L/∂w₁ = ∂L/∂y · ∂y/∂h · ∂h/∂w₁ = 2(y − t) · y(1 − y)·w₂ · h(1 − h)·x

Definendo δ₂ = 2(y − t)·y(1 − y) e δ₁ = δ₂·w₂·h(1 − h), si ha ∂L/∂w₂ = δ₂·h, ∂L/∂b₂ = δ₂, ∂L/∂w₁ = δ₁·x, ∂L/∂b₁ = δ₁.

Per una rete con molti neuroni per strato, con a⁽ˡ⁾ = φ(z⁽ˡ⁾) e z⁽ˡ⁾ = W⁽ˡ⁾·a⁽ˡ⁻¹⁾ + b⁽ˡ⁾, le stesse equazioni diventano matriciali:

δ⁽ˡ⁾ = (W⁽ˡ⁺¹⁾ᵀ · δ⁽ˡ⁺¹⁾) ⊙ φ′(z⁽ˡ⁾)   ∂L/∂W⁽ˡ⁾ = δ⁽ˡ⁾ · a⁽ˡ⁻¹⁾ᵀ   ∂L/∂b⁽ˡ⁾ = δ⁽ˡ⁾

dove ⊙ è il prodotto elemento per elemento. La prima equazione è il delta che scende: si moltiplica per la trasposta della matrice dei pesi, che «distribuisce» la responsabilità di ciascun neurone superiore sui neuroni inferiori in proporzione ai pesi che li collegano. Le righe `dy` e `dh` del programma della lezione 2.3 sono esattamente queste equazioni, scritte per un singolo esempio.

### Differenziazione automatica in modo inverso

La retropropagazione è un caso particolare di una tecnica generale, la **differenziazione automatica in modo inverso** (*reverse-mode automatic differentiation*). Qualunque calcolo composto di operazioni elementari si può rappresentare come un **grafo computazionale**: nodi per le operazioni, archi per i valori. Le derivate si possono propagare lungo il grafo in due direzioni. In **modo diretto**, dall'ingresso all'uscita, si ottiene in un passaggio la derivata di tutte le uscite rispetto a *un* ingresso. In **modo inverso**, dall'uscita all'ingresso, si ottiene in un passaggio la derivata di *una* uscita rispetto a tutti gli ingressi. Una rete ha miliardi di ingressi (i parametri) e una sola uscita (la perdita): il modo inverso è quello giusto, e il suo costo è un piccolo multiplo costante di quello del calcolo in avanti.

Il modo inverso fu descritto da Seppo Linnainmaa nel 1970, e Paul Werbos ne propose l'uso per le reti neurali nella sua tesi del 1974; la storia delle attribuzioni è discussa, e chi la ricostruisce da posizioni diverse arriva a conclusioni diverse.

### Il prezzo: la memoria

Il riuso ha un costo. Per risalire bisogna conoscere i valori intermedi del passaggio in avanti: h serviva per il gradiente di w₂, h(1 − h) per il delta che scende. Tutti questi valori vanno **conservati in memoria** fino al passaggio all'indietro. Per un modello grande, la memoria delle attivazioni può superare quella dei parametri stessi. Esistono compromessi, come il *gradient checkpointing* (Chen e altri, 2016): si conservano solo alcune attivazioni e si ricalcolano le altre quando servono, scambiando memoria con calcolo. È uno dei motivi per cui addestrare un modello richiede molta più memoria che usarlo: nell'inferenza non c'è passaggio all'indietro, e le attivazioni si possono buttare appena usate.

### Letture del livello 3

- Rumelhart, Hinton e Williams, *Learning Representations by Back-propagating Errors*, «Nature», 1986. Quattro pagine.
- Baydin, Pearlmutter, Radul e Siskind, *Automatic Differentiation in Machine Learning: a Survey*, «Journal of Machine Learning Research», 2018.
- Christopher Olah, *Calculus on Computational Graphs: Backpropagation*, 2015 ([colah.github.io](https://colah.github.io/posts/2015-08-Backprop/)): modo diretto e modo inverso spiegati con i grafi.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | 3Blue1Brown, *What is backpropagation really doing?* (YouTube, serie *Neural networks*, capitolo 3) | 15 min | l'idea dei «suggerimenti» che ogni esempio dà a ogni peso | come si collega l'immagine del video al delta di questa lezione? |
| 2 | 3Blue1Brown, *Backpropagation calculus* (capitolo 4) | 15 min | la catena di derivate scritta per un neurone per strato | ritrovate nel video le tre derivate dell'esempio fatto a mano? |
| 3 | Andrej Karpathy, *The spelled-out intro to neural networks and backpropagation: building micrograd* (YouTube, 2022) | 2 ore e mezza | la funzione `_backward` di ogni operazione e l'ordinamento topologico | perché Karpathy deve visitare i nodi in un ordine preciso prima di risalire? |
| 4 | Michael Nielsen, *Neural Networks and Deep Learning*, capitolo 2, «How the backpropagation algorithm works» | 60 min | le quattro equazioni fondamentali | quale delle quattro corrisponde al «delta che scende»? |
| 5 | Olah 2015 | 30 min | l'esempio in cui il modo diretto e quello inverso hanno costi molto diversi | perché per una rete neurale conviene il modo inverso? |

## Percorsi trasversali che passano da qui

- **La matematica minima** (moduli 1 → 2 → 3 → 4 → 5 → 6): il gradiente del modulo 1 diventa calcolabile per miliardi di parametri. È l'unico passo di analisi che serve per capire come impara un LLM.
- **Capire perché il modello regolarizza e allucina** (moduli 1 → 2 → 3 → 5 → 6): ogni passo di retropropagazione sposta i pesi per ridurre l'errore sugli esempi visti. Su testi in cui `perfezione` compare infinitamente più spesso di `perficione`, ogni spinta va nella stessa direzione: verso la forma frequente.

## Laboratorio 2.4 · La retropropagazione a mano, e il suo controllo

**Che cosa vi serve**: Python 3, nient'altro. **Tempo**: 45 minuti.

### Passo 1. Eseguite il programma

Copiate il programma in `retro.py` ed eseguitelo.

```python
# Retropropagazione a mano su una rete minima, e verifica con le differenze finite.
# Rete: x -> h = sig(w1*x + b1) -> y = sig(w2*h + b2) -> perdita L = (y - t)^2
import math
sig = lambda z: 1 / (1 + math.exp(-z))
x, t = 1.0, 1.0
p = {"w1": 0.5, "b1": 0.0, "w2": 0.5, "b2": 0.0}

def avanti(p):
    h = sig(p["w1"] * x + p["b1"])
    y = sig(p["w2"] * h + p["b2"])
    return h, y, (y - t) ** 2

# 1. Passaggio in avanti: si conservano i valori intermedi
h, y, L = avanti(p)
print(f"avanti:    h = {h:.4f}   y = {y:.4f}   perdita = {L:.4f}")

# 2. Passaggio all'indietro: ogni strato riceve il suo "delta" da quello sopra
d2 = 2 * (y - t) * y * (1 - y)          # dL/dz2
d1 = d2 * p["w2"] * h * (1 - h)          # dL/dz1, riusa d2
grad = {"w2": d2 * h, "b2": d2, "w1": d1 * x, "b1": d1}
print(f"indietro:  delta2 = {d2:.4f}   delta1 = {d1:.4f}")

# 3. Controllo: muovo di pochissimo ogni parametro e guardo la perdita
eps = 1e-6
print("\nparametro  retropropagazione  differenze finite")
for nome in ("w2", "b2", "w1", "b1"):
    piu = dict(p); piu[nome] += eps
    meno = dict(p); meno[nome] -= eps
    stima = (avanti(piu)[2] - avanti(meno)[2]) / (2 * eps)
    print(f"{nome:9s}  {grad[nome]:17.6f}  {stima:17.6f}")

# 4. Un passo di discesa del gradiente
passo = 1.0
nuovi = {k: v - passo * grad[k] for k, v in p.items()}
print(f"\ndopo un passo: perdita {avanti(nuovi)[2]:.4f} (prima {L:.4f})")
```

Dovete ottenere:

```
avanti:    h = 0.6225   y = 0.5772   perdita = 0.1788
indietro:  delta2 = -0.2064   delta1 = -0.0242

parametro  retropropagazione  differenze finite
w2                 -0.128457          -0.128457
b2                 -0.206369          -0.206369
w1                 -0.024249          -0.024249
b1                 -0.024249          -0.024249

dopo un passo: perdita 0.1248 (prima 0.1788)
```

Domanda: quante volte il programma calcola la rete in avanti per le differenze finite, e quante per la retropropagazione?

<details><summary>Risposta</summary>

Per le differenze finite, due volte per ciascuno dei quattro parametri: otto calcoli. Per la retropropagazione, una sola volta in avanti, più un passaggio all'indietro che costa più o meno lo stesso. Con quattro parametri la differenza è piccola; con miliardi è la differenza fra possibile e impossibile.
</details>

### Passo 2. Cambiate l'atteso

Mettete `x, t = 1.0, 0.0`. Dovete ottenere perdita 0,3331, delta2 = 0,2817, delta1 = 0,0331, gradienti 0,175356 per w2, 0,281715 per b2, 0,033102 per w1 e per b1, con le differenze finite d'accordo; dopo un passo, perdita 0,2293. Domanda: perché tutti i segni si sono rovesciati?

<details><summary>Risposta</summary>

Perché ora l'uscita, 0,5772, è troppo alta rispetto all'atteso 0: aumentare i pesi peggiorerebbe le cose, e i gradienti positivi dicono alla discesa di diminuirli. Il passaggio in avanti è identico (stessi h e y); cambia solo il primo anello della catena, 2(y − t), e il cambiamento di segno si propaga a tutti i delta.
</details>

### Passo 3. Un ingresso spento

Mettete `x, t = 0.0, 1.0`. Dovete ottenere h = 0,5000, y = 0,5622, perdita 0,1917, e nella tabella dei gradienti, per w1, `-0.000000` nella retropropagazione e `0.000000` nelle differenze finite (sono due zeri, con un segno diverso dovuto all'arrotondamento). Gli altri tre gradienti restano diversi da zero: −0,107763 per w2, −0,215527 per b2, −0,026941 per b1. Domanda: perché b1 riceve un gradiente e w1 no?

<details><summary>Risposta</summary>

Il gradiente di un peso è il delta del suo neurone moltiplicato per il suo ingresso. w1 moltiplica x = 0, quindi non ha contribuito all'uscita e non ha responsabilità. b1 si somma sempre, qualunque sia l'ingresso, e quindi partecipa sempre all'errore. Per questo ogni neurone ha la sua distorsione: è il parametro che può imparare anche quando gli ingressi tacciono.
</details>

### Passo 4. Rompete la retropropagazione

Rimettete `x, t = 1.0, 1.0`. Nella riga di `d1` cancellate il fattore della sigmoide, così:

```python
d1 = d2 * p["w2"]                          # dL/dz1, riusa d2
```

Dovete ottenere:

```
avanti:    h = 0.6225   y = 0.5772   perdita = 0.1788
indietro:  delta2 = -0.2064   delta1 = -0.1032

parametro  retropropagazione  differenze finite
w2                 -0.128457          -0.128457
b2                 -0.206369          -0.206369
w1                 -0.103185          -0.024249
b1                 -0.103185          -0.024249

dopo un passo: perdita 0.1212 (prima 0.1788)
```

Domanda: la perdita è scesa anche con l'errore. Allora che male c'è?

<details><summary>Risposta</summary>

Il gradiente sbagliato ha il segno giusto ma una grandezza quattro volte maggiore del vero: qui il passo funziona per fortuna. In una rete vera, gradienti sbagliati in grandezza distorcono il peso relativo degli strati, e possono far divergere l'addestramento o portarlo in una soluzione peggiore senza che nessuno se ne accorga. È il motivo per cui chi scrive a mano una retropropagazione la controlla sempre con le differenze finite: la discesa della perdita non è una prova di correttezza.
</details>

### Passo 5. Fate i conti del costo

Senza codice. Rimettete a posto la riga di `d1`. La rete XOR della lezione 2.3, con tre neuroni nascosti, ha 13 parametri. Quanti calcoli in avanti servirebbero, con le differenze finite, per un solo passo di discesa? E per un modello con sette miliardi di parametri? Confrontate con la retropropagazione.

<details><summary>Risposta</summary>

Con le differenze finite, due calcoli per parametro: 26 per la rete XOR, quattordici miliardi per il modello da sette miliardi, a ogni passo. Con la retropropagazione, in entrambi i casi un calcolo in avanti e uno all'indietro di costo simile. Il rapporto fra i due metodi cresce con il numero dei parametri: è per questo che la retropropagazione non è un'ottimizzazione fra le tante, ma la condizione di esistenza dei modelli grandi.
</details>
