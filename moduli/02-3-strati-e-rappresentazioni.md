# Lezione 2.3 · Strati e rappresentazioni: la rete che si inventa le caratteristiche

**Parte**: Modulo 2 · Reti neurali e retropropagazione · lezione 3 di 6
**Durata**: livello 1, 30 minuti · livello 2, 35 minuti · livello 3, 45 minuti · laboratorio, 50 minuti
**Percorsi**: P2, P1

## Dove eravamo rimasti

Nella lezione precedente abbiamo costruito la nostra prima rete neurale, ma l'abbiamo costruita noi. Tre neuroni: un OR, un NAND e un AND che legge le loro uscite. Abbiamo scelto i pesi a mano, sapendo già che lo XOR è «almeno uno, ma non entrambi».

Ricordate le due vie d'uscita della lezione 2.1? Quella era ancora la prima: il sapere lo mettevamo noi. Oggi facciamo il salto. Prendiamo la stessa forma di rete, mettiamo pesi a caso, e la lasciamo imparare dagli esempi. Poi apriamo lo strato di mezzo e guardiamo che cosa si è inventata. È la lezione in cui si capisce che cosa significa la parola più usata e meno spiegata di tutta l'intelligenza artificiale: **rappresentazione**.

## Livello 1 · Essenziale

### Dal costruire all'imparare

La rete del laboratorio ha la forma più semplice che risolva lo XOR, con un margine: due ingressi, tre neuroni in mezzo, un neurone di uscita. Gli strati in mezzo si chiamano **nascosti** (*hidden*), e il nome è più preciso di quanto sembri: nessuno dice a quei neuroni che cosa devono calcolare. Gli esempi dicono solo che cosa deve uscire alla fine.

All'inizio i pesi sono numeri a caso fra −1 e 1, e la rete risponde più o meno 0,5 a tutto: la perdita, la somma degli errori al quadrato sui quattro casi, vale 1,125. Poi la rete guarda i quattro esempi, corregge un poco i pesi, li riguarda, li corregge di nuovo. Come si calcolino le correzioni lo vedremo nella prossima lezione; per oggi vi basta sapere che è la discesa del gradiente del modulo 1, applicata a tutti i pesi insieme. Dopo mille giri la perdita è 0,018; dopo diecimila, 0,0005. Le risposte finali sono 0,011, 0,989, 0,989, 0,013. Lo XOR è imparato.

Fin qui niente di sorprendente: sapevamo dalla lezione 2.2 che tre neuroni bastano. La sorpresa viene adesso.

### Guardiamo dentro

Per ognuno dei quattro ingressi, chiediamo alla rete addestrata quanto vale ciascuno dei tre neuroni nascosti.

| ingresso | neurone 1 | neurone 2 | neurone 3 | uscita |
|---|---|---|---|---|
| (0, 0) | 0,95 | 0,95 | 1,00 | 0,011 |
| (0, 1) | 0,68 | 0,02 | 0,91 | 0,989 |
| (1, 0) | 0,72 | 0,02 | 0,91 | 0,989 |
| (1, 1) | 0,23 | 0,00 | 0,08 | 0,013 |

Guardate il neurone 2. È acceso solo quando nessun ingresso è acceso: è un **NOR**, «nessuno dei due». Guardate il neurone 3. È acceso sempre, tranne quando gli ingressi sono entrambi accesi: è un **NAND**, «non tutti e due». Il neurone 1 ha un comportamento più sfumato, che non corrisponde a nessuna porta logica pulita.

Nessuno ha scritto «NOR» o «NAND» da nessuna parte. Sono emersi dalla discesa del gradiente, perché erano utili. E notate: non sono le porte che avevamo scelto noi nella lezione 2.2, OR e NAND. La rete ha trovato una coppia diversa ma equivalente: lo XOR è vero quando «non nessuno» e «non tutti e due». Se cambiate il seme casuale, cioè il punto di partenza dei pesi, la rete trova un'altra soluzione ancora: nel laboratorio vedrete due neuroni che significano «solo il primo ingresso» e «solo il secondo». La regola appresa funziona sempre; la sua scomposizione interna cambia da un addestramento all'altro.

### Che cos'è una rappresentazione

Che cosa ha fatto lo strato nascosto? Ha preso ogni caso, descritto con i due numeri di partenza, e lo ha **ridescritto** con tre numeri nuovi. Non «c'è la *h*, è il verbo», ma «nessuna delle due condizioni», «non tutte e due», e una terza cosa sfumata. Questa nuova descrizione si chiama **rappresentazione** (*representation*): il modo in cui la rete, a un certo livello, «vede» l'ingresso.

E la nuova descrizione ha una proprietà preziosa: in essa il problema è diventato facile. Lo XOR, impossibile per una retta sui due ingressi originali, è una semplice congiunzione sui neuroni nascosti. Il neurone di uscita deve solo dire «sì se il NOR è spento e il NAND è acceso». È esattamente il trucco della caratteristica in più della lezione 2.1, con una differenza: la caratteristica giusta non l'avete inventata voi. Se l'è inventata la rete.

### L'occhio del paleografo

Avete un'esperienza personale di tutto questo, anche se non la chiamate così. Quando guardate una carta di A 31 non vedete macchie d'inchiostro. Vedete tratti, poi forme di lettere, poi legature e compendi, poi parole, poi un «il 3(z)o Vin» che vi fa aspettare un nome proprio. Ciascun livello è una ridescrizione del precedente, più adatta a decidere. E nessuno di questi livelli era dato: l'occhio del paleografo si forma guardando migliaia di carte. È una rappresentazione appresa.

Una rete profonda fa qualcosa di simile, con molti strati nascosti in fila. Ogni strato prende la rappresentazione del precedente e la trasforma in una più utile per il compito. Nelle reti che leggono immagini, gli studi che hanno visualizzato i neuroni trovano spesso, nei primi strati, unità sensibili a bordi e tratti orientati, e negli strati successivi unità che rispondono a forme sempre più composte. Nei modelli linguistici gli strati intermedi costruiscono rappresentazioni di parole nel loro contesto, di relazioni grammaticali, di argomenti. È questo il senso preciso della parola **deep** in *deep learning*, apprendimento profondo: molti strati, quindi molte ridescrizioni successive, quindi rappresentazioni via via più astratte.

### Quanti neuroni servono?

Il laboratorio fa una prova semplice: addestra la rete con uno, due, tre e otto neuroni nascosti, ciascuna volta partendo da quattro semi casuali diversi.

| neuroni nascosti | perdita finale, quattro semi |
|---|---|
| 1 | 0,70 in tutti e quattro |
| 2 | fra 0,0005 e 0,0010 |
| 3 | fra 0,0005 e 0,0006 |
| 8 | fra 0,0003 e 0,0005 |

Con un neurone solo la rete fallisce sempre. Con due ce la fa sempre. Oltre, migliora appena. Un neurone nascosto è una rappresentazione con un solo numero, e un numero solo non basta a separare i quattro casi in modo che l'uscita li distingua. Ritroveremo il motivo esatto al livello 2.

### Verifica

<details><summary>Perché gli strati in mezzo si chiamano «nascosti»?</summary>

Perché gli esempi dicono solo che cosa deve entrare e che cosa deve uscire. Che cosa debbano calcolare gli strati intermedi non lo dice nessuno: lo scoprono durante l'addestramento.
</details>

<details><summary>Che cosa ha imparato lo strato nascosto della rete XOR, nella prima esecuzione?</summary>

Due caratteristiche quasi logiche, un NOR («nessuno dei due») e un NAND («non tutti e due»), più un neurone sfumato. Nella nuova descrizione lo XOR diventa una congiunzione, che il neurone di uscita sa fare.
</details>

<details><summary>Se riaddestrate la rete con un altro seme, otterrete gli stessi neuroni nascosti?</summary>

In genere no. La rete trova un'altra scomposizione, ugualmente efficace: per esempio «solo il primo ingresso» e «solo il secondo». Il comportamento finale è lo stesso, la rappresentazione interna cambia.
</details>

### Riepilogo in cinque righe

1. Gli strati nascosti trasformano gli ingressi in una nuova descrizione, la rappresentazione, che nessuno ha prescritto.
2. Una buona rappresentazione rende facile il compito: lo XOR diventa una congiunzione sui neuroni nascosti.
3. La rete si inventa le caratteristiche che servono: è la seconda via della lezione 2.1.
4. Più strati in fila producono ridescrizioni via via più astratte: è il senso di «deep».
5. La stessa regola può essere appresa con rappresentazioni interne diverse.

## Livello 2 · Approfondito

### La geometria della ridescrizione

Mettiamo i quattro casi nello spazio dei neuroni nascosti, usando solo i due più netti, il NOR e il NAND:

| ingresso | posizione nel nuovo spazio (NOR, NAND) | risposta attesa |
|---|---|---|
| (0, 0) | (0,95; 1,00) | 0 |
| (0, 1) | (0,02; 0,91) | 1 |
| (1, 0) | (0,02; 0,91) | 1 |
| (1, 1) | (0,00; 0,08) | 0 |

Guardate le righe di (0, 1) e (1, 0). Nello spazio di partenza erano due angoli opposti del quadrato, lontanissimi. Nel nuovo spazio sono **lo stesso punto**. La rete ha reso identico ciò che per il compito è equivalente, e i due «no» sono finiti in due angoli diversi, ben lontani dal punto dei «sì». Ora una retta separa i casi senza fatica.

È la definizione più utile di una buona rappresentazione: **avvicina ciò che il compito tratta come uguale e allontana ciò che il compito distingue**. Tenetela a mente, perché la ritroverete nel modulo 3 con gli embedding, dove parole usate in contesti simili finiscono vicine. Ma tenete a mente anche il rovescio: se una rappresentazione rende vicine due cose, la rete le confonde facilmente. Ci torniamo fra poco su A 31.

### Perché un neurone solo non basta

Con un solo neurone nascosto, la rete addestrata risponde 0,013 a (0, 0) e 0,659 a tutti gli altri tre casi. Il neurone nascosto vale 0,67 su (0, 0) e 0 altrove. Che cosa è successo?

Un neurone, ricordate, è una somma pesata seguita da una piega monotona: può solo tracciare una retta nel quadrato di partenza e dire «di qua acceso, di là spento». Qualunque retta tracci, lo XOR non è separabile: almeno un «no» finisce dalla parte dei «sì». La rete ha fatto la scelta meno costosa: ha isolato (0, 0) e ha messo gli altri tre casi nello stesso mucchio, rispondendo per loro una via di mezzo, 0,659, che sbaglia meno di qualunque scelta netta. È il compromesso che abbiamo già visto fare alla retta nella lezione 2.1: quando la forma non basta, l'errore si spalma. La capacità di rappresentare, in una rete, dipende da quanti neuroni ha e da come sono disposti.

### La rottura della simmetria

C'è un dettaglio che sembra tecnico ed è invece profondo. Perché i pesi iniziali si scelgono **a caso**? Non sarebbe più ordinato partire, per esempio, da tutti pesi uguali a 0,5?

Provatelo nel laboratorio. Con tutti i pesi iniziali uguali, i tre neuroni nascosti ricevono gli stessi ingressi con gli stessi pesi, producono la stessa uscita, ricevono la stessa correzione, e restano identici per sempre. La rete ha tre neuroni, ma si comporta come se ne avesse uno: perdita finale 0,70, esattamente come nella prova con un neurone solo. Il caso iniziale serve a dare a ciascun neurone un punto di partenza diverso, così che ognuno possa specializzarsi in qualcosa. Senza diversità iniziale non c'è divisione del lavoro.

### Nel vostro lavoro: perché un modello legge *Biata* per *Riata*

Le [note editoriali](REPO:data/trascrizioni/A31_note-editoriali.md) registrano un tipo di errore che ora potete leggere dall'interno. Nelle prime unità, «Biata» per *Riata*, il cognome del gesuita del frontespizio. Nell'unità cc. 3v-4r, l'iniziale del toponimo *Riglione* «cambia a ogni passata: sesta variante registrata», mentre l'originale porta una **R**. E nella prima applicazione del protocollo, oggi in archivio, il log registra `Iesu` dove il testimone ha il nome sacro con la *G* iniziale.

Un modello multimodale legge un'immagine attraverso molti strati di rappresentazioni. In quelle intermedie, forme grafiche simili sono vicine: è proprio ciò che gli permette di riconoscere una *R* in una mano che non ha mai visto, perché la *R* di A 31 cade vicino alle migliaia di *R* viste in addestramento. Ma «vicino» vale anche per una *R* e una *B* di forma simile, o per certe *G* e *I* maiuscole. Quando l'immagine cade al confine fra due zone, piccole differenze fra una passata e l'altra bastano a far pendere la lettura da una parte o dall'altra: è l'oscillazione del *Riglione*, sei varianti diverse. Il vantaggio, leggere una mano mai vista senza addestramento specifico, e il difetto, confondere forme simili, nascono dallo stesso meccanismo.

Le note distinguono questo errore da un altro, e la distinzione è preziosa: «l'oscillazione paleografica si segnala da sé», perché cambia a ogni passata. L'errore pericoloso è quello stabile, come «Biata», che «sopravvive alla ripetizione e all'accordo fra i due modelli». Lì la rappresentazione non è incerta: ha deciso, e ha deciso male. Ci torneremo nella lezione 2.6 e nel percorso sulla regolarizzazione.

### Verifica

<details><summary>Che cosa succede, nello spazio dei neuroni nascosti, ai due casi (0, 1) e (1, 0)?</summary>

Finiscono nello stesso punto, (0,02; 0,91). La rete ha reso identici due casi che il compito tratta come equivalenti, e a quel punto una retta separa i «sì» dai «no».
</details>

<details><summary>Perché con tutti i pesi iniziali uguali la rete con tre neuroni fallisce come quella con uno?</summary>

Perché i tre neuroni partono uguali, ricevono le stesse correzioni e restano uguali: è come avere un neurone solo, ripetuto tre volte. La casualità iniziale rompe questa simmetria.
</details>

<details><summary>Perché l'oscillazione dell'iniziale di *Riglione* è meno pericolosa di «Biata» ripetuto in tutte le passate?</summary>

Perché un'oscillazione si vede confrontando le passate, mentre un errore stabile coincide in tutte e nessun controllo di coerenza lo intercetta. Il primo è una rappresentazione incerta, il secondo una rappresentazione che ha deciso male.
</details>

## Livello 3 · Esperto

### Il teorema di approssimazione universale

Nel 1989 George Cybenko dimostrò che una rete con **un solo** strato nascosto di neuroni sigmoidi, abbastanza largo, può approssimare con precisione arbitraria qualunque funzione continua su un dominio limitato. Hornik e altri estesero il risultato, mostrando che non dipende dalla sigmoide in particolare ma dalla struttura a strati con una non linearità adatta.

Il teorema è spesso citato a sproposito, come se dicesse che «le reti possono imparare tutto». Dice molto meno. Non dice **quanto largo** deve essere lo strato, e per certe funzioni la larghezza necessaria cresce in modo esponenziale con il numero degli ingressi. Non dice **come trovare** i pesi: è un teorema di esistenza, e la discesa del gradiente potrebbe non trovarli mai. E non dice nulla sulla **generalizzazione**, cioè sul comportamento della rete su casi non visti. Michael Nielsen, nel capitolo 4 del suo libro, ne dà una dimostrazione visiva molto chiara: due neuroni sigmoidi con pesi grandi formano un «gradino su e gradino giù», cioè un rettangolo, e sommando abbastanza rettangoli si disegna qualunque curva.

### Larghezza contro profondità

Se basta uno strato, perché le reti sono profonde? Perché la profondità permette di **riusare** le rappresentazioni. Prendete la parità di n bit, lo XOR generalizzato della lezione 2.1: una rete profonda può calcolare lo XOR a coppie, poi lo XOR dei risultati a coppie, e così via, riusando a ogni strato ciò che lo strato precedente ha già calcolato, con un numero di strati che cresce solo come il logaritmo di n. Esistono risultati teorici rigorosi (per esempio Telgarsky, 2016) che costruiscono funzioni calcolabili da reti profonde e piccole, ma da reti basse solo con un numero di neuroni enormemente più grande. In pratica, le reti profonde imparano con meno parametri ciò che una rete larga e bassa imparerebbe con difficoltà.

### Vedere le rappresentazioni: le sonde

Con tre neuroni possiamo leggere a occhio che cosa calcola ciascuno. Con migliaia di neuroni per strato non si può. Una tecnica diffusa è la **sonda lineare** (*linear probe*, Alain e Bengio, 2016): si congela la rete, si prendono le rappresentazioni di uno strato e si addestra sopra di esse un semplice classificatore lineare a riconoscere una proprietà, per esempio la parte del discorso. Se ci riesce bene, la proprietà è «leggibile linearmente» in quello strato. Applicata a BERT, questa famiglia di metodi ha mostrato una sorta di gerarchia: informazioni morfosintattiche più accessibili negli strati bassi, informazioni semantiche e di coreferenza più in alto (Tenney e altri, 2019). La cautela è d'obbligo: una sonda dice che un'informazione è *presente*, non che la rete la *usi*. Sul problema di capire che cosa i neuroni rappresentano davvero, e sul fatto che spesso un neurone ne rappresenta molte cose insieme, tornerete nel modulo 12.

### Letture del livello 3

- Cybenko, *Approximation by Superpositions of a Sigmoidal Function*, «Mathematics of Control, Signals and Systems», 1989.
- Bengio, Courville e Vincent, *Representation Learning: A Review and New Perspectives*, «IEEE Transactions on Pattern Analysis and Machine Intelligence», 2013.
- Tenney, Das e Pavlick, *BERT Rediscovers the Classical NLP Pipeline*, ACL 2019.
- Telgarsky, *Benefits of Depth in Neural Networks*, COLT 2016.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | [TensorFlow Playground](https://playground.tensorflow.org/), dataset «Exclusive or», un solo strato nascosto: provate 1, 2, 3 neuroni | 25 min | le piccole immagini dentro ciascun neurone nascosto, che mostrano che cosa calcola | con due neuroni, che forma ha la regione «accesa» di ciascuno? Somiglia a un NOR o a un NAND? |
| 2 | Michael Nielsen, *Neural Networks and Deep Learning*, capitolo 4, «A visual proof that neural nets can compute any function» | 60 min | come due neuroni formano un «rettangolo» (il *bump* di Nielsen) | che cosa il teorema non garantisce, secondo Nielsen? |
| 3 | Goodfellow, Bengio e Courville, sezione 6.4, «Architecture Design», in particolare la discussione sull'approssimazione universale e la profondità | 40 min | l'argomento per cui la profondità riduce il numero di unità necessarie | che cosa intendono gli autori con «riusare» le caratteristiche? |
| 4 | Chris Olah, Alexander Mordvintsev e Ludwig Schubert, *Feature Visualization*, «Distill», 2017 ([distill.pub](https://distill.pub/2017/feature-visualization/)) | 40 min | le immagini che eccitano neuroni di strati diversi | come cambia, dallo strato basso a quello alto, ciò a cui i neuroni rispondono? |

## Percorsi trasversali che passano da qui

- **Dal manoscritto al modello** (moduli 2 → 3 → 4 → 6): la rappresentazione nasce qui. Nel modulo 3 diventerà l'embedding di un token, nel modulo 4 il vettore contestualizzato dall'attenzione, nel modulo 6 la rappresentazione di una porzione d'immagine del manoscritto.
- **Capire perché il modello regolarizza e allucina** (moduli 1 → 2 → 3 → 5 → 6): le confusioni grafiche di A 31 nascono in rappresentazioni dove forme simili sono vicine; la regolarizzazione nasce dove le rappresentazioni addestrate su testi moderni trascinano la forma rara verso quella frequente.

## Laboratorio 2.3 · Aprire lo strato nascosto

**Che cosa vi serve**: Python 3, nient'altro. **Tempo**: 50 minuti.

### Passo 1. Addestrate la rete e guardate dentro

Copiate il programma in `xor_rete.py` ed eseguitelo. Le righe che calcolano le correzioni dei pesi (`dy`, `dh`) le spiegheremo nella lezione 2.4: per ora trattatele come una scatola chiusa.

```python
# Una rete 2-H-1 impara lo XOR. Poi guardiamo che cosa calcola lo strato nascosto.
import math, random
SEME, H, PASSO, EPOCHE = 0, 3, 0.5, 10000
random.seed(SEME)
dati = [((0, 0), 0), ((0, 1), 1), ((1, 0), 1), ((1, 1), 0)]
sig = lambda z: 1 / (1 + math.exp(-z))

W1 = [[random.uniform(-1, 1) for _ in range(2)] for _ in range(H)]
b1 = [0.0] * H
W2 = [random.uniform(-1, 1) for _ in range(H)]
b2 = 0.0

def avanti(x):
    h = [sig(W1[j][0] * x[0] + W1[j][1] * x[1] + b1[j]) for j in range(H)]
    y = sig(sum(W2[j] * h[j] for j in range(H)) + b2)
    return h, y

for epoca in range(EPOCHE + 1):
    perdita = 0
    for x, t in dati:
        h, y = avanti(x)
        perdita += (y - t) ** 2
        dy = 2 * (y - t) * y * (1 - y)
        dh = [dy * W2[j] * h[j] * (1 - h[j]) for j in range(H)]
        for j in range(H):
            W2[j] -= PASSO * dy * h[j]
            W1[j][0] -= PASSO * dh[j] * x[0]
            W1[j][1] -= PASSO * dh[j] * x[1]
            b1[j] -= PASSO * dh[j]
        b2 -= PASSO * dy
    if epoca in (0, 1000, 3000, EPOCHE):
        print(f"epoca {epoca:5d}  perdita {perdita:.4f}")

print("\ningresso  atteso  rete   strato nascosto")
for x, t in dati:
    h, y = avanti(x)
    print(f"{str(x):9s} {t:4d}   {y:5.3f}  {[round(v, 2) for v in h]}")
```

Dovete ottenere:

```
epoca     0  perdita 1.1250
epoca  1000  perdita 0.0183
epoca  3000  perdita 0.0023
epoca 10000  perdita 0.0005

ingresso  atteso  rete   strato nascosto
(0, 0)       0   0.011  [0.95, 0.95, 1.0]
(0, 1)       1   0.989  [0.68, 0.02, 0.91]
(1, 0)       1   0.989  [0.72, 0.02, 0.91]
(1, 1)       0   0.013  [0.23, 0.0, 0.08]
```

Domanda: quale neurone nascosto è un NOR e quale un NAND?

<details><summary>Risposta</summary>

Il secondo è il NOR: 0,95 solo su (0, 0), circa 0 altrove. Il terzo è il NAND: alto ovunque tranne su (1, 1), dove scende a 0,08. Il primo è sfumato e non corrisponde a una porta pulita.
</details>

### Passo 2. Cambiate il seme

Nella prima riga di parametri mettete `SEME, H, PASSO, EPOCHE = 1, 3, 0.5, 10000`. Dovete ottenere una perdita finale di nuovo 0,0005 e questo strato nascosto:

```
(0, 0)       0   0.007  [0.07, 0.07, 0.55]
(0, 1)       1   0.989  [0.94, 0.0, 0.06]
(1, 0)       1   0.989  [0.0, 0.94, 0.06]
(1, 1)       0   0.015  [0.02, 0.02, 0.0]
```

Domanda: che cosa calcolano ora i primi due neuroni, e come li combina l'uscita?

<details><summary>Risposta</summary>

Il primo è acceso solo su (0, 1): «solo il secondo ingresso». Il secondo solo su (1, 0): «solo il primo». L'uscita fa un OR dei due: «o solo l'uno, o solo l'altro», che è un'altra definizione dello XOR. Stessa regola, scomposizione interna diversa: un modo concreto di vedere perché leggere che cosa fa una rete è difficile.
</details>

### Passo 3. Due neuroni e uno solo

Mettete `SEME, H, PASSO, EPOCHE = 0, 2, 0.5, 10000`. Dovete ottenere perdita finale 0,0006 e neuroni nascosti `[1.0, 0.94]`, `[0.92, 0.02]`, `[0.92, 0.02]`, `[0.07, 0.0]`. Poi mettete `H = 1` (sempre seme 0). Dovete ottenere perdita finale 0,6999 e uscite `0.013`, `0.659`, `0.659`, `0.659`, con il neurone nascosto a `[0.67]`, `[0.0]`, `[0.0]`, `[0.0]`. Domanda: con due neuroni, che porte ha trovato la rete? Con uno solo, che cosa è riuscita a distinguere?

<details><summary>Risposta</summary>

Con due neuroni: il primo è un NAND (basso solo su (1, 1)), il secondo un NOR (alto solo su (0, 0)), la coppia minima sufficiente. Con uno solo: la rete distingue soltanto (0, 0) dagli altri tre casi, che finiscono nello stesso mucchio con una risposta di compromesso, 0,659. Un numero solo non basta a separare lo XOR.
</details>

### Passo 4. La simmetria

Rimettete `SEME, H = 0, 3`. Sostituite le righe di inizializzazione dei pesi con:

```python
W1 = [[0.5, 0.5] for _ in range(H)]
b1 = [0.0] * H
W2 = [0.5] * H
```

Dovete ottenere:

```
epoca     0  perdita 1.2454
epoca  1000  perdita 0.9324
epoca  3000  perdita 0.7081
epoca 10000  perdita 0.7011

ingresso  atteso  rete   strato nascosto
(0, 0)       0   0.017  [0.39, 0.39, 0.39]
(0, 1)       1   0.659  [0.0, 0.0, 0.0]
(1, 0)       1   0.659  [0.0, 0.0, 0.0]
(1, 1)       0   0.660  [0.0, 0.0, 0.0]
```

Domanda: perché i tre neuroni hanno sempre lo stesso valore, e perché il risultato somiglia a quello del passo 3 con `H = 1`?

<details><summary>Risposta</summary>

Perché partono identici e ricevono a ogni passo correzioni identiche: restano copie l'uno dell'altro. Tre copie dello stesso neurone valgono quanto un neurone solo, e infatti la rete fallisce come quella con `H = 1`. Il caso iniziale non è disordine: è ciò che permette ai neuroni di dividersi il lavoro.
</details>

### Passo 5. La tabella completa

Rimettete l'inizializzazione casuale. Ora un secondo programma, `confronto.py`, che addestra la rete con diversi numeri di neuroni e quattro semi. Ci mette qualche secondo.

```python
# Perdita finale della rete XOR al variare dei neuroni nascosti (H) e del seme.
import math, random
sig = lambda z: 1 / (1 + math.exp(-z))
dati = [((0, 0), 0), ((0, 1), 1), ((1, 0), 1), ((1, 1), 0)]

def addestra(H, seme, passo=0.5, epoche=10000):
    random.seed(seme)
    W1 = [[random.uniform(-1, 1) for _ in range(2)] for _ in range(H)]
    b1 = [0.0] * H
    W2 = [random.uniform(-1, 1) for _ in range(H)]
    b2 = 0.0
    for _ in range(epoche):
        perdita = 0
        for x, t in dati:
            h = [sig(W1[j][0]*x[0] + W1[j][1]*x[1] + b1[j]) for j in range(H)]
            y = sig(sum(W2[j]*h[j] for j in range(H)) + b2)
            perdita += (y - t) ** 2
            dy = 2 * (y - t) * y * (1 - y)
            dh = [dy * W2[j] * h[j] * (1 - h[j]) for j in range(H)]
            for j in range(H):
                W2[j] -= passo * dy * h[j]
                W1[j][0] -= passo * dh[j] * x[0]; W1[j][1] -= passo * dh[j] * x[1]
                b1[j] -= passo * dh[j]
            b2 -= passo * dy
    return perdita

for H in (1, 2, 3, 8):
    print(f"H={H}  parametri={4*H+1:3d}  perdita finale per i semi 0-3:",
          "  ".join(f"{addestra(H, s):.4f}" for s in range(4)))
```

Dovete ottenere:

```
H=1  parametri=  5  perdita finale per i semi 0-3: 0.6999  0.7001  0.7000  0.6999
H=2  parametri=  9  perdita finale per i semi 0-3: 0.0006  0.0005  0.0010  0.0006
H=3  parametri= 13  perdita finale per i semi 0-3: 0.0005  0.0005  0.0005  0.0006
H=8  parametri= 33  perdita finale per i semi 0-3: 0.0005  0.0003  0.0004  0.0003
```

Domanda: perché i parametri sono 4 × H + 1?

<details><summary>Risposta</summary>

Ogni neurone nascosto ha due pesi in ingresso e una distorsione, cioè tre parametri, più un peso verso l'uscita: quattro per neurone. Si aggiunge la distorsione del neurone di uscita. Con H = 3 sono 13 parametri; un modello linguistico grande ne ha miliardi, organizzati nello stesso modo, strato dopo strato.
</details>
