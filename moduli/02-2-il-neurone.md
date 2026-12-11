# Lezione 2.2 · Il neurone: una somma pesata e una piega

**Parte**: Modulo 2 · Reti neurali e retropropagazione · lezione 2 di 6
**Durata**: livello 1, 30 minuti · livello 2, 35 minuti · livello 3, 40 minuti · laboratorio, 45 minuti
**Percorsi**: P5, P2

## Dove eravamo rimasti

Nella lezione precedente abbiamo messo una retta in difficoltà. Abbiamo visto che una somma pesata di ingressi, per quanto ben regolata, non sa rappresentare un'interazione, e che nel caso estremo, lo XOR, non sa nemmeno separare i «sì» dai «no». La domanda «devo toccare la *h*?» della *Nota al testo* era il nostro esempio: la risposta dipende dalla combinazione di due condizioni, non da ciascuna presa da sola.

Ci siamo lasciati con due vie d'uscita: inventare a mano caratteristiche nuove, oppure costruire un modello che se le inventi da solo. Oggi cominciamo la seconda via dal pezzo più piccolo: il **neurone artificiale**. Vedrete che è quasi la retta che già conoscete. Quasi: c'è una piccola aggiunta, e quella aggiunta cambia tutto.

## Livello 1 · Essenziale

### Un neurone l'avete già scritto

Prima di definire qualunque cosa, guardate una regola del vostro protocollo. Il criterio M4 del [Protocollo v1.2](REPO:protocollo/Protocollo_v1.2.md) dice che una classe di errore è **stabilizzata** quando la densità di intervento D resta sotto la soglia θ per N facciate consecutive **senza intervento sistematico**. E aggiunge: «le due condizioni sono congiuntive».

Traduciamola in una piccola macchina. Ha due ingressi, ciascuno 1 o 0: «la densità è rimasta sotto soglia» e «non ci sono interventi sistematici». Ha un'uscita: «stabilizzata» o «ricorrente». Come la costruite con le operazioni del modulo 1?

Così. Date peso 1 a ciascun ingresso, sommate, e dite «stabilizzata» se la somma supera 1,5. Con un solo ingresso acceso la somma è 1, non basta. Con entrambi è 2, e passa. Avete appena costruito un **neurone** che calcola la congiunzione logica, l'AND. I pesi e la soglia li avete scelti voi, a mano, leggendo il protocollo.

Una rete neurale è fatta di migliaia, milioni, miliardi di pezzi come questo. Con una differenza decisiva: i pesi e le soglie nessuno li sceglie a mano. Si regolano da soli, con la discesa del gradiente.

### Il neurone in tre gesti

Un neurone artificiale fa tre cose, sempre le stesse.

1. **Moltiplica** ciascun ingresso per un peso (*weight*). Il peso dice quanto conta quell'ingresso, e il suo segno dice se spinge a favore o contro.
2. **Somma** i prodotti e aggiunge un numero fisso, la **distorsione** (*bias*). La distorsione sposta la soglia: un neurone con distorsione molto negativa è «difficile da convincere», uno con distorsione positiva si accende quasi sempre.
3. **Piega** il risultato con una **funzione di attivazione** (*activation function*).

I primi due gesti sono esattamente la retta del modulo 1, con più ingressi. Il terzo è la novità di oggi.

### Perché la piega deve essere morbida

Nel nostro neurone del protocollo la piega era un gradino: sotto 1,5 vale 0, sopra vale 1. È la funzione a gradino (*step function*), quella del percettrone storico. Perché le reti moderne non la usano?

Ricordatevi la nebbia del modulo 1. La discesa del gradiente funziona perché, in ogni punto, si sente con i piedi da che parte il terreno scende. Ma un gradino è un terreno fatto di pianori perfettamente piatti separati da scalini. Sul pianoro, muovere un po' un peso non cambia niente: la pendenza è zero, e non si sa dove andare. Sullo scalino, la pendenza è infinita. Con un gradino, la discesa del gradiente è cieca.

Serve allora una piega **morbida**: una curva che passi da «spento» ad «acceso» gradualmente, così che ogni piccolo spostamento dei pesi produca un piccolo cambiamento dell'uscita. Le più usate sono tre.

- La **sigmoide** (*sigmoid*) è una curva a S che schiaccia qualunque numero fra 0 e 1. A zero vale esattamente 0,5; a 3 vale circa 0,95; a −3 circa 0,05. È il gradino reso liscio. Storicamente è stata l'attivazione di tutte le reti; oggi si usa soprattutto quando l'uscita deve essere una probabilità di sì o no.
- La **ReLU** (*rectified linear unit*, unità lineare rettificata) è ancora più semplice: lascia passare i numeri positivi come sono, e trasforma i negativi in zero. Una retta piegata a gomito. È diventata molto diffusa nelle reti profonde, per ragioni che capiremo nella lezione 2.5.
- La **GELU** è una ReLU smussata: vicino allo zero la curva è morbida, e per valori un po' negativi lascia passare un piccolo valore negativo. Varianti di questo tipo sono quelle che si trovano negli strati dei transformer descritti pubblicamente.

### Perché la piega è indispensabile

Ora la domanda vera: perché non mettere in fila tante rette, senza piegare niente? Non sarebbe già una rete?

No, e la ragione è semplice. Pensate a due sconti successivi in un negozio: prima il 10%, poi il 20% sul prezzo già scontato. Sembrano due operazioni, ma equivalgono a un solo sconto del 28%. Due operazioni di quel tipo, messe in fila, ne fanno una sola dello stesso tipo.

Con le rette accade lo stesso. Una retta applicata al risultato di un'altra retta è ancora una retta. Potete impilare cento strati di somme pesate: il risultato è una sola somma pesata, con altri pesi. Nel laboratorio lo vedrete con i numeri: due strati costruiti a caso danno, per ogni ingresso, esattamente lo stesso risultato di un unico strato con pesi 3,5 e −1. E quindi avrebbero gli stessi limiti della lezione 2.1: niente interazioni, niente XOR.

Basta però inserire una piega fra i due strati, per esempio una ReLU, e la catena si spezza. Lo stesso programma mostra che con la ReLU, per l'ingresso (0, 1), i due strati danno 3 mentre lo strato unico dà −1. La piega ha introdotto qualcosa che nessuna somma pesata può imitare: un comportamento diverso secondo la zona in cui ci si trova. La ReLU, in fondo, è un piccolo «se»: *se* il valore è positivo lascialo passare, *altrimenti* azzeralo. E i «se», combinati, sono esattamente ciò che serve per le interazioni.

### Il neurone come porta logica

Con pesi grandi la sigmoide si comporta quasi come un gradino, e un neurone diventa una porta logica. Nel laboratorio costruiamo tre neuroni a mano:

| | (0,0) | (0,1) | (1,0) | (1,1) |
|---|---|---|---|---|
| **AND**, pesi 10 e 10, distorsione −15 | 0,000 | 0,007 | 0,007 | 0,993 |
| **OR**, pesi 10 e 10, distorsione −5 | 0,007 | 0,993 | 0,993 | 1,000 |
| **NAND**, pesi −10 e −10, distorsione 15 | 1,000 | 0,993 | 0,993 | 0,007 |

Leggete la riga dell'AND: la distorsione −15 è il «difficile da convincere». Un solo ingresso acceso porta la somma a −5, e la sigmoide di −5 è quasi zero. Servono entrambi per arrivare a +5.

E lo XOR? Un solo neurone non può: è una somma pesata seguita da una piega monotona, e la lezione 2.1 ci ha detto che nessuna soglia su una somma pesata separa lo XOR. Ma guardate le righe dell'OR e del NAND. Lo XOR è vero esattamente quando sono veri **entrambi**: almeno un ingresso acceso, ma non tutti e due. Allora basta mettere un terzo neurone, un AND, che prenda come ingressi le uscite dei primi due. Nel laboratorio lo farete, e otterrete 0,007, 0,992, 0,992, 0,007. Tre neuroni in due strati hanno fatto ciò che nessuna retta poteva fare. È la vostra prima rete neurale.

### Che cosa non è un neurone

Una parola sul nome. «Neurone» è un'analogia storica: nel 1943 McCulloch e Pitts proposero un modello logico molto semplificato della cellula nervosa, e il nome è rimasto. È utile per ricordare la struttura, molti ingressi e un'uscita, ma fuorviante se preso alla lettera. Un neurone artificiale è una somma pesata seguita da una piega, niente di più. Quando leggete che un modello ha «miliardi di neuroni», non immaginate un cervello: immaginate un foglio di calcolo molto grande.

### Verifica

<details><summary>Quali sono i tre gesti di un neurone, e quale di essi è la novità rispetto alla retta?</summary>

Moltiplicare gli ingressi per i pesi; sommare e aggiungere la distorsione; applicare la funzione di attivazione. I primi due sono la retta del modulo 1; la novità è la piega, cioè l'attivazione non lineare.
</details>

<details><summary>Perché non si usa la funzione a gradino nelle reti moderne?</summary>

Perché ha pendenza zero quasi ovunque: muovendo un po' i pesi l'uscita non cambia, e la discesa del gradiente non sa in quale direzione andare. Una piega morbida come la sigmoide fa corrispondere a piccoli spostamenti dei pesi piccoli cambiamenti dell'uscita.
</details>

<details><summary>Perché cento strati senza attivazione non servono a nulla?</summary>

Perché una somma pesata di somme pesate è ancora una somma pesata, come due sconti successivi equivalgono a uno solo. Cento strati lineari si riducono a uno, con gli stessi limiti.
</details>

### Riepilogo in cinque righe

1. Un neurone moltiplica gli ingressi per i pesi, somma, aggiunge la distorsione e applica una piega.
2. La piega deve essere morbida, perché la discesa del gradiente ha bisogno di una pendenza da seguire.
3. Sigmoide, ReLU e GELU sono le pieghe più comuni; nei transformer si usano varianti della ReLU smussate.
4. Senza piega, impilare strati non serve: la composizione di somme pesate è una somma pesata.
5. Con la piega, tre neuroni in due strati risolvono lo XOR che nessuna retta risolve.

## Livello 2 · Approfondito

### Leggere la sigmoide e la ReLU con i numeri

Il primo blocco del programma del laboratorio stampa le tre attivazioni per alcuni valori di ingresso:

| z | sigmoide | ReLU | GELU |
|---|---|---|---|
| −3 | 0,047 | 0 | −0,004 |
| −1 | 0,269 | 0 | −0,159 |
| −0,5 | 0,378 | 0 | −0,154 |
| 0 | 0,500 | 0 | 0 |
| 0,5 | 0,622 | 0,5 | 0,346 |
| 1 | 0,731 | 1 | 0,841 |
| 3 | 0,953 | 3 | 2,996 |

Tre cose da notare. La sigmoide è quasi lineare vicino allo zero, fra −1 e 1 cresce di circa un quarto per unità, e quasi piatta oltre ±3: lì si dice che è **satura**. La saturazione sarà il problema centrale della lezione 2.5, perché dove la curva è piatta la pendenza è quasi zero, e la discesa del gradiente torna cieca come col gradino.

La ReLU non satura mai dal lato positivo: per z = 3 dà 3, per z = 300 darebbe 300. In compenso è esattamente zero su tutto il lato negativo. Un neurone ReLU che per qualche ragione riceve sempre valori negativi non produce mai niente e non impara più: si parla di **neurone morto** (*dead neuron*).

La GELU somiglia alla ReLU per valori grandi, positivi o negativi, ma vicino allo zero è morbida, e fra −1 e 0 è leggermente negativa. È un compromesso che in pratica si è rivelato utile nelle reti per il linguaggio.

### La scala dei pesi è la decisione del neurone

Confrontate due versioni dell'AND. Con pesi 10, 10 e distorsione −15 le uscite sono quasi 0 o quasi 1. Con pesi 1, 1 e distorsione −1,5, che descrivono *la stessa* soglia, le uscite diventano 0,182, 0,378, 0,378, 0,622.

La regola logica è la stessa: il valore più alto è ancora su (1, 1). Ma il neurone è diventato **prudente**: risponde «forse sì» dove prima rispondeva «sì», e «forse no» dove prima rispondeva «no». Moltiplicare tutti i pesi per lo stesso numero non cambia *dove* il neurone mette la soglia, ma quanto è *netto* nel decidere. Ritroverete questo stesso fenomeno nella temperatura della generazione e nell'attenzione del modulo 4: dividere o moltiplicare dei punteggi prima di una funzione esponenziale regola la decisione fra il netto e lo sfumato.

### La distorsione è una soglia mobile

Nell'AND e nell'OR i pesi sono identici, 10 e 10. Cambia solo la distorsione: −15 contro −5. È la distorsione a decidere quanti ingressi accesi servono: con −15 ne servono due, con −5 ne basta uno. In termini editoriali, i pesi dicono che cosa conta e quanto, la distorsione dice quanto deve essere forte la prova complessiva prima di pronunciarsi.

### Nel vostro lavoro: soglie dichiarate e soglie apprese

Torniamo al criterio M4. Il neurone che lo implementa ha pesi e soglia scelti a mano, e il protocollo è esplicito sul perché: il criterio M3 vuole la soglia θ «fissata prima della sperimentazione», e la scheda [PARAMETRI](REPO:docs/PARAMETRI.md) aggiunge che i parametri sono «congelati» e che ogni modifica apre una nuova versione del protocollo.

È una scelta che ora potete leggere in controluce. Se lasciaste regolare θ ai dati, guardando le densità ottenute, la soglia finirebbe dove fa dichiarare stabilizzate le classi che si vorrebbe stabilizzate: sarebbe come regolare un modello guardando l'insieme di test, l'errore che il modulo 1 vi ha insegnato a temere. Una rete neurale fa il contrario per mestiere: impara le sue soglie dai dati. Va benissimo per prevedere la parola successiva; non va bene per un criterio di misura, che deve stare fuori dal gioco.

C'è anche una seconda differenza. Il criterio M4 è un gradino: una classe è stabilizzata o no, senza vie di mezzo, e la congiunzione è rigida. Un neurone con la sigmoide risponderebbe «stabilizzata al 62%». È ciò che fanno, a ogni passo, i modelli che usate: anche quando sembrano affermare, producono gradazioni di probabilità. Le regole editoriali sono gradini; i modelli sono sigmoidi. Gran parte della fatica di far applicare a un modello una norma come la *Nota al testo* sta in questa differenza.

### Verifica

<details><summary>Che cosa succede all'uscita di un neurone se si dividono per dieci tutti i suoi pesi e la distorsione?</summary>

La soglia resta nello stesso punto, ma la decisione diventa sfumata: i valori vicini a 0 e a 1 si avvicinano a 0,5. Il neurone esprime la stessa regola con meno sicurezza.
</details>

<details><summary>Che cos'è un neurone «morto»?</summary>

Un neurone ReLU che riceve sempre valori negativi: produce sempre zero, la sua pendenza è zero, e la discesa del gradiente non può più modificarne i pesi.
</details>

<details><summary>Perché il protocollo non lascia che la soglia θ si regoli sui dati, come farebbe una rete?</summary>

Perché θ è uno strumento di misura: se si regolasse guardando i risultati, finirebbe dove conferma ciò che si vuole vedere. È lo stesso motivo per cui l'insieme di test non si guarda durante lo sviluppo.
</details>

## Livello 3 · Esperto

### Il neurone e lo strato in notazione compatta

Per un neurone con ingressi x₁, …, xₙ, pesi w₁, …, wₙ, distorsione b e attivazione φ:

a = φ(w₁·x₁ + … + wₙ·xₙ + b) = φ(w · x + b)

dove w · x è il prodotto scalare. Uno **strato** di m neuroni che leggono gli stessi n ingressi si scrive con una matrice W di m righe e n colonne, una riga per neurone:

h = φ(W·x + b)

con φ applicata a ogni componente. Tutto il calcolo di uno strato è dunque una moltiplicazione fra matrice e vettore seguita da una funzione elemento per elemento. È per questo che le reti neurali girano così bene sulle GPU, che sono macchine costruite per moltiplicare matrici.

### Perché la composizione lineare collassa

Se due strati non hanno attivazione, h = A·x e y = B·h, allora y = B·(A·x) = (B·A)·x: il prodotto B·A è una sola matrice. Con le distorsioni il risultato è lo stesso, perché B·(A·x + a) + c = (B·A)·x + (B·a + c). Nel programma, A = [[1, −2], [0,5, 1]] e B = [2, 3] danno B·A = [3,5, −1]: lo strato unico del laboratorio.

### Le derivate delle attivazioni

Nella lezione 2.4 serviranno le pendenze delle attivazioni, e conviene vederle subito.

- Sigmoide: σ(z) = 1 / (1 + e^(−z)), con derivata σ′(z) = σ(z)·(1 − σ(z)). Il massimo è 0,25, per z = 0; per |z| grande tende a zero.
- ReLU: derivata 1 per z > 0, 0 per z < 0 (in z = 0 si sceglie per convenzione uno dei due valori).
- GELU: GELU(z) = z·Φ(z), dove Φ è la funzione di ripartizione della normale standard. Si può leggere come «lascia passare z con la probabilità che una variabile normale sia minore di z». Il programma la calcola esattamente con la funzione d'errore, `math.erf`.

### Le attivazioni dei transformer

Nei transformer il neurone vive dentro lo strato chiamato **MLP** o *feed-forward*: ogni vettore viene proiettato in uno spazio più largo (spesso circa quattro volte), passato per l'attivazione, e riproiettato indietro. I primi modelli della famiglia GPT e BERT usavano la GELU (Hendrycks e Gimpel, 2016). Molti modelli successivi descritti pubblicamente usano unità con **porta** (*gated*), come la SwiGLU proposta da Shazeer (2020):

SwiGLU(x) = (Swish(x·W) ⊙ (x·V))·W₂

dove ⊙ è il prodotto elemento per elemento e Swish(z) = z·σ(z). Un ramo calcola un valore, l'altro decide quanto lasciarne passare: è un neurone che moltiplica, oltre che sommare. Shazeer stesso, nel suo articolo, ammette di non avere una spiegazione del perché queste varianti funzionino meglio, e attribuisce il successo, con una formula famosa, alla «benevolenza divina».

### Letture del livello 3

- McCulloch e Pitts, *A Logical Calculus of the Ideas Immanent in Nervous Activity*, «Bulletin of Mathematical Biophysics», 1943.
- Glorot, Bordes e Bengio, *Deep Sparse Rectifier Neural Networks*, AISTATS 2011: perché la ReLU funziona nelle reti profonde.
- Hendrycks e Gimpel, *Gaussian Error Linear Units (GELUs)*, 2016.
- Shazeer, *GLU Variants Improve Transformer*, 2020.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Michael Nielsen, *Neural Networks and Deep Learning*, capitolo 1, sezione «Sigmoid neurons» | 30 min | perché piccoli cambiamenti dei pesi devono dare piccoli cambiamenti dell'uscita | che cosa dice Nielsen del percettrone come «caso limite» del neurone sigmoide? |
| 2 | [TensorFlow Playground](https://playground.tensorflow.org/), dataset «Exclusive or», uno strato nascosto con 2-4 neuroni | 20 min | il menu «Activation»: provate Linear, Sigmoid, ReLU | con «Linear» la rete risolve lo XOR? Perché? |
| 3 | Andrej Karpathy, *The spelled-out intro to neural networks and backpropagation: building micrograd* (YouTube, 2022), la parte in cui costruisce un neurone con la tangente iperbolica | 30 min | come il neurone viene scritto come somma pesata più attivazione | che differenza c'è fra la tangente iperbolica e la sigmoide della lezione? |
| 4 | Goodfellow, Bengio e Courville, *Deep Learning*, sezione 6.3, «Hidden Units» | 40 min | la discussione dei vantaggi della ReLU e dei suoi difetti | perché gli autori sconsigliano la sigmoide negli strati nascosti? |

## Percorsi trasversali che passano da qui

- **La matematica minima** (moduli 1 → 2 → 3 → 4 → 5 → 6): il neurone è un prodotto scalare seguito da una funzione; la sigmoide è la sorella a due valori della softmax che ritroverete nell'attenzione e nella generazione.
- **Dal manoscritto al modello** (moduli 2 → 3 → 4 → 6): lo strato MLP del transformer, dove secondo gli studi di interpretabilità si concentra molta della conoscenza appresa, è fatto esattamente di neuroni come questi.

## Laboratorio 2.2 · Costruire neuroni a mano

**Che cosa vi serve**: Python 3, nient'altro. **Tempo**: 45 minuti.

### Passo 1. Eseguite il programma

Copiate il programma in `neurone.py` ed eseguitelo con `python3 neurone.py`.

```python
# Un neurone artificiale: somma pesata, distorsione, funzione di attivazione.
import math

def sigmoide(z): return 1 / (1 + math.exp(-z))
def relu(z):     return max(0.0, z)
def gelu(z):     return 0.5 * z * (1 + math.erf(z / math.sqrt(2)))
def identita(z): return z

def neurone(x, w, b, att):
    z = sum(xi * wi for xi, wi in zip(x, w)) + b   # 1-2: somma pesata + distorsione
    return att(z)                                   # 3: la "piega"

# 1. Che cosa fanno le attivazioni
print("   z   sigmoide   ReLU    GELU")
for z in (-3, -1, -0.5, 0, 0.5, 1, 3):
    print(f"{z:5.1f}   {sigmoide(z):6.3f}  {relu(z):6.3f}  {gelu(z):6.3f}")

# 2. Un neurone con pesi scelti a mano fa una porta logica
porte = {"AND":  ([10, 10], -15),
         "OR":   ([10, 10], -5),
         "NAND": ([-10, -10], 15)}
print("\ningressi   " + "   ".join(f"{p:>5s}" for p in porte))
for x in [(0, 0), (0, 1), (1, 0), (1, 1)]:
    print(f"{str(x):9s}" + "".join(f"{neurone(x, w, b, sigmoide):8.3f}" for w, b in porte.values()))

# 3. Due strati senza piega equivalgono a uno strato solo
A = [[1.0, -2.0], [0.5, 1.0]]       # primo strato: 2 ingressi -> 2 uscite
B = [2.0, 3.0]                      # secondo strato: 2 ingressi -> 1 uscita
C = [B[0]*A[0][0] + B[1]*A[1][0], B[0]*A[0][1] + B[1]*A[1][1]]   # strato unico
print(f"\nstrato unico equivalente: pesi {C}")
for att, nome in ((identita, "senza piega"), (relu, "con ReLU")):
    print(nome)
    for x in [(1, 0), (0, 1), (1, 1), (2, 1)]:
        h = [neurone(x, riga, 0, att) for riga in A]
        due = neurone(h, B, 0, identita)
        uno = neurone(x, C, 0, identita)
        print(f"  x={x}  due strati {due:6.2f}   strato unico {uno:6.2f}")
```

Dovete ottenere:

```
   z   sigmoide   ReLU    GELU
 -3.0    0.047   0.000  -0.004
 -1.0    0.269   0.000  -0.159
 -0.5    0.378   0.000  -0.154
  0.0    0.500   0.000   0.000
  0.5    0.622   0.500   0.346
  1.0    0.731   1.000   0.841
  3.0    0.953   3.000   2.996

ingressi     AND      OR    NAND
(0, 0)      0.000   0.007   1.000
(0, 1)      0.007   0.993   0.993
(1, 0)      0.007   0.993   0.993
(1, 1)      0.993   1.000   0.007

strato unico equivalente: pesi [3.5, -1.0]
senza piega
  x=(1, 0)  due strati   3.50   strato unico   3.50
  x=(0, 1)  due strati  -1.00   strato unico  -1.00
  x=(1, 1)  due strati   2.50   strato unico   2.50
  x=(2, 1)  due strati   6.00   strato unico   6.00
con ReLU
  x=(1, 0)  due strati   3.50   strato unico   3.50
  x=(0, 1)  due strati   3.00   strato unico  -1.00
  x=(1, 1)  due strati   4.50   strato unico   2.50
  x=(2, 1)  due strati   6.00   strato unico   6.00
```

Domanda: con la ReLU, perché per (1, 0) e (2, 1) i due strati coincidono ancora con lo strato unico, e per gli altri due ingressi no?

<details><summary>Risposta</summary>

Il primo neurone di A calcola x₁ − 2·x₂. Per (1, 0) vale 1 e per (2, 1) vale 0: non è negativo, la ReLU non tocca niente, e la rete si comporta come se fosse lineare. Per (0, 1) e (1, 1) vale −2 e −1: la ReLU lo azzera, e il risultato si separa da quello lineare. La piega agisce solo dove il valore cade dalla parte «spenta»: è il «se» di cui parlava la lezione.
</details>

### Passo 2. Una porta nuova

Aggiungete al dizionario `porte` un quarto neurone, il NOR, vero solo quando nessun ingresso è acceso. Sostituite la riga del NAND con:

```python
         "NAND": ([-10, -10], 15),
         "NOR":  ([-10, -10], 5)}
```

Dovete ottenere, nella tabella delle porte, una quarta colonna: `0.993`, `0.007`, `0.007`, `0.000`. Domanda: che cosa distingue il NOR dal NAND?

<details><summary>Risposta</summary>

Solo la distorsione: 5 invece di 15. Con 15 servono due ingressi accesi per spegnere il neurone, con 5 ne basta uno. Pesi uguali, soglia diversa, regola logica diversa.
</details>

### Passo 3. Un AND prudente

Rimettete il dizionario com'era. Poi cambiate i pesi dell'AND in `([1, 1], -1.5)`. Dovete ottenere, nella colonna AND, `0.182`, `0.378`, `0.378`, `0.622`. Domanda: la regola è cambiata?

<details><summary>Risposta</summary>

La regola no: il valore più alto è ancora su (1, 1), e la soglia sta nello stesso punto, perché pesi e distorsione sono tutti divisi per dieci. È cambiata la nettezza: il neurone risponde «forse». Un neurone del genere, dentro una rete, passa allo strato successivo un'informazione graduata invece di un sì o un no.
</details>

### Passo 4. Lo XOR con tre neuroni

Rimettete i pesi dell'AND a `([10, 10], -15)`. In fondo al programma aggiungete:

```python
# 4. Due neuroni in fila: l'uscita di OR e NAND entra in un AND
print("\nXOR costruito con tre neuroni")
for x in [(0, 0), (0, 1), (1, 0), (1, 1)]:
    o = neurone(x, [10, 10], -5, sigmoide)       # OR
    n = neurone(x, [-10, -10], 15, sigmoide)     # NAND
    y = neurone((o, n), [10, 10], -15, sigmoide) # AND delle due uscite
    print(f"  x={x}  OR={o:.3f}  NAND={n:.3f}  ->  XOR={y:.3f}")
```

Dovete ottenere:

```
XOR costruito con tre neuroni
  x=(0, 0)  OR=0.007  NAND=1.000  ->  XOR=0.007
  x=(0, 1)  OR=0.993  NAND=0.993  ->  XOR=0.992
  x=(1, 0)  OR=0.993  NAND=0.993  ->  XOR=0.992
  x=(1, 1)  OR=1.000  NAND=0.007  ->  XOR=0.007
```

Domanda: rileggete la tabella della *h* nella lezione 2.1. Che cosa calcolano, in quei termini, i neuroni OR e NAND?

<details><summary>Risposta</summary>

L'OR dice «c'è almeno una delle due condizioni: o la *h*, o il valore di verbo». Il NAND dice «non ci sono entrambe». Il neurone finale chiede che siano vere tutte e due le affermazioni: almeno una condizione, ma non le due insieme. Sono due caratteristiche nuove, costruite dagli ingressi, nelle quali lo XOR diventa una semplice congiunzione.
</details>

### Passo 5. Il criterio M4 come neurone

Senza scrivere codice, trasformate il criterio M4 del protocollo in un neurone: due ingressi («D ≤ θ per N facciate», «nessun intervento sistematico»), due pesi, una distorsione, una piega. Poi chiedetevi: che cosa cambierebbe nel protocollo se la piega fosse una sigmoide con pesi piccoli invece di un gradino?

<details><summary>Che cosa osservare</summary>

Una soluzione è pesi 1 e 1, distorsione −1,5, piega a gradino: è l'AND. Con una sigmoide a pesi piccoli il criterio produrrebbe valori intermedi, «stabilizzata al 60%», e il protocollo dovrebbe allora dire che cosa fare di un 60%: una seconda soglia, cioè di nuovo un gradino. Le norme editoriali hanno bisogno di decisioni nette; le reti producono gradazioni. Tenetelo a mente quando, nel modulo 6, vedrete che ogni parola generata è scelta da una distribuzione di probabilità.
</details>
