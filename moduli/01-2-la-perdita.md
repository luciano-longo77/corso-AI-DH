# Lezione 1.2 · La perdita: un numero che dice quanto si sbaglia

**Parte**: Modulo 1 · Imparare dai dati · lezione 2 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, un'ora · laboratorio, un'ora
**Percorsi**: P5, P4, P1

## Dove eravamo rimasti

Nella lezione precedente abbiamo visto che un modello è una funzione con delle manopole, e che imparare vuol dire girarle fino a sbagliare il meno possibile sugli esempi. Abbiamo misurato l'errore in un modo che sembrava ovvio: di quanti minuti si sbaglia, in media.

Ma era davvero ovvio? Oggi scopriamo che «sbagliare il meno possibile» non ha un significato unico. Ci sono molti modi di misurare l'errore, e ognuno produce un modello diverso. La misura dell'errore si chiama **funzione di perdita**, ed è la scelta più importante, e più trascurata, di tutto l'addestramento. Per un modello linguistico, come vedremo alla fine, la perdita spiega da sola buona parte di quello che osservate su A 31.

## Livello 1 · Essenziale

### Una carta che vi ha fatto perdere la mattina

Riprendiamo il registro delle otto carte. Adesso aggiungiamo una nona carta, inventata ma verosimile: trenta righe, come tante altre, ma vi ha preso due ore. Magari un richiamo che non si capiva, una mano che cambiava, una riga sbiadita che avete dovuto confrontare con tre passate diverse. Centoventi minuti.

Che cosa deve fare il modello con questa carta? Ci sono due risposte possibili, e sono entrambe ragionevoli.

La prima: «È un'eccezione. Non deve cambiare la mia stima delle carte normali». La seconda: «È successo una volta, può succedere ancora. La stima deve tenerne conto».

Ecco il punto. Il modello non sa quale delle due risposte preferite. Lo decidete voi, scegliendo come misurare l'errore.

### Due modi di contare gli errori

Il primo modo è quello della lezione 1.1: lo scarto in valore assoluto, mediato su tutte le carte. Si chiama **errore assoluto medio** (in inglese *mean absolute error*, abbreviato MAE). Uno scarto di 10 minuti pesa dieci volte uno scarto di 1 minuto. Semplice e intuitivo.

Il secondo modo eleva ogni scarto al quadrato prima di fare la media. Si chiama **errore quadratico medio** (*mean squared error*, MSE). Perché il quadrato? Due motivi. Il primo è che toglie il segno: −3 e +3 diventano entrambi 9, quindi errori in eccesso e in difetto non si compensano. Il secondo, più importante, è che **ingigantisce gli errori grandi**. Uno scarto di 10 minuti non pesa dieci volte uno di 1 minuto: pesa cento volte.

Adesso guardate che cosa succede sul registro. Senza la carta anomala, i due criteri vanno quasi d'accordo: la retta migliore secondo il MAE prevede 65,8 minuti per una carta di trenta righe, quella secondo il MSE anche 65,8. Due strade diverse, stessa destinazione.

Aggiungete la carta da due ore. La retta del MAE si sposta appena: per trenta righe prevede ora 66,2 minuti. La retta del MSE salta: 73,5 minuti, e il costo per riga passa da circa 1,9 a 2,5. Una sola carta su nove ha spostato tutto il modello.

Perché? Il laboratorio ve lo fa misurare: con la retta scelta dal MSE, la carta anomala da sola produce l'85% della perdita totale. Per il MSE, quella carta è quasi l'unica cosa che conta, e il modello si deforma per avvicinarsi a lei.

### La perdita decide che cosa conta come errore

Fermiamoci su questa frase, perché è la lezione di oggi. **La funzione di perdita non misura l'errore: lo definisce.** Prima di sceglierla, «sbagliare» non vuol dire niente di preciso. Dopo averla scelta, il modello farà di tutto per ridurre *quel* numero, e solo quello.

Conoscete già questo fenomeno, nel vostro lavoro. Il vostro protocollo misura la qualità di una passata con la densità di intervento: interventi editoriali ogni mille parole. Un'altra misura molto diffusa per le trascrizioni è il CER, il tasso di errore sui caratteri (*character error rate*): quanti caratteri bisogna sostituire, cancellare o inserire per arrivare al testo giusto, diviso il numero di caratteri. Pensate a una passata che scrive `segno` per `segne`. Per il CER è un carattere su cinque, un errore minimo. Per voi è un intervento pieno: una forma del testimone cancellata e sostituita con la forma attesa. Due misure, due storie diverse dello stesso testo. Se doveste addestrare un sistema su una delle due, otterreste sistemi diversi.

### E per un modello linguistico?

Un modello linguistico non prevede minuti. Prevede, per ogni posizione del testo, quale pezzo di testo viene dopo. Più precisamente, dà una **probabilità** a ogni continuazione possibile. Come si misura l'errore di una previsione che è una probabilità?

L'idea è questa: si guarda che probabilità il modello aveva dato alla continuazione che poi è comparsa davvero. Se le aveva dato una probabilità alta, il modello è stato bravo e la perdita è bassa. Se le aveva dato una probabilità bassissima, il modello è stato colto di sorpresa e la perdita è alta. Questa perdita si chiama **entropia incrociata** (*cross-entropy*), e la vedrete in dettaglio nel modulo 5. Per oggi basta l'idea: si punisce la sorpresa.

Facciamo un esempio con un dato vero di A 31. Nel tratto validato, dal frontespizio a c. 5r, il profilo del testimone conta 15 occorrenze di `fù` con l'accento e una sola di `fu` senza, a c. 4r. Immaginate un modello che debba prevedere, ogni volta, se il copista accenterà o no. Quale probabilità deve dare a `fù` per avere la perdita più bassa su queste sedici occorrenze?

Il laboratorio ve lo fa calcolare, e la risposta è elegante: 15 su 16, cioè 93,75%. Esattamente la frequenza osservata. Né di più né di meno. Un modello che desse il 99% a `fù` sarebbe punito duramente sull'unico `fu`; uno che desse il 50% sarebbe punito su tutti i quindici `fù`.

Ecco la conseguenza, e tenetela a mente fino alla lezione 1.6: **minimizzare l'entropia incrociata insegna al modello a riprodurre le frequenze dei suoi dati.** Ciò che è frequente diventa probabile, ciò che è raro diventa improbabile. Un modello addestrato bene, su quelle sedici occorrenze, darebbe al `fu` senza accento il 6,25%. Non zero, ma poco. Abbastanza poco da perdere quasi sempre il confronto.

### Verifica

<details><summary>Perché l'errore quadratico medio è così sensibile alla carta da due ore?</summary>

Perché eleva al quadrato gli scarti: uno scarto grande pesa in proporzione al suo quadrato, quindi un solo esempio molto lontano può dominare la perdita (qui l'85% del totale) e spostare tutto il modello verso di sé.
</details>

<details><summary>Che cosa vuol dire che la perdita «definisce» l'errore invece di misurarlo?</summary>

Che prima di scegliere una perdita non c'è una nozione precisa di errore: scegliendo MAE, MSE, CER o densità di intervento si decide che cosa conta, e il modello addestrato ottimizzerà quella scelta e solo quella.
</details>

<details><summary>Che probabilità dà a «fù» il modello con la perdita più bassa sulle sedici occorrenze di A 31, e perché?</summary>

15/16, cioè 93,75%: la frequenza osservata. L'entropia incrociata è minima quando le probabilità del modello coincidono con le frequenze dei dati.
</details>

### Riepilogo in cinque righe

1. Per imparare serve un numero che dica quanto si sbaglia: la funzione di perdita.
2. Perdite diverse definiscono errori diversi e producono modelli diversi.
3. L'errore quadratico punisce molto gli errori grandi; quello assoluto li tratta in proporzione.
4. I modelli linguistici usano l'entropia incrociata, che punisce la sorpresa davanti alla parola vera.
5. Minimizzare l'entropia incrociata porta il modello a riprodurre le frequenze dei suoi dati: il raro diventa improbabile.

## Livello 2 · Approfondito

### Il calcolo, carta per carta

Riprendiamo la teoria del collega veloce, `w` = 1,5 e `b` = 15, sulle otto carte normali. Gli scarti, li conoscete dalla lezione 1.1, erano −2; 0; −3; −2,5; −6; −4; −8,5; −8.

Per il MAE si prendono i valori assoluti e si fa la media: (2 + 0 + 3 + 2,5 + 6 + 4 + 8,5 + 8) / 8 = 34 / 8 = 4,25.

Per il MSE si elevano al quadrato: 4; 0; 9; 6,25; 36; 16; 72,25; 64. La somma è 207,5, la media 25,94. Notate come i due scarti più grandi, −8,5 e −8, che nel MAE pesavano insieme circa la metà del totale (16,5 su 34), nel MSE ne pesano circa due terzi (136,25 su 207,5). Il quadrato concentra l'attenzione del modello sugli errori grandi.

Un dettaglio pratico: il MSE si misura in «minuti al quadrato», un'unità che non significa niente. Per riportarlo a minuti se ne prende la radice: √25,94 ≈ 5,1 minuti. È la *radice dell'errore quadratico medio* (RMSE), che trovate spesso nei rapporti tecnici.

### Quando preferire l'una o l'altra

Non c'è una perdita giusta in assoluto. C'è una perdita adatta a ciò che vi importa.

Se state pianificando il lavoro di un lotto intero, e una carta da due ore *capiterà* di nuovo, volete che il modello ne tenga conto: un modello che la ignora vi farà sottostimare il lotto. Il MSE fa al caso vostro. Se invece volete sapere quanto vi costa una carta tipica, e la carta anomala è un incidente, il MAE vi dà una stima più robusta. Robusta, in statistica, vuol dire proprio questo: poco sensibile a pochi dati anomali.

E c'è un fatto in più. La retta del MAE è legata alla **mediana**, quella del MSE alla **media**. Se il modello fosse una costante, come quello della lezione 1.1, la costante migliore per il MAE sarebbe la mediana dei minuti, quella migliore per il MSE la media. La mediana non si sposta se il valore più alto raddoppia; la media sì.

### Il costo della sorpresa, in numeri

Torniamo a `fù` e `fu`. La perdita di entropia incrociata per una singola occorrenza è −ln p, dove p è la probabilità che il modello aveva dato alla forma comparsa e ln è il logaritmo naturale. Il segno meno serve a renderla positiva, perché il logaritmo di un numero fra 0 e 1 è negativo. Ecco alcuni valori, calcolati dal programma del laboratorio:

| P(fù) data dal modello | perdita media sulle 16 occorrenze | costo dell'unico `fu` |
|---|---|---|
| 0,50 | 0,693 | 0,69 |
| 0,90 | 0,243 | 2,30 |
| **0,9375** | **0,234** | 2,77 |
| 0,99 | 0,297 | 4,61 |
| 0,999 | 0,433 | 6,91 |

Leggete l'ultima colonna. Quando il modello è quasi sicuro che il copista accenti, il costo dell'unico `fu` esplode: con p(fu) = 0,001, il costo è quasi 7, dieci volte quello di una previsione al 50%. L'entropia incrociata punisce in modo durissimo la *sicurezza sbagliata*. È per questo che un modello addestrato con questa perdita non arriva mai a dare probabilità zero a nulla: la punizione sarebbe infinita.

E leggete la colonna centrale. Il minimo, 0,234, sta esattamente a 15/16. Spostarsi in un verso o nell'altro peggiora la perdita.

### Nel vostro lavoro: la scelta della misura nel protocollo

Il vostro [PARAMETRI](REPO:docs/PARAMETRI.md) fa una cosa che, in apprendimento automatico, si fa troppo raramente: dichiara con precisione la sua misura e ne discute i difetti. Due esempi.

Primo: il numeratore della densità. Il documento spiega che conta l'intervento editoriale distinto, non l'evento registrato nel log, perché quando i due modelli sbagliano nello stesso punto il log ha due righe ma l'editore interviene una volta. Sul lotto 1, livello A, sono 54 eventi, 75 interventi, 68 su punti distinti: tre numeri diversi per «quanti errori». Scegliere fra loro è scegliere una perdita.

Secondo: la condizione congiunta di M4. Al livello B tutte le classi tranne `punteggiatura_errata` stavano sotto la soglia θ, eppure il livello non è stato dichiarato stabilizzato, perché la lacuna sui richiami ricorreva nelle unità 5 e 6 con la stessa causa: era sistematica. Una misura sola, la densità, avrebbe detto «tutto bene». È esattamente il problema del MAE con la carta anomala, ma rovesciato: un errore raro e grave che una media non vede. Il protocollo lo risolve aggiungendo una seconda condizione. Nel linguaggio di questa lezione: ha cambiato la funzione di perdita perché quella semplice non contava ciò che gli importava.

### Verifica

<details><summary>Perché il MSE si esprime in «minuti al quadrato», e come si riporta a minuti?</summary>

Perché si elevano al quadrato scarti misurati in minuti. Se ne prende la radice quadrata (RMSE): per la teoria w = 1,5, b = 15 vale circa 5,1 minuti.
</details>

<details><summary>Perché un modello addestrato con l'entropia incrociata non dà mai probabilità zero?</summary>

Perché il costo di un'occorrenza a cui era stata data probabilità p è −ln p, che tende all'infinito quando p tende a zero: una sola sorpresa totale renderebbe la perdita infinita.
</details>

<details><summary>Quale tratto del protocollo corrisponde a «cambiare la perdita perché quella semplice non vede un errore raro e grave»?</summary>

La seconda condizione di M4: una classe non è stabilizzata se un intervento sistematico persiste, anche con la densità sotto θ.
</details>

## Livello 3 · Esperto

### Le formule

Con n esempi (xᵢ, yᵢ) e previsioni ŷᵢ = w·xᵢ + b:

MAE = (1/n) · Σᵢ |ŷᵢ − yᵢ|

MSE = (1/n) · Σᵢ (ŷᵢ − yᵢ)²

dove Σᵢ significa «somma su tutti gli esempi». Per un modello che dà una distribuzione di probabilità p(· | contesto) sui token, e per una sequenza di token veri t₁, …, tₙ:

entropia incrociata = −(1/n) · Σᵢ ln p(tᵢ | t₁, …, tᵢ₋₁)

Con due sole forme possibili, `fù` con probabilità q e `fu` con probabilità 1 − q, e con k occorrenze di `fù` su n, la perdita è −[k·ln q + (n − k)·ln(1 − q)] / n. La derivata rispetto a q si annulla per q = k/n. Ecco la ragione formale del 15/16 del livello 2: la stima che minimizza l'entropia incrociata è la frequenza relativa. In statistica è la stima di **massima verosimiglianza** (*maximum likelihood*), e addestrare un modello linguistico con l'entropia incrociata equivale a cercare i parametri di massima verosimiglianza sui testi di addestramento.

### Una perdita è un'ipotesi sul rumore

C'è un modo più profondo di vedere la scelta fra MSE e MAE. Minimizzare il MSE equivale a supporre che gli scarti siano distribuiti come una curva a campana (gaussiana): errori piccoli frequenti, errori grandi rarissimi. Minimizzare il MAE equivale a supporre una distribuzione di Laplace, con code più pesanti, in cui gli errori grandi sono rari ma non rarissimi. Scegliere la perdita vuol dire dichiarare che cosa ci si aspetta dagli errori. Esistono anche compromessi: la perdita di Huber (1964) è quadratica per scarti piccoli e lineare per quelli grandi, proprio per avere la precisione del MSE senza la sua fragilità.

### Quando la misura diventa obiettivo

Un'osservazione dell'economista Charles Goodhart, riformulata dall'antropologa Marilyn Strathern, dice: quando una misura diventa un obiettivo, smette di essere una buona misura. In apprendimento automatico il fenomeno è sistematico, perché l'ottimizzazione è instancabile: il modello trova qualunque scorciatoia riduca il numero, anche quelle che nessuno aveva previsto. Nel modulo 5 lo vedrete nella forma più nota, quando un modello addestrato a piacere a un valutatore impara a compiacerlo invece che a essere corretto.

Per i modelli linguistici c'è una conseguenza diretta della lezione di oggi. L'entropia incrociata premia chi dà alta probabilità alle continuazioni frequenti. Non premia, da sola, la fedeltà a un'immagine, o la conservazione di una forma rara. Uno studio di McCoy e collaboratori (2023), intitolato *Embers of Autoregression*, mostra che le prestazioni dei modelli linguistici su compiti identici nella logica peggiorano quando la risposta corretta è una sequenza poco probabile. È la stessa dinamica di `segne` contro `segno`, osservata in modo sistematico.

### Letture del livello 3

- Goodfellow, Bengio, Courville, *Deep Learning*, 2016, sezione 5.5 («Maximum Likelihood Estimation»): perché MSE ed entropia incrociata sono due casi della stessa idea.
- R. Thomas McCoy, Shunyu Yao, Dan Friedman, Matthew Hardy, Thomas L. Griffiths, *Embers of Autoregression: Understanding Large Language Models Through the Problem They Are Trained to Solve*, 2023 (arXiv).
- Peter J. Huber, *Robust Estimation of a Location Parameter*, «Annals of Mathematical Statistics», 1964: il testo fondativo della statistica robusta.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Google, *Machine Learning Crash Course*, modulo «Linear regression», sezione sulla perdita ([developers.google.com/machine-learning/crash-course](https://developers.google.com/machine-learning/crash-course)) | 30 min | il confronto fra L1 (assoluto) e L2 (quadrato) e l'effetto dei valori anomali | il loro esempio di valore anomalo si comporta come la nostra carta da due ore? |
| 2 | Jurafsky e Martin, *Speech and Language Processing*, 3ª ed. in bozza, capitolo sulla regressione logistica, sezione sulla perdita di entropia incrociata ([web.stanford.edu/~jurafsky/slp3](https://web.stanford.edu/~jurafsky/slp3/)) | 45 min | come si arriva a −ln p | perché si usa il logaritmo e non la probabilità stessa? |
| 3 | Goodfellow, Bengio, Courville, *Deep Learning*, sezione 5.5 | 45 min | il legame fra massima verosimiglianza e MSE | quale ipotesi sul rumore rende il MSE la perdita «giusta»? |
| 4 | McCoy e altri, *Embers of Autoregression*, introduzione e prime figure | 40 min | gli esempi di compiti identici con risposte più o meno probabili | quale caso di A 31 ha la stessa struttura di uno dei loro esempi? |
| 5 | Nel repository: [PARAMETRI](REPO:docs/PARAMETRI.md), sezione «Metrica» | 20 min | la definizione di numeratore e denominatore di D | se un modello fosse addestrato a minimizzare D, quale scorciatoia potrebbe trovare? |

## Percorsi trasversali che passano da qui

- **La matematica minima** (moduli 1 → 2 → 3 → 4 → 5): qui compaiono la media, il quadrato e il logaritmo come strumenti di misura; il logaritmo della probabilità tornerà nella softmax e nell'addestramento del modulo 5.
- **Misurare e fidarsi** (moduli 1 → 10 → 12): ogni valutazione è la scelta di una perdita; la differenza fra CER e densità di intervento è il primo caso di un problema che il modulo 10 tratta per intero.
- **Capire perché il modello regolarizza e allucina** (moduli 1 → 3 → 4 → 5 → 6): l'entropia incrociata porta il modello a riprodurre le frequenze, e il raro diventa improbabile: è la prima metà della spiegazione di `segne` → `segno`.

## Laboratorio 1.2 · Due perdite, un'anomalia, e la frequenza di «fù»

**Che cosa vi serve**: Python 3, nient'altro. **Tempo**: un'ora.

### Passo 1. Due rette dagli stessi dati

Copiate il programma in un file `perdite.py` ed eseguitelo.

```python
# Due modi di misurare l'errore sulle stesse carte.
# Dati COSTRUITI: le otto carte della lezione 1.1.
carte = [(18, 44), (20, 45), (22, 51), (25, 55),
         (28, 63), (30, 64), (33, 73), (36, 77)]

def mae(w, b):   # errore assoluto medio: minuti di scarto, in media
    return sum(abs(w * x + b - y) for x, y in carte) / len(carte)

def mse(w, b):   # errore quadratico medio: scarti elevati al quadrato, in media
    return sum((w * x + b - y) ** 2 for x, y in carte) / len(carte)

def migliore(perdita):
    # ricerca a griglia: w da 0 a 4 (passi 0,05), b da -20 a 40 (passi 0,25)
    best = None
    for i in range(81):
        for j in range(241):
            w, b = i * 0.05, -20 + j * 0.25
            p = perdita(w, b)
            if best is None or p < best[0]:
                best = (p, w, b)
    return best

for nome, f in [("MAE", mae), ("MSE", mse)]:
    p, w, b = migliore(f)
    print(f"{nome}: migliore w={w:.2f} b={b:6.2f}  perdita={p:6.2f}  "
          f"previsione per 30 righe: {w * 30 + b:5.1f} min")
```

Dovete ottenere:

```
MAE: migliore w=1.85 b= 10.25  perdita=  1.10  previsione per 30 righe:  65.8 min
MSE: migliore w=1.90 b=  8.75  perdita=  1.56  previsione per 30 righe:  65.8 min
```

Domanda: le due rette hanno parametri diversi ma la stessa previsione per trenta righe. Come è possibile?

<details><summary>Risposta</summary>

Le due rette si incrociano vicino al centro dei dati (la media delle righe è 26,5): una è un po' più ripida e parte più in basso, l'altra il contrario. Vicino al centro prevedono quasi lo stesso, ai bordi divergono. Su dati senza anomalie le due perdite scelgono modelli simili.
</details>

### Passo 2. Aggiungete la carta da due ore

Subito dopo la definizione di `carte` aggiungete la riga:

```python
carte.append((30, 120))   # una carta anomala: due ore di lavoro
```

Eseguite. Dovete ottenere:

```
MAE: migliore w=1.90 b=  9.25  perdita=  6.98  previsione per 30 righe:  66.2 min
MSE: migliore w=2.50 b= -1.50  perdita=281.53  previsione per 30 righe:  73.5 min
```

Domanda: quale delle due rette usereste per stimare il tempo di un lotto di cinquanta carte, e quale per dire a un collega quanto costa una carta tipica?

<details><summary>Risposta</summary>

Per il lotto, se carte anomale capitano davvero con una certa regolarità, la retta del MSE tiene conto del loro costo. Per la carta tipica, la retta del MAE, che non si lascia trascinare dall'eccezione. Notate però che con una sola carta anomala non sapete quanto spesso capiti: è un problema di dati, non di perdita.
</details>

### Passo 3. Chi comanda nella perdita

Lasciate la carta anomala e aggiungete in fondo al file:

```python

# Passo 3: quanto pesa ciascuna carta nella perdita della retta scelta da MSE?
p, w, b = migliore(mse)
quadrati = [(x, y, (w * x + b - y) ** 2) for x, y in carte]
totale = sum(q for _, _, q in quadrati)
for x, y, q in quadrati:
    print(f"  carta {x:2d} righe, {y:3d} min: quadrato dello scarto {q:7.1f}  ({100 * q / totale:4.1f}% della perdita)")
```

L'ultima riga stampata deve essere:

```
  carta 30 righe, 120 min: quadrato dello scarto  2162.2  (85.3% della perdita)
```

Domanda: e la carta normale da trenta righe, 64 minuti, che percentuale pesa?

<details><summary>Risposta</summary>

Il 3,6%. Due carte con le stesse righe: una pesa ventiquattro volte l'altra. Per il MSE la carta anomala è quasi l'unico esempio del registro.
</details>

### Passo 4. La frequenza di «fù» in A 31

Copiate in un nuovo file `entropia.py` ed eseguitelo. I conteggi, 15 e 1, sono quelli del [profilo del testimone](REPO:profili/BCP-2-Qq-A-31.md).

```python
# Entropia incrociata su un caso vero: nel tratto frontespizio-c. 5r di A 31
# il profilo del testimone conta 15 occorrenze di "fù" e 1 di "fu".
import math
osservate = ["fù"] * 15 + ["fu"]

def perdita(p_accento):
    # il modello dà probabilità p_accento a "fù" e 1 - p_accento a "fu"
    tot = 0.0
    for forma in osservate:
        p = p_accento if forma == "fù" else 1 - p_accento
        tot += -math.log(p)              # costo di questa occorrenza
    return tot / len(osservate)

for p in [0.5, 0.8, 0.9, 15 / 16, 0.97, 0.99, 0.999]:
    print(f"P(fù)={p:.4f}  P(fu)={1 - p:.4f}  perdita media={perdita(p):.4f}  "
          f"costo dell'unico 'fu'={-math.log(1 - p):.2f}")
```

Dovete ottenere:

```
P(fù)=0.5000  P(fu)=0.5000  perdita media=0.6931  costo dell'unico 'fu'=0.69
P(fù)=0.8000  P(fu)=0.2000  perdita media=0.3098  costo dell'unico 'fu'=1.61
P(fù)=0.9000  P(fu)=0.1000  perdita media=0.2427  costo dell'unico 'fu'=2.30
P(fù)=0.9375  P(fu)=0.0625  perdita media=0.2338  costo dell'unico 'fu'=2.77
P(fù)=0.9700  P(fu)=0.0300  perdita media=0.2477  costo dell'unico 'fu'=3.51
P(fù)=0.9900  P(fu)=0.0100  perdita media=0.2972  costo dell'unico 'fu'=4.61
P(fù)=0.9990  P(fu)=0.0010  perdita media=0.4327  costo dell'unico 'fu'=6.91
```

Domanda: il modello con la perdita più bassa dà al `fu` di c. 4r il 6,25%. Se doveste scegliere la forma più probabile, quale scrivereste?

<details><summary>Risposta</summary>

`fù`, sempre. Il modello migliore secondo la perdita conosce perfettamente la frequenza dell'eccezione, ma se si sceglie ogni volta la forma più probabile l'eccezione non esce mai. È il meccanismo che le note editoriali registrano all'unità cc. 3v-4r: `fù` per `fu` in tutte e quattro le passate dei due modelli.
</details>

### Passo 5. Un modello abituato a un'altra lingua

Nell'elenco del ciclo aggiungete `0.01` all'inizio: `for p in [0.01, 0.5, 0.8, ...]`. Rappresenta un modello abituato all'italiano di oggi, dove *fu* non si accenta. La prima riga deve essere:

```
P(fù)=0.0100  P(fu)=0.9900  perdita media=4.3180  costo dell'unico 'fu'=0.01
```

Domanda: questo modello fa benissimo sull'unico `fu` e malissimo su tutto il resto. Che cosa vi suggerisce sul rapporto fra le abitudini di un modello e quelle di un testimone?

<details><summary>Risposta</summary>

Che la perdita di un modello su un testo dipende da quanto le frequenze dei suoi dati di addestramento somigliano a quelle del testo. Un modello abituato all'italiano moderno è «sorpreso» da ogni `fù` del testimone; uno abituato al testimone è sorpreso dall'unico `fu`. Nessuno dei due legge l'immagine: entrambi portano un'attesa. La lezione 1.6 parte da qui.
</details>
