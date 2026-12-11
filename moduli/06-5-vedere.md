# Lezione 6.5 · Vedere: come un'immagine diventa token

**Parte**: Modulo 6 · Generare e vedere · lezione 5 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, 45 minuti · laboratorio, un'ora
**Percorsi**: P2, P6

## Dove eravamo rimasti

Le prime quattro lezioni del modulo hanno seguito il testo in uscita: dal vettore finale ai logit, dai logit alla scelta di un token, e poi le manopole della scelta e le ragioni per cui due passate divergono. Abbiamo sempre parlato di un modello che riceve testo e produce testo.

Ma il lavoro che vi interessa comincia da un'immagine. Date al modello la fotografia di una carta, e il modello vi restituisce una trascrizione. In mezzo deve succedere qualcosa che finora non abbiamo descritto: la fotografia deve diventare qualcosa che il transformer possa elaborare, cioè una sequenza di vettori. Questa lezione racconta come. La prossima, l'ultima del modulo, metterà insieme le due metà: che cosa succede quando lo stesso modello deve guardare un'immagine e scrivere un testo.

## Livello 1 · Essenziale

### Il problema

Un transformer, l'abbiamo visto nel modulo 4, lavora su una sequenza di vettori. Per il testo la strada è chiara: il testo si taglia in token, ogni token ha il suo vettore nella tabella degli embedding. Ma un'immagine non ha parole. Ha pixel: una fotografia di una carta, scattata con un buon apparecchio, ne ha milioni, ognuno con tre numeri per il rosso, il verde e il blu.

Si potrebbe pensare di trattare ogni pixel come un token. Ma ricordate il costo dell'attenzione: tutti guardano tutti, e il lavoro cresce con il quadrato della lunghezza della sequenza. Con milioni di pixel, milioni per milioni di confronti: impossibile. Serve un modo di raggruppare.

### Il mosaico

L'idea che si è imposta è semplice. Pensate a un mosaico visto al contrario: invece di comporre un'immagine con tante tessere, si *taglia* un'immagine in tante tessere quadrate tutte uguali. Ogni tessera, che in inglese si chiama **patch**, è un quadratino di qualche decina di pixel di lato. Ogni patch diventa un vettore, e i vettori delle patch, messi in fila, formano la sequenza che il transformer elabora.

Una patch, insomma, è per l'immagine quello che un token è per il testo. Per questo si parla di **token visivi**.

### I quattro passaggi

Nei modelli multimodali descritti pubblicamente il percorso, in genere, è questo.

1. **Ridimensionamento.** L'immagine viene prima ridotta a una dimensione che il modello accetta. Se la vostra fotografia è più grande del limite, viene rimpicciolita, senza chiedervi niente.
2. **Taglio in patch e codifica.** L'immagine ridotta viene tagliata in patch, e un transformer specializzato per le immagini, l'**encoder visivo**, trasforma ogni patch in un vettore. Dentro l'encoder le patch si guardano fra loro con l'attenzione, esattamente come facevano le parole: una patch che contiene un tratto curvo può «capire» se è la pancia di una *g* o di una *q* guardando le patch vicine.
3. **Proiezione.** Uno strato di collegamento porta i vettori delle patch nello stesso spazio in cui vivono gli embedding dei token di testo. È una specie di traduzione: le patch imparano a parlare la lingua delle parole.
4. **Fusione.** I token visivi vengono messi nella sequenza, accanto ai token del vostro prompt. Da quel momento il modello linguistico li tratta come tutti gli altri token. Quando scrive la trascrizione, l'attenzione di ogni token che genera può andare a guardare le patch che corrispondono alla riga che sta leggendo.

Notate che cosa *non* c'è in questo schema: un programma di riconoscimento dei caratteri separato, che prima legge e poi passa il testo al modello. Nei modelli che usate, in genere, non esiste un «modulo OCR». La lettura e la scrittura avvengono nello stesso modello, nella stessa sequenza. Questo, lo vedremo nella prossima lezione, è la radice sia della loro forza sia dei loro errori tipici.

### Il primo passaggio è quello che conta di più per voi

Dei quattro passaggi, il più importante per chi trascrive è il primo, quello a cui nessuno pensa: il ridimensionamento.

Anthropic, per esempio, documenta pubblicamente le regole con cui Claude riduce le immagini. Nella documentazione consultata a dicembre 2026 ci sono due fasce: per i modelli dalla versione 4.7 in poi, il lato lungo può arrivare a 2576 pixel e l'immagine può costare al massimo 4784 token visivi; per i modelli precedenti, 1568 pixel e 1568 token. Ogni token visivo corrisponde a un quadrato di 28 pixel di lato. Altri fornitori hanno regole diverse, spesso meno documentate.

Facciamo un conto, che vedremo meglio al livello 2. Una facciata fotografata a 3000 × 4000 pixel, con circa 18 righe di scrittura, nella fascia ad alta risoluzione viene ridotta a circa 1659 × 2212 pixel. Ogni riga di scrittura dispone allora di circa 123 pixel di altezza, poco più di quattro patch. Se invece fotografate due facciate affiancate, la stessa riga ne riceve circa 87, poco più di tre patch. In tre patch di altezza devono stare il corpo delle lettere, le aste, le code, e i segni abbreviativi sopra le lettere.

### Che cosa si perde

Pensate ora a un segno sottile: un titulus, il trattino sopra una vocale che abbrevia una nasale. Nella fotografia originale è alto magari due o tre pixel. Quando l'immagine si riduce, ogni nuovo pixel è una media di più pixel originali. Un tratto spesso, come il corpo di una lettera, resta scuro. Un tratto sottile viene «diluito» con la carta che gli sta intorno, e diventa grigio chiaro, o sparisce.

Il laboratorio vi fa vedere questo effetto su una piccola immagine disegnata a mano: una *o* con il titulus sopra. Riducendo l'immagine di due volte, il titulus passa da pieno a metà intensità; riducendola di quattro, a un quarto. Il corpo della lettera, intanto, resta riconoscibile.

È un fatto da tenere a mente: alcuni errori di lettura avvengono **prima** che il modello legga. Se il titulus non è più nell'immagine che il modello riceve, nessuna capacità di lettura può recuperarlo.

### Verifica

<details><summary>Che cos'è una patch, e perché non si usano direttamente i pixel come token?</summary>

È un quadratino dell'immagine, di qualche decina di pixel di lato, che diventa un singolo vettore. Non si usano i pixel perché sono milioni, e l'attenzione, che confronta tutti con tutti, diventerebbe impraticabile.
</details>

<details><summary>Nei modelli multimodali che usate c'è un modulo di riconoscimento dei caratteri separato?</summary>

In genere no: i token visivi entrano nella stessa sequenza dei token di testo, e lo stesso modello «guarda» e scrive.
</details>

<details><summary>Perché un titulus può sparire prima che il modello «legga»?</summary>

Perché l'immagine viene ridotta, e nella riduzione ogni nuovo pixel è una media di più pixel originali: un tratto sottile si mescola con la carta intorno e perde intensità fino a diventare invisibile.
</details>

### Riepilogo in cinque righe

1. L'immagine viene ridimensionata, tagliata in patch, e ogni patch diventa un vettore: un token visivo.
2. Un encoder visivo fa dialogare le patch con l'attenzione, poi uno strato le proietta nello spazio delle parole.
3. I token visivi entrano nella stessa sequenza del testo: lettura e scrittura avvengono nello stesso modello.
4. Il ridimensionamento fissa quanti pixel ha ogni riga di scrittura, e quindi quanti dettagli arrivano al modello.
5. I segni sottili possono sparire nella riduzione, prima di ogni lettura.

## Livello 2 · Approfondito

### I conti del ridimensionamento

Il programma del laboratorio applica la regola documentata da Anthropic a due immagini ipotetiche: una facciata a 3000 × 4000 pixel e due facciate affiancate a 6000 × 4000. Il numero di righe per facciata è fissato a 18, la metà delle 36 righe che le note di A 31 contano per ciascuna delle unità cc. 3v-4r e cc. 4v-5r.

| immagine | fascia | dimensione ridotta | token visivi | pixel per riga |
|---|---|---|---|---|
| una facciata | standard | 952 × 1270 | 1564 | 71 |
| una facciata | alta risoluzione | 1659 × 2212 | 4740 | 123 |
| due facciate | standard | 1344 × 896 | 1536 | 50 |
| due facciate | alta risoluzione | 2352 × 1568 | 4704 | 87 |

Tre osservazioni.

La prima: in tutti e quattro i casi il limite che decide è il numero di token, non il lato lungo. La facciata ad alta risoluzione, per esempio, si ferma a 2212 pixel di altezza, ben sotto i 2576 permessi, perché a quel punto ha già esaurito i 4784 token. È una sottigliezza che la documentazione stessa segnala: per la maggior parte delle immagini, il tetto vero sono i token.

La seconda: affiancare due facciate costa quasi lo stesso numero di token di una facciata sola, ma riduce i pixel per riga di circa un terzo, da 123 a 87. Il budget di token è fisso; se ci mettete più superficie, ogni centimetro di carta ne riceve meno.

La terza: la fascia conta moltissimo. Lo stesso scatto di due facciate dà 50 pixel per riga con un modello della fascia standard e 87 con uno della fascia alta. Cambiare modello può cambiare la qualità dell'immagine che il modello vede, prima ancora della sua capacità di lettura.

### Ritagliare

C'è una conseguenza pratica. Se la riga è l'unità che vi interessa, potete ritagliare. Nel laboratorio calcoliamo che cosa succede a una striscia di tre righe, 3000 × 700 pixel: nella fascia alta viene ridotta a 2576 × 601, e ogni riga riceve 200 pixel di altezza, contro gli 87 della doppia facciata. Il dettaglio per riga più che raddoppia.

Il prezzo è il contesto. Un modello che vede tre righe non vede il resto della pagina: non sa che la carta precedente finiva con un richiamo, non vede le altre occorrenze della stessa abbreviazione, non vede il margine. Ricordate la lezione sull'attenzione: l'attenzione lavora solo su ciò che è nella sequenza. Ritagliare guadagna pixel e perde contesto. Quale dei due conti di più dipende dal fenomeno: per un titulus, probabilmente i pixel; per un richiamo di fine carta, certamente il contesto.

### Nel vostro lavoro: il titulus di c. 3v

Il profilo del testimone di A 31 registra un dato che ora potete leggere in modo nuovo. A c. 3v, r. 4, il manoscritto ha `osserua(n)za`, con il titulus sopra la vocale. Il profilo nota che il titulus «è il segno su cui questa mano è stata fraintesa più spesso: due passate su quattro l'hanno letto come segno di fine riga» ([profili/BCP-2-Qq-A-31.md](REPO:profili/BCP-2-Qq-A-31.md)).

Questa lezione non vi dice *perché* quelle due passate hanno sbagliato: non sappiamo a quale risoluzione il modello abbia visto la riga, né quanto fosse sottile il tratto nella fotografia. Ma vi dice dove cercare. Due ipotesi sono compatibili con il dato. O il segno è arrivato al modello attenuato, e il modello lo ha interpretato come la cosa più probabile in quella posizione; o è arrivato intatto, e il modello lo ha interpretato male. La prima ipotesi si può verificare: ripetere la passata su un ritaglio della sola riga, ad alta risoluzione, e vedere se il comportamento cambia. È un esperimento che il protocollo permette di registrare come qualunque altra passata.

La regola pratica che ne segue è semplice: la risoluzione è un parametro dell'esperimento, come il modello e la versione del prompt. Merita di essere dichiarata.

### Verifica

<details><summary>Perché una facciata ad alta risoluzione si ferma a 2212 pixel di altezza, se il limite del lato lungo è 2576?</summary>

Perché prima di arrivare al limite del lato raggiunge il limite dei token: 1659 × 2212 pixel fanno 4740 token visivi, vicino al tetto di 4784. Per la maggior parte delle immagini è il numero di token a decidere.
</details>

<details><summary>Fotografare due facciate insieme invece di una costa più token?</summary>

Quasi gli stessi: in entrambi i casi l'immagine viene ridotta fino al tetto di token. Ma la superficie da coprire raddoppia, quindi ogni riga riceve meno pixel.
</details>

<details><summary>Qual è il rischio di ritagliare una sola riga?</summary>

Il modello perde il contesto: non vede le righe vicine, le altre occorrenze della stessa forma, il richiamo, i margini. Guadagna dettaglio visivo e perde informazione linguistica e codicologica.
</details>

## Livello 3 · Esperto

### Il Vision Transformer

Il modello di riferimento per l'encoder visivo è il Vision Transformer, ViT (Dosovitskiy e altri, 2020), il cui titolo riassume l'idea: *An Image is Worth 16x16 Words*. Un'immagine H × W con C canali si taglia in N = (H/P) · (W/P) patch di lato P. Ogni patch, appiattita in un vettore di P² · C numeri, viene moltiplicata per una matrice appresa E che la porta in dimensione d:

z₀ = [x_classe; x¹E; x²E; … ; xᴺE] + E_pos

dove E_pos sono gli embedding di posizione, che dicono al modello *dove* sta ogni patch (lezione 4.5: l'attenzione da sola non sa l'ordine, e per le immagini l'ordine è bidimensionale). Poi la sequenza attraversa strati transformer identici a quelli del testo, senza maschera causale: ogni patch guarda tutte le altre.

### Come l'encoder impara a vedere il testo

Un encoder visivo va addestrato. Una via molto influente è stata CLIP (Radford e altri, 2021): un encoder di immagini e uno di testo addestrati insieme, su un gran numero di coppie immagine-didascalia raccolte dal web, a produrre vettori vicini per coppie corrispondenti e lontani per coppie non corrispondenti. Molti modelli multimodali aperti partono da un encoder di questo tipo e lo collegano a un modello linguistico con un proiettore, all'inizio anche solo una matrice o una piccola rete (LLaVA, Liu e altri, 2023); un'alternativa è inserire l'informazione visiva con strati di attenzione incrociata dentro il modello linguistico (Flamingo, Alayrac e altri, 2022). Per i modelli commerciali come Claude e Gemini i fornitori non hanno descritto pubblicamente l'architettura visiva nei dettagli: lo schema dei quattro passaggi è quello della letteratura aperta, e va preso come descrizione di principio.

Per i documenti, una linea di ricerca ha mostrato che si può leggere testo senza un OCR separato, generando direttamente il testo dall'immagine (Donut, Kim e altri, 2022); TrOCR (Li e altri, 2021) ha applicato un encoder di tipo ViT e un decodificatore transformer al riconoscimento di testo a stampa e manoscritto, riga per riga.

### Risoluzione e costo

Il numero di token visivi cresce con l'area: raddoppiare il lato quadruplica i token. E il costo dell'attenzione cresce con il quadrato della lunghezza della sequenza. Di qui i tetti di risoluzione. Alcuni modelli recenti accettano immagini a risoluzione e proporzioni variabili invece di ridurle a un formato fisso (NaViT, Dehghani e altri, 2023; Qwen2-VL, 2024), ma il compromesso fra dettaglio e costo resta. Per la regola di Claude, i token di un'immagine w × h già entro i limiti sono ⌈w/28⌉ · ⌈h/28⌉: una striscia di 2576 × 601 pixel ne costa 92 · 22 = 2024, meno della metà di una facciata intera.

### Letture del livello 3

- Alexey Dosovitskiy e altri, *An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale*, 2020: sezione 3.1.
- Alec Radford e altri, *Learning Transferable Visual Models From Natural Language Supervision* (CLIP), 2021.
- Haotian Liu e altri, *Visual Instruction Tuning* (LLaVA), 2023.
- Minghao Li e altri, *TrOCR: Transformer-based Optical Character Recognition with Pre-trained Models*, 2021.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Dosovitskiy e altri, 2020, figura 1 e sezione 3.1 | 40 min | lo schema delle patch numerate | che cosa fanno gli embedding di posizione, e perché servono? |
| 2 | Documentazione di Anthropic per sviluppatori, pagina sulla visione (*Vision*) | 30 min | le regole di ridimensionamento e il calcolo dei token | quanti token costa una vostra fotografia tipica, e a che dimensione viene ridotta? |
| 3 | Liu e altri, 2023 (LLaVA), figura dell'architettura | 30 min | il proiettore fra encoder visivo e modello linguistico | in quale punto i token visivi entrano nella sequenza del testo? |
| 4 | Il programma del laboratorio | 30 min | la tabella dei pixel per riga | quale formato di immagine dà più pixel per riga con lo stesso numero di token? |
| 5 | [profili/BCP-2-Qq-A-31.md](REPO:profili/BCP-2-Qq-A-31.md), sezione «Sistema abbreviativo» | 15 min | il titulus di c. 3v | quale esperimento progettereste per capire se l'errore nasce dalla risoluzione? |

## Percorsi trasversali che passano da qui

- **Dal manoscritto al modello** (moduli 3 → 4 → 6): come il testo diventava token con il tokenizzatore, l'immagine diventa token con le patch; da qui in poi il transformer non distingue più le due provenienze.
- **L'AI in un progetto di ricerca** (moduli 6 → 11 → 12): i token visivi hanno un costo, i limiti di risoluzione cambiano da modello a modello, e la scelta di come fotografare e ritagliare è una decisione di metodo che va dichiarata.

## Laboratorio 6.5 · Quanti pixel arrivano alla riga

**Che cosa vi serve**: Python 3, nient'altro. **Tempo**: un'ora.

### Passo 1. Il ridimensionamento

Copiate il programma in un file `patch.py` ed eseguitelo.

```python
# Un'immagine diventa token visivi: ridimensionamento e patch.
# La regola di ridimensionamento è quella documentata da Anthropic per Claude
# (patch di 28 pixel; due fasce di limiti); altri fornitori hanno regole proprie.
import math

def token_visivi(w, h):
    return math.ceil(w / 28) * math.ceil(h / 28)

def ridimensiona(w, h, lato_max, token_max):
    def entra(w, h):
        return (math.ceil(w / 28) * 28 <= lato_max and math.ceil(h / 28) * 28 <= lato_max
                and token_visivi(w, h) <= token_max)
    if entra(w, h):
        return w, h
    if h > w:
        h2, w2 = ridimensiona(h, w, lato_max, token_max)
        return w2, h2
    proporzione = w / h
    lo, hi = 1, w
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if entra(mid, max(round(mid / proporzione), 1)):
            lo = mid
        else:
            hi = mid
    return lo, max(round(lo / proporzione), 1)

FASCE = {"standard": (1568, 1568), "alta risoluzione": (2576, 4784)}
IMMAGINI = {"una facciata": (3000, 4000), "due facciate affiancate": (6000, 4000)}
RIGHE_PER_FACCIATA = 18

for nome_img, (w, h) in IMMAGINI.items():
    print(f"{nome_img}, {w}x{h} px")
    for nome_fascia, (lato, tmax) in FASCE.items():
        w2, h2 = ridimensiona(w, h, lato, tmax)
        print(f"  {nome_fascia:<17} -> {w2}x{h2} px, {token_visivi(w2, h2)} token visivi, "
              f"{h2 / RIGHE_PER_FACCIATA:.0f} px di altezza per riga")
```

Dovete ottenere esattamente questo:

```
una facciata, 3000x4000 px
  standard          -> 952x1270 px, 1564 token visivi, 71 px di altezza per riga
  alta risoluzione  -> 1659x2212 px, 4740 token visivi, 123 px di altezza per riga
due facciate affiancate, 6000x4000 px
  standard          -> 1344x896 px, 1536 token visivi, 50 px di altezza per riga
  alta risoluzione  -> 2352x1568 px, 4704 token visivi, 87 px di altezza per riga
```

Domanda: la funzione `ridimensiona` cerca la larghezza giusta per tentativi, dimezzando ogni volta l'intervallo. Perché non calcola direttamente la dimensione con una formula?

<details><summary>Risposta</summary>

Perché i limiti sono tre (lato lungo, lato corto arrotondato a multipli di 28, numero di token) e il numero di token dipende dagli arrotondamenti per eccesso delle due dimensioni. Con gli arrotondamenti una formula chiusa diventa scomoda; la ricerca per dimezzamento trova la larghezza massima che rispetta tutti i limiti in una dozzina di prove.
</details>

### Passo 2. Le vostre fotografie

Sostituite `IMMAGINI` con le dimensioni reali di due vostre fotografie di manoscritti (le trovate nelle proprietà del file) e `RIGHE_PER_FACCIATA` con il numero di righe della vostra carta. Eseguite. Domanda: in quale fascia le vostre righe scendono sotto i 60 pixel di altezza?

<details><summary>Che cosa osservare</summary>

Con fotografie di qualche migliaio di pixel per lato, la riduzione è quasi sempre forte, e la fascia standard dà spesso meno di 60-70 pixel per riga su una carta di una ventina di righe. Annotate i valori: sono un dato da dichiarare insieme al modello e al prompt.
</details>

### Passo 3. Una striscia di tre righe

Sostituite `IMMAGINI` con `{"una striscia di tre righe": (3000, 700)}` e `RIGHE_PER_FACCIATA` con `3`. Dovete ottenere:

```
una striscia di tre righe, 3000x700 px
  standard          -> 1568x366 px, 784 token visivi, 122 px di altezza per riga
  alta risoluzione  -> 2576x601 px, 2024 token visivi, 200 px di altezza per riga
```

Domanda: qui il limite che decide non è più il numero di token. Qual è?

<details><summary>Risposta</summary>

Il lato lungo: la striscia è larga e bassa, e arriva a 1568 o a 2576 pixel di larghezza prima di esaurire i token (784 e 2024 sono ben sotto i tetti). Per immagini molto allungate il lato lungo torna a essere il vincolo.
</details>

### Passo 4. Il titulus che si dissolve

Copiate questo secondo programma in `tratto.py` ed eseguitelo.

```python
# Che cosa succede a un tratto sottile quando l'immagine si riduce.
# Disegniamo una «o» con un titulus sopra (lo svolazzo che abbrevia una nasale),
# su una griglia di 24x24 pixel: 1 = inchiostro, 0 = carta.
N = 24
img = [[0] * N for _ in range(N)]
for x in range(6, 18):                 # titulus: un tratto alto un solo pixel
    img[4][x] = 1
for y in range(10, 22):                # corpo della lettera: tratti spessi tre pixel
    for x in range(6, 18):
        bordo = y < 13 or y > 18 or x < 9 or x > 14
        if bordo:
            img[y][x] = 1

def riduci(img, f):                    # media su blocchi f x f (come un ridimensionamento)
    n = len(img) // f
    return [[sum(img[y * f + j][x * f + i] for j in range(f) for i in range(f)) / (f * f)
             for x in range(n)] for y in range(n)]

def mostra(img, titolo):
    print(titolo)
    simboli = " .:#"                   # 0, poco, metà, pieno
    for riga in img:
        print("  " + "".join(simboli[min(3, int(v * 3 + 0.5))] for v in riga))

def intensita_titulus(img, f):
    riga = 4 // f
    return max(img[riga])

mostra(img, "originale 24x24")
for f in (2, 4):
    r = riduci(img, f)
    mostra(r, f"ridotta di {f} volte ({N // f}x{N // f})")
    print(f"  inchiostro massimo sulla riga del titulus: {intensita_titulus(r, f):.2f}\n")
```

Dopo il disegno originale, dovete ottenere:

```
ridotta di 2 volte (12x12)
              
              
     ::::::   
              
              
     ######   
     #::::#   
     #:  :#   
     #:  :#   
     #::::#   
     ######   
              
  inchiostro massimo sulla riga del titulus: 0.50

ridotta di 4 volte (6x6)
        
    ..  
   .::. 
   :..: 
   :..: 
   .::. 
  inchiostro massimo sulla riga del titulus: 0.25
```

Domanda: nella riduzione di quattro volte il corpo della lettera è ancora riconoscibile come una forma chiusa, il titulus è ridotto a due puntini chiari. Se foste il modello, e la lingua vi suggerisse una parola senza nasale in quel punto, che cosa scrivereste?

<details><summary>Risposta</summary>

Con ogni probabilità la parola senza nasale. Un segno a un quarto di intensità è un'evidenza debole, e un'evidenza debole perde contro un'attesa linguistica forte. È esattamente il meccanismo della prossima lezione: dove l'immagine dice poco, decide la lingua.
</details>

### Passo 5. Un titulus più spesso

Sostituite la riga `img[4][x] = 1` con `img[4][x] = 1; img[5][x] = 1`, cioè un titulus alto due pixel. Rieseguite e leggete le due righe «inchiostro massimo»: devono essere `1.00` e `0.50`. Domanda: che cosa vi dice questo sulla scelta di fotografare il manoscritto più da vicino?

<details><summary>Risposta</summary>

Che lo spessore del tratto *in pixel* è ciò che conta. Un titulus alto due pixel sopravvive intatto alla riduzione di due volte e a metà intensità a quella di quattro. Fotografare più da vicino, o ritagliare, rende ogni tratto più spesso in pixel nell'immagine che il modello riceve, e quindi più resistente alla riduzione.
</details>
