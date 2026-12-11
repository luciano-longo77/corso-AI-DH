# Lezione 4.1 · Il problema: parole che non vedono le vicine

**Parte**: Modulo 4 · Il transformer · lezione 1 di 6
**Durata**: livello 1, 30 minuti · livello 2, 35 minuti · livello 3, 45 minuti · laboratorio, 45 minuti
**Percorsi**: P2, P5

## Dove eravamo rimasti

Nel modulo 3 abbiamo tagliato il testo in token, cioè in pezzi di parola, e abbiamo dato a ogni token un vettore, una lista di numeri che ne rappresenta il significato: l'embedding. Nel modulo 2 avevamo visto come una rete neurale impara: pesi, strati, retropropagazione dell'errore.

Oggi scopriamo che manca un pezzo enorme. Un dizionario di vettori, per quanto ricco, non basta per leggere. Questa lezione è tutta dedicata al problema: che cosa manca, come si è provato a rimediare prima del 2017, e perché quei rimedi non bastavano. La soluzione, l'attenzione, arriva nella lezione 4.2. Ma se non sentite bene il problema, la soluzione vi sembrerà un trucco.

## Livello 1 · Essenziale

### Una parola, un vettore, nessun vicino

Prendete il token `cenzo`. Nel modulo 3 gli abbiamo assegnato un vettore, una riga di una grande tabella che non cambia mai: è identico in «il 3(z)o Vin / cenzo», all'inizio di c. 2r di A 31, e in qualunque altro testo. Ma che cosa *significa* `cenzo`, da solo? Niente. È metà di un nome. Il suo significato sta tutto nel fatto che, poco prima, c'è `Vin`.

Un caso meno estremo. A 31 nomina più volte una famiglia La Croce: «Francesco la / Croce» fra c. 2r e c. 2v, poi «Suoro Benedetta La Croce». Immaginate ora una frase costruita da me, che *non* è in A 31: «morì con le braccia in Croce». Lo stesso token, `Croce`, è un cognome nella prima e un oggetto sacro nella seconda. Con un vettore fisso il modello non può distinguerle: gli serve sapere chi c'è intorno.

Ecco il problema in una riga: **dopo il modulo 3, ogni token ha un vettore che non sa niente dei suoi vicini.** E un token che non sa niente dei vicini non può essere capito.

### Leggere è guardare intorno

Voi lo sapete benissimo. Quando sciogliete «S(an) Giou(anni)» a c. 1r, guardate «Monasterio di» prima e «del Riglione» dopo. Il richiamo `Rigl:` di c. 3v lo capite girando la carta e trovando «Riglione». Davanti a un «fù» dubbio, guardate come il copista scrive la stessa parola nelle righe vicine.

Nessuna parola, per un filologo, si legge da sola: si legge **in relazione a quelle che le stanno intorno**, a volte vicinissime, a volte lontane. Come si fa a far fare la stessa cosa a una macchina che maneggia solo vettori?

### Primo tentativo: la finestra

L'idea più semplice: per capire una parola, guardiamo le ultime tre che la precedono, mettiamo insieme i loro vettori e diamo tutto in pasto a una rete neurale. Per `cenzo` funzionerebbe quasi. Ma guardate come la trascrizione diplomatica registra il passaggio di carta:

`il 3(z)o Vin <richiamo: cenzo> // (c. 2r) cenzo`

Fra `Vin` e il secondo `cenzo` ci sono il richiamo e il marcatore di carta, cioè parecchi token. Una finestra di tre token, arrivata a `cenzo`, vedrebbe solo il marcatore: `Vin` sarebbe già fuori. Potete allargare la finestra, ma qualunque misura scegliate ci sarà sempre qualcosa appena fuori. È una soluzione rigida: la distanza massima è decisa una volta per tutte.

### Secondo tentativo: la media

Proviamo il contrario: prendiamo *tutto* il contesto e facciamo la media dei vettori di tutte le parole precedenti. Così niente resta fuori. Ma pensate a che cosa vuol dire. Nella frase «Hebbe quattro fratelli, et una sorella, li fratelli si chiamarono il primo Pietro, il 2(ond)o Carlo, il 3(z)o Vin», `Hebbe` conterebbe quanto `Vin`, mentre per capire `cenzo` la prima vi serve pochissimo e la seconda moltissimo. La media tratta tutti allo stesso modo, e più il testo è lungo più ogni parola si annacqua. La lezione 4.2 risolverà questo difetto con eleganza: la media resta, ma diventa *pesata*, con pesi che cambiano a seconda di chi guarda.

### Terzo tentativo: il lettore con il taccuino

Il terzo tentativo è quello che ha dominato l'elaborazione del linguaggio per buona parte degli anni Dieci di questo secolo, fino al 2017. Si chiama **rete ricorrente** (in inglese *recurrent neural network*, RNN).

Immaginate un lettore che legge una parola alla volta e tiene un taccuino con una sola scheda, sempre della stessa misura. Dopo ogni parola riscrive la scheda: prende quello che c'era, ci aggiunge la parola nuova e riassume tutto di nuovo sulla stessa scheda.

Quella scheda si chiama **stato nascosto** (*hidden state*): un vettore di misura fissa. Il «riscrivere la scheda» è una piccola rete neurale, sempre la stessa, che a ogni passo riceve lo stato vecchio e la parola nuova e produce lo stato nuovo. Il pregio è vero: in teoria la scheda può portarsi dietro informazioni da qualunque distanza.

### Il difetto: la scheda sbiadisce

In pratica succede quello che succederebbe a voi: le cose lette tanto tempo fa vengono riassunte, poi riassunte del riassunto, poi riassunte ancora. Dopo venti parole, della prima resta poco.

Nel laboratorio c'è una rete ricorrente minuscola, con una scheda di tre numeri. Legge la frase di c. 1v da «Hebbe» fino a «Vin»; poi la rileggiamo cambiando solo la prima parola, «Ebbe» invece di «Hebbe», e misuriamo quanto è diversa la scheda finale, al variare della lunghezza del pezzo letto:

| parole lette | ultima parola | differenza nella scheda finale |
|---|---|---|
| 1 | Hebbe | 1,003 |
| 2 | quattro | 0,497 |
| 4 | et | 0,153 |
| 8 | fratelli | 0,014 |
| 12 | primo | 0,001 |
| 19 | Vin | 0,000008 |

Dopo una parola la differenza è circa 1; dopo diciannove, otto milionesimi. Arrivata a `Vin`, per la rete è indifferente che la frase cominciasse con «Hebbe» o con «Ebbe». È il problema delle **dipendenze a lunga distanza**, e come vedrete al livello 2 non è un difetto della rete giocattolo: è una conseguenza diretta del riscrivere la scheda a ogni passo.

### Il secondo difetto: la fila

C'è un secondo problema, più pratico. Il lettore con il taccuino non può leggere la parola 10 prima di aver finito la parola 9, perché gli serve la scheda aggiornata: diciannove parole, diciannove passi in fila. Ma le schede grafiche (GPU) su cui si addestrano i modelli sono velocissime a fare moltissime operazioni *contemporaneamente*, e lente a farle una dopo l'altra. Su miliardi di parole, la differenza fra lavorare in parallelo e lavorare in fila è enorme.

### Che cosa promette il transformer

Nel 2017 esce un articolo dal titolo famoso: *Attention Is All You Need*, «l'attenzione è tutto ciò che serve» (Vaswani e altri, 2017). Propone un'architettura, il **transformer**, che butta via il taccuino. Al suo posto:

- **ogni parola guarda direttamente tutte le precedenti**, senza riassunti di riassunti: `Vin` è raggiungibile da `cenzo` in un passo, che fra loro ci siano tre token o tremila;
- **tutte le parole lo fanno contemporaneamente**, perché nessuna aspetta la scheda della precedente.

I grandi modelli linguistici descritti pubblicamente sono transformer o loro varianti. Le prossime cinque lezioni lo smontano pezzo per pezzo. Ma tenete fermo il punto di partenza, da cui riparte la lezione 4.2: abbiamo un vettore per ogni token, e ogni vettore è *isolato*. Il vettore di `cenzo` non sa che prima c'era `Vin`. Come si fa a fargli guardare indietro, e a guardare con più intensità le parole che servono?

### Verifica

<details><summary>Perché il vettore di embedding di `Croce`, da solo, non basta a capire la parola?</summary>

Perché è sempre lo stesso, in ogni contesto: non distingue il cognome di «Francesco la Croce» dall'oggetto di «le braccia in Croce». Il significato dipende dalle parole intorno, e l'embedding non le conosce.
</details>

<details><summary>Qual è il difetto della media di tutti i vettori del contesto?</summary>

Dà a tutte le parole lo stesso peso. `Hebbe` conta quanto `Vin` per capire `cenzo`, e più il testo è lungo più ogni parola si diluisce. Manca un modo di scegliere che cosa guardare.
</details>

<details><summary>Quali sono i due difetti della rete ricorrente?</summary>

La memoria sbiadisce: le informazioni lontane vengono riassunte tante volte che quasi scompaiono. E il calcolo è in fila: ogni parola aspetta la precedente, quindi non si sfrutta il calcolo in parallelo delle GPU.
</details>

### Riepilogo in cinque righe

1. Dopo l'embedding, ogni token ha un vettore fisso che non sa niente dei vicini.
2. Capire una parola richiede di guardare le altre, vicine e lontane, con intensità diverse.
3. La finestra fissa ha un limite rigido; la media tratta tutte le parole allo stesso modo.
4. La rete ricorrente riassume tutto su una scheda di misura fissa: la memoria sbiadisce e il calcolo è in fila.
5. Il transformer promette che ogni parola guardi direttamente tutte le altre, in parallelo.

## Livello 2 · Approfondito

### Riprendiamo il taccuino, con i numeri

Da dove vengono i numeri della tabella? La rete del laboratorio, a ogni parola, prende la scheda vecchia e la moltiplica per un fattore che ho chiamato `RITENZIONE`, 0,6; ci somma il contributo della parola nuova; passa tutto attraverso la tanh, la funzione del modulo 2 che schiaccia ogni numero fra −1 e 1.

Seguite la differenza fra la lettura con «Hebbe» e quella con «Ebbe». Dalla seconda parola in poi le due letture ricevono le stesse parole: le distingue solo la scheda che si portano dietro. E a ogni passo quella differenza viene moltiplicata per 0,6 e un po' compressa dalla tanh. Moltiplicate 0,6 per sé stesso diciotto volte: viene circa 0,0001; la tanh fa il resto, e si arriva a 0,000008. È un'erosione geometrica: ogni passo porta via una frazione fissa di quello che resta.

### E se la scheda non sbiadisse?

La tentazione è ovvia: alziamo `RITENZIONE`. Con 0,9 la differenza a `Vin` sale a 0,0029: si dimentica più lentamente, ma si dimentica. E con 1,5?

| parole lette | ritenzione 0,6 | ritenzione 0,9 | ritenzione 1,5 |
|---|---|---|---|
| 1 | 1,003 | 1,003 | 1,003 |
| 4 | 0,153 | 0,437 | 1,301 |
| 12 | 0,001 | 0,053 | 1,567 |
| 19 | 0,000008 | 0,0029 | 1,666 |

Con 1,5 la differenza *cresce*. Sembrerebbe un successo, ma la rete ora amplifica qualunque differenza, anche irrilevante: una virgola in più all'inizio cambierebbe tutto alla fine. Non è memoria, è instabilità. Sotto 1 si dimentica, sopra 1 si esplode: per ricordare le cose giuste e dimenticare quelle inutili serve qualcosa di più fine di un solo numero.

### Lo stesso problema, nell'addestramento

Lo stesso dilemma colpisce, più gravemente, l'apprendimento. Ricordate la regola della catena del modulo 2: la retropropagazione moltiplica fra loro le derivate di tutti i passaggi intermedi. Per correggere il modo in cui la rete ha trattato la prima parola, si risale attraverso diciannove passi, moltiplicando diciannove fattori. Se ogni fattore è minore di 1, il prodotto tende a zero: il segnale d'errore non arriva alle parole lontane, e la rete non *impara* mai a usarle. Si chiama **gradiente che svanisce** (*vanishing gradient*). Se ogni fattore è maggiore di 1, il prodotto esplode: **gradiente che esplode** (*exploding gradient*). È la stessa erosione della tabella, vista dal lato dell'apprendimento.

### I rimedi dell'epoca

Fra gli anni Novanta e il 2017 si sono trovati rimedi parziali, i cui nomi tornano spesso.

- **LSTM** (*long short-term memory*, Hochreiter e Schmidhuber, 1997). Accanto alla scheda c'è una «cella» di memoria che si aggiorna per *somma* invece che per riscrittura, controllata da **porte** (*gates*) apprese che decidono che cosa dimenticare, che cosa aggiungere, che cosa mostrare. Le informazioni importanti attraversano molti passi quasi intatte.
- **Codificatore e decodificatore** (*encoder-decoder*, 2014). Per tradurre, una rete ricorrente riassume la frase di partenza in un vettore e un'altra scrive la traduzione a partire da quel vettore. Tutta la frase deve passare per un solo vettore: un collo di bottiglia.
- **La prima attenzione** (Bahdanau, Cho e Bengio, 2014). Il decodificatore, mentre scrive ogni parola, guarda *tutti* gli stati del codificatore e ne fa una media pesata, con pesi calcolati a ogni passo. L'attenzione nasce così, come accessorio di una rete ricorrente.

Il passo del 2017 è radicale proprio per questo: l'accessorio diventa tutto. Si toglie la ricorrenza e si tiene solo l'attenzione.

### Quanto è lunga la fila

Un conto concreto. Nelle note editoriali del vostro progetto, le passate del livello B sull'unità cc. 3v-4r contano 216 parole ciascuna; in token sono di più, perché le forme antiche si spezzano in molti pezzi (modulo 3). Una rete ricorrente deve fare *almeno* 216 passi in fila. Un transformer elabora tutte le posizioni insieme, strato per strato: i passi in fila sono quanti gli strati, qualunque sia la lunghezza. Il lavoro totale non sparisce, anzi cresce più in fretta della lunghezza (lezione 4.6), ma si può fare in parallelo.

### Nel vostro lavoro: che cosa deve vedere il modello

Che cosa serve a un modello, mentre trascrive c. 2r, per non sbagliare?

- Il compimento di `Vin`, che sta alla fine di c. 1v.
- La norma del testimone sul confine di carta, che le note editoriali descrivono come costante: il richiamo porta il compimento della parola spezzata e la carta seguente riprende da lì.
- Le istruzioni del Prompt A, che stanno all'inizio del contesto, prima ancora dell'immagine. La regola R9, per esempio, dice: «La forma attesa non è la forma scritta», e cita `fu` accanto a `fù`, `segne`, `mesa`, `Colleggio`.
- Il profilo del testimone, se lo date al modello, con le sue frequenze: `fù` quindici volte, `fu` una sola, a c. 4r r. 15.

Alcune di queste informazioni sono a pochi token di distanza, altre a migliaia. Un lettore con il taccuino, arrivato alla riga 15 di c. 4r, della regola R9 avrebbe una traccia sbiadita come quella di «Hebbe» nella nostra tabella. Se potete scrivere istruzioni lunghe e sperare che vengano seguite fino in fondo, è perché nel transformer ogni token può tornare a guardarle direttamente. Non significa che le guardi sempre, né bene (lezione 4.6 e modulo 8): significa che il limite non è più strutturale.

### Verifica

<details><summary>Nella rete del laboratorio, perché la differenza fra «Hebbe» e «Ebbe» si riduce a ogni passo?</summary>

Perché dalla seconda parola in poi le due letture ricevono le stesse parole e differiscono solo nella scheda, che a ogni passo viene moltiplicata per 0,6 e compressa dalla tanh: erosione geometrica.
</details>

<details><summary>Perché alzare la ritenzione sopra 1 non risolve il problema?</summary>

Perché la rete amplifica qualunque differenza, anche irrilevante. Non è memoria selettiva, è instabilità; nell'addestramento diventa il gradiente che esplode.
</details>

<details><summary>Che cosa aggiunse l'attenzione di Bahdanau e colleghi (2014) alle reti ricorrenti?</summary>

La possibilità, per il decodificatore, di guardare a ogni parola tutti gli stati del codificatore e farne una media pesata, invece di dipendere da un solo vettore riassuntivo.
</details>

## Livello 3 · Esperto

### La ricorrenza in formula

Una rete ricorrente semplice, detta anche rete di Elman, si scrive così. Con xₜ l'embedding del token t e hₜ lo stato:

hₜ = tanh( W · hₜ₋₁ + U · xₜ + b )

W, U e b sono gli stessi a ogni passo: la rete è una sola, applicata in fila. Il programma del laboratorio è esattamente questa formula con W = 0,6 · I (la matrice identità moltiplicata per la ritenzione) e b = 0.

### Perché il gradiente svanisce

Quanto dipende hₜ da hₜ₋ₖ? Per la regola della catena:

∂hₜ / ∂hₜ₋ₖ = ∏ (da s = t−k+1 a t) diag(1 − hₛ²) · W

dove diag(1 − hₛ²) è la matrice diagonale delle derivate della tanh, tutte fra 0 e 1. La norma di questo prodotto è al più (‖W‖ · max tanh′)ᵏ. Se il valore singolare massimo di W è sotto 1, il prodotto decade di sicuro esponenzialmente in k; se è sopra 1, può crescere esponenzialmente (è una condizione necessaria per l'esplosione, non sufficiente). L'analisi classica è in Bengio, Simard e Frasconi (1994); Pascanu, Mikolov e Bengio (2013) l'hanno ripresa e hanno reso popolare il rimedio per l'esplosione, il taglio del gradiente (*gradient clipping*): se la norma del gradiente supera una soglia, lo si riscala. Per lo svanimento, nessun taglio aiuta.

### La cella dell'LSTM e la strada della somma

Nell'LSTM la memoria a lungo termine è una cella cₜ aggiornata così:

cₜ = fₜ ⊙ cₜ₋₁ + iₜ ⊙ gₜ

dove ⊙ è il prodotto componente per componente, fₜ è la porta dell'oblio, iₜ la porta d'ingresso e gₜ il contenuto candidato. Il punto essenziale è la **somma**: se fₜ ≈ 1, il gradiente attraversa il passo quasi senza perdite, perché la derivata di cₜ rispetto a cₜ₋₁ è fₜ stessa. È una strada di somme che attraversa il tempo. Tenetela a mente: nella lezione 4.5 la ritroverete, in forma più semplice, nelle connessioni residue del transformer, che sono una strada di somme che attraversa gli strati.

### Il confronto di Vaswani e colleghi

Nella sezione 4 di *Attention Is All You Need* una tabella confronta tre tipi di strato, con n la lunghezza della sequenza, d la dimensione dei vettori e k l'ampiezza del filtro convoluzionale:

| strato | operazioni per strato | operazioni in fila | distanza massima fra due posizioni |
|---|---|---|---|
| auto-attenzione | O(n² · d) | O(1) | O(1) |
| ricorrente | O(n · d²) | O(n) | O(n) |
| convoluzionale | O(k · n · d²) | O(1) | O(logₖ n) |

La terza colonna è quella che ci interessa di più: nell'attenzione due posizioni qualunque sono collegate in un passo, nella rete ricorrente il segnale deve attraversare tutte le posizioni intermedie. La prima colonna è il prezzo: il termine n² che vedremo pesare nella lezione 4.6.

Ma la storia non è chiusa: i modelli a spazio di stati (*state space models*) come Mamba (Gu e Dao, 2023) riportano in forma nuova l'idea ricorrente, con un costo lineare nella lunghezza. La partita fra «guardare tutto» e «riassumere» continua.

### Letture del livello 3

- Hochreiter e Schmidhuber, *Long Short-Term Memory*, «Neural Computation», 1997.
- Bahdanau, Cho e Bengio, *Neural Machine Translation by Jointly Learning to Align and Translate*, 2014: la nascita dell'attenzione.
- Pascanu, Mikolov e Bengio, *On the difficulty of training recurrent neural networks*, 2013.
- Vaswani e altri, *Attention Is All You Need*, 2017, sezione 4, «Why Self-Attention».

## Percorso di studio guidato

Seguite quest'ordine. Il tempo è indicativo.

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | [Andrej Karpathy, *The Unreasonable Effectiveness of Recurrent Neural Networks*](https://karpathy.github.io/2015/05/21/rnn-effectiveness/) (2015), fino agli esempi di testo generato | 40 min | che cosa riesce a fare una rete ricorrente a caratteri | che cosa sbaglia, nei testi lunghi, e perché? |
| 2 | [Christopher Olah, *Understanding LSTM Networks*](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) (2015) | 40 min | le figure della cella e delle tre porte | quale linea della figura corrisponde alla «strada della somma»? |
| 3 | [Jay Alammar, *Visualizing A Neural Machine Translation Model*](https://jalammar.github.io/visualizing-neural-machine-translation-mechanics-of-seq2seq-models-with-attention/) | 30 min | il collo di bottiglia del vettore unico e come l'attenzione lo allarga | in che cosa la sua attenzione somiglia alla media pesata del livello 1? |
| 4 | Vaswani e altri, 2017, sezione 4 e tabella 1 | 30 min | i tre criteri di confronto | perché gli autori danno tanto peso alla «lunghezza del percorso»? |

## Percorsi trasversali che passano da qui

- **Dal manoscritto al modello** (moduli 3 → 4 → 6): dopo il modulo 3 abbiamo vettori isolati; questa lezione dice perché non bastano e che cosa deve aggiungere il transformer prima che si possa generare una parola.
- **La matematica minima** (moduli 1 → 2 → 4 → 5): la regola della catena del modulo 2 diventa qui un prodotto di molti fattori, e si vede perché un prodotto lungo tende a zero o a infinito.

## Laboratorio 4.1 · Una memoria che sbiadisce

**Che cosa vi serve**: Python 3, nient'altro. **Tempo**: 45 minuti.

### Passo 1. Eseguite il programma

Copiate il programma in un file `memoria.py` ed eseguitelo con `python3 memoria.py`.

```python
# Una rete ricorrente in miniatura: legge una parola alla volta e tiene
# un "riassunto" (lo stato) di tre numeri. Misuriamo quanto la prima parola
# conta ancora nello stato finale, man mano che la frase si allunga.
# Pesi ed embedding sono scelti a mano per l'esercizio.
import math

RITENZIONE = 0.6      # quanto del vecchio riassunto sopravvive a ogni passo

frase = ("Hebbe quattro fratelli et una sorella li fratelli si chiamarono "
         "il primo Pietro il 2(ond)o Carlo il 3(z)o Vin").split()

def embedding(parola):
    # un vettore di tre numeri ricavato dalle lettere: arbitrario ma fisso
    s = sum(ord(c) for c in parola)
    return [math.sin(s), math.cos(s), math.sin(2 * s)]

W = [[RITENZIONE, 0.0, 0.0],    # come il vecchio stato entra nel nuovo
     [0.0, RITENZIONE, 0.0],
     [0.0, 0.0, RITENZIONE]]
U = [[0.5, 0.1, 0.0],           # come la parola nuova entra nel nuovo stato
     [0.0, 0.5, 0.1],
     [0.1, 0.0, 0.5]]

def passo(h, x):
    return [math.tanh(sum(W[i][j] * h[j] for j in range(3)) +
                      sum(U[i][j] * x[j] for j in range(3))) for i in range(3)]

def leggi(parole):
    h = [0.0, 0.0, 0.0]
    for p in parole:                 # un passo per parola, in fila
        h = passo(h, embedding(p))
    return h

def distanza(a, b):
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))

print("quanto cambia lo stato finale se la prima parola è 'Ebbe' invece di 'Hebbe'")
print(f"{'parole lette':>13s} {'ultima parola':>14s} {'differenza':>11s}")
for n in (1, 2, 4, 8, 12, len(frase)):
    pezzo = frase[:n]
    variante = ["Ebbe"] + pezzo[1:]
    d = distanza(leggi(pezzo), leggi(variante))
    print(f"{n:13d} {pezzo[-1]:>14s} {d:11.6f}")
print("passi in fila per leggere la frase:", len(frase))
```

Dovete ottenere esattamente questo:

```
quanto cambia lo stato finale se la prima parola è 'Ebbe' invece di 'Hebbe'
 parole lette  ultima parola  differenza
            1          Hebbe    1.002642
            2        quattro    0.496727
            4             et    0.152878
            8       fratelli    0.013570
           12          primo    0.001102
           19            Vin    0.000008
passi in fila per leggere la frase: 19
```

Domanda: guardando la colonna di destra, di quanto si riduce più o meno la differenza ogni volta che la rete legge una parola in più?

<details><summary>Risposta</summary>

Fra 1 e 2 parole si dimezza circa (da 1,00 a 0,50); poi ogni parola in più la moltiplica per un fattore fra 0,5 e 0,55, un po' meno del 0,6 della ritenzione, perché la tanh comprime ancora. È una decrescita geometrica: ogni parola porta via una frazione fissa di ciò che resta.
</details>

### Passo 2. Una memoria più tenace

Cambiate la riga `RITENZIONE = 0.6` in `RITENZIONE = 0.9` ed eseguite di nuovo. L'ultima riga della tabella deve diventare `19  Vin  0.002906`, e la riga di 12 parole `0.052817`. Domanda: la rete ricorda la prima parola?

<details><summary>Risposta</summary>

La ricorda meglio, ma non la ricorda: la differenza continua a scendere, solo più lentamente. Con una frase più lunga, per esempio un'unità di 216 parole, anche con 0,9 della prima parola non resterebbe traccia apprezzabile.
</details>

### Passo 3. Una memoria che esplode

Ora mettete `RITENZIONE = 1.5`. La colonna di destra deve diventare `1.002642`, `1.168591`, `1.301074`, `1.456566`, `1.567174`, `1.666252`. Domanda: la differenza cresce. Perché questo non è un buon risultato?

<details><summary>Risposta</summary>

Perché la rete amplifica qualunque differenza iniziale, anche insignificante: un'acca in più all'inizio cambia tutto alla fine. Non distingue ciò che conta da ciò che non conta.
</details>

### Passo 4. E se cambiamo l'ultima parola?

Rimettete `RITENZIONE = 0.6`. Poi sostituite la riga `variante = ["Ebbe"] + pezzo[1:]` con:

```python
    variante = pezzo[:-1] + ["Ebbe"]
```

Adesso a cambiare è l'*ultima* parola letta (il titolo stampato resta quello di prima: è solo testo). La colonna di destra deve diventare `1.002642`, `0.926580`, `0.772580`, `0.742068`, `0.939436`, `0.893969`. Domanda: che cosa vi dice questo confronto sul tipo di memoria di una rete ricorrente?

<details><summary>Risposta</summary>

Che la memoria è fortemente sbilanciata verso il recente: l'ultima parola pesa sempre molto, qualunque sia la lunghezza, mentre la prima svanisce. Per `cenzo`, che ha bisogno di `Vin` poco prima, potrebbe anche andare. Per una regola scritta all'inizio del prompt, migliaia di token prima, no.
</details>

### Passo 5. Sulla vostra carta

Senza programma. Prendete la riga della diplomatica `il 3(z)o Vin <richiamo: cenzo> // (c. 2r) cenzo, et il 4(t)o Stefano` e stimate a quale distanza, in parole o segni, si trova ciascuna delle informazioni che servono per trascrivere il secondo `cenzo` e per decidere al livello B che la parola è *Vincenzo*:

1. il compimento del nome;
2. il fatto che si tratta del terzo fratello;
3. la regola del protocollo che dice come trattare il richiamo.

<details><summary>Che cosa osservare</summary>

I primi due sono a poche parole. Il terzo sta nel prompt, all'inizio del contesto, a migliaia di token. Una rete ricorrente se la caverebbe forse con i primi due, quasi certamente non con il terzo. Nella lezione 4.2 vedrete un meccanismo per cui le tre distanze sono equivalenti: un passo solo. Che il modello usi bene la regola è un'altra questione: le note editoriali mostrano che proprio sui richiami i prompt hanno dovuto essere corretti più volte.
</details>
