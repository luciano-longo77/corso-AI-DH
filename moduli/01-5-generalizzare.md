# Lezione 1.5 · Generalizzare, non memorizzare

**Parte**: Modulo 1 · Imparare dai dati · lezione 5 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, un'ora · laboratorio, un'ora
**Percorsi**: P4, P3

## Dove eravamo rimasti

Abbiamo ormai tutto il meccanismo dell'apprendimento: un modello con delle manopole (lezione 1.1), una perdita che dice quanto si sbaglia (1.2), una discesa che gira le manopole per far scendere la perdita (1.3), e gli accorgimenti pratici per farlo bene: il passo, la scala, i lotti (1.4).

Ma c'è un sospetto che dovrebbe venirvi. In tutte le lezioni abbiamo misurato la perdita sulle stesse carte su cui il modello imparava. Il modello arrivava in fondo alla valle, perdita 1,537, e noi eravamo contenti. Ma a che cosa serve un modello che sa prevedere i minuti di carte che avete già validato? Quei minuti li conoscete. Vi serve per le carte *future*. Oggi vediamo che fra «andare bene sugli esempi» e «andare bene sui casi nuovi» c'è un abisso, e che tutta la serietà di una valutazione sta nel non confonderli.

## Livello 1 · Essenziale

### Lo studente che sa tutte le risposte

Pensate a uno studente che prepara un esame di paleografia. Il docente ha distribuito trenta esercizi di lettura, con le soluzioni. Lo studente non impara a leggere la mano: impara a memoria le trenta soluzioni. All'esame, se il docente ripropone uno dei trenta esercizi, prende trenta e lode. Se propone una carta nuova, non sa da dove cominciare.

Avete già capito il punto. Quello studente, sugli esercizi visti, è perfetto. Ma non ha imparato niente di ciò che gli esercizi dovevano insegnare. Ha **memorizzato**, non ha **generalizzato**.

Generalizzare vuol dire comportarsi bene su casi nuovi, mai visti, dello stesso tipo di quelli su cui si è imparato. È l'unico scopo vero dell'apprendimento automatico. Andare bene sugli esempi è solo un mezzo.

### Un modello che memorizza

Possiamo costruire esattamente lo studente che memorizza. Il laboratorio contiene un modello che chiamo «memoria»: davanti a una carta nuova, cerca nel registro la carta con il numero di righe più vicino e ne restituisce i minuti. Tutto qui. Non ha manopole, non ha teorie. Ha solo il registro.

Su una delle carte del registro questo modello è perfetto: trova sé stessa e restituisce i minuti esatti. Errore zero. Nessuna retta può fare meglio di zero. Se giudicassimo sugli esempi visti, la memoria vincerebbe sempre.

Ora prendiamo carte nuove, che il modello non ha mai visto, generate dalla stessa legge. Nel laboratorio la memoria fa un errore quadratico medio di 48,3 sulle carte nuove. La retta, che sugli esempi visti sbagliava di più (25,3), sulle nuove fa 17,0. Quasi tre volte meglio della memoria. Se aveste scelto guardando solo gli esempi visti, avreste scelto il modello sbagliato.

### Perché la memoria sbaglia sui casi nuovi

Il registro contiene due cose mescolate. C'è la **regola**: le carte più lunghe costano di più, circa due minuti a riga. E c'è il **rumore**: quella carta di 28 righe vi ha preso qualche minuto in più perché eravate stanchi, quella di 22 qualche minuto in meno perché la mano era chiara. Il rumore è vero, ma non si ripete: la prossima carta di 28 righe avrà il suo rumore, diverso.

La memoria impara tutto, la regola e il rumore insieme, senza distinguerli. E sulle carte nuove il rumore imparato è solo un errore in più. La retta invece, con le sue due sole manopole, *non può* imparare il rumore: non ha abbastanza libertà. È costretta a catturare solo la tendenza generale. La sua povertà la protegge.

Questo fenomeno si chiama **sovradattamento** (*overfitting*): il modello si adatta così bene agli esempi da imparare anche ciò che in essi è accidentale. L'opposto, un modello troppo povero per catturare persino la regola, come il modello costante della lezione 1.1, si chiama **sottoadattamento** (*underfitting*). Il buon modello sta in mezzo.

### Tre mucchi di dati

Come si fa allora a sapere se un modello generalizza? Si tengono da parte dei dati che il modello non vede durante l'addestramento, e si misura lì. In pratica, i dati si dividono in tre mucchi.

| mucchio | a che cosa serve | quando si guarda |
|---|---|---|
| **addestramento** (*training set*) | il modello ci impara i parametri | sempre, durante l'addestramento |
| **validazione** (*validation set*) | si scelgono gli iperparametri, si confrontano i modelli, si decide quando fermarsi | durante lo sviluppo, tutte le volte che serve |
| **test** (*test set*) | si misura la prestazione vera, una volta sola | alla fine, quando tutto è deciso |

Perché tre e non due? Perché anche scegliere fra modelli è una forma di apprendimento. Se provate venti versioni e tenete quella che va meglio sulla validazione, avete usato la validazione per scegliere: la sua misura, per la versione scelta, è ottimista. Serve un terzo mucchio, mai toccato, per sapere quanto vale davvero ciò che avete scelto.

Da qui la regola d'oro: **il test non si guarda durante lo sviluppo.** Se lo guardate e poi correggete, il test diventa un altro mucchio di sviluppo, e la vostra misura finale è gonfiata. Non perché siate disonesti, ma perché ogni scelta fatta guardando un dato lo consuma.

### Verifica

<details><summary>Perché il modello «memoria» ha errore zero sugli esempi visti ma non è un buon modello?</summary>

Perché ha imparato regola e rumore insieme: sui casi visti restituisce le risposte esatte, ma sui casi nuovi il rumore memorizzato diventa errore. Sulle carte nuove sbaglia quasi tre volte più della retta.
</details>

<details><summary>Che cosa sono sovradattamento e sottoadattamento?</summary>

Sovradattamento: il modello si adatta agli esempi al punto di imparare anche il loro rumore, e generalizza male. Sottoadattamento: il modello è troppo povero per catturare persino la regola.
</details>

<details><summary>Perché servono tre mucchi di dati e non due?</summary>

Perché scegliere fra modelli o iperparametri guardando la validazione è già una forma di adattamento: la misura sulla validazione del modello scelto è ottimista. Il test, non toccato, dà la misura vera.
</details>

### Riepilogo in cinque righe

1. Lo scopo dell'apprendimento è generalizzare: andare bene su casi nuovi, non sugli esempi visti.
2. Un modello che memorizza è perfetto sugli esempi e scadente sui casi nuovi.
3. Il sovradattamento è imparare anche il rumore; il sottoadattamento è non imparare nemmeno la regola.
4. Si misura la generalizzazione su dati tenuti da parte: validazione per scegliere, test per misurare.
5. Il test si guarda una volta sola, alla fine: ogni scelta fatta guardando un dato lo consuma.

## Livello 2 · Approfondito

### Fra memoria e media: la curva a U

La memoria pura e la retta sono due estremi. Esiste una famiglia di modelli che li collega, e ci permette di vedere il sovradattamento muoversi con continuità. Si chiama «k vicini» (*k-nearest neighbours*): per una carta nuova, si prendono le k carte del registro più vicine per numero di righe, e si restituisce la media dei loro minuti. Con k = 1 è la memoria pura. Con k uguale a tutto il registro, il modello restituisce sempre la media generale: è il modello costante, il più povero di tutti.

Il laboratorio prova vari k con trenta carte di addestramento e trecento di validazione. Ecco i risultati:

| k | errore su addestramento | errore su validazione |
|---|---|---|
| 1 | 0,0 | 55,3 |
| 2 | 18,6 | 44,0 |
| 5 | 27,8 | 41,7 |
| **8** | 28,8 | **40,5** |
| 12 | 46,5 | 48,7 |
| 20 | 241,7 | 161,0 |
| 30 | 816,7 | 562,9 |

Leggete le due colonne separatamente. L'errore su addestramento sale sempre: più k è grande, meno il modello aderisce agli esempi. L'errore su validazione invece prima scende e poi risale. È la famosa **curva a U**. A sinistra il modello è troppo libero e impara il rumore; a destra è troppo rigido e non vede la regola. Il minimo, qui k = 8, è il compromesso. Ma attenzione: anche il migliore dei k vicini (40,5) fa peggio della retta (35,0). Quando la regola vera è una retta, il modello con la forma giusta vince.

### Più dati, più libertà

Che cosa succede se le carte di addestramento diventano centocinquanta? Il laboratorio ve lo fa provare. La memoria pura non migliora affatto, anzi: 72,6. Il minimo della curva si sposta verso k più grandi, e il miglior k vicini scende a 35,9, quasi come la retta (35,4).

C'è una lezione generale. Con più dati si può permettere al modello più libertà, perché il rumore dei singoli esempi si compensa. È uno dei motivi per cui i modelli linguistici, con un numero enorme di parametri, generalizzano: sono addestrati su quantità di testo ancora più enormi. Ma la memoria pura resta memoria pura: più dati non le insegnano la regola, le danno solo più rumore da ricordare.

### Sbirciare il test, in numeri

Ora la regola d'oro, messa alla prova. Il laboratorio simula una situazione che conoscete: avete venti varianti di un prompt, e volete scegliere la migliore misurandole su un'unità di 36 righe. Il trucco della simulazione è che le venti varianti sono *tutte ugualmente buone*: ciascuna legge giusta una riga con probabilità 0,80. Nessuna è migliore delle altre.

Le misurate. I punteggi vanno da 26 a 31 righe giuste su 36. Scegliete la migliore: 31 su 36, cioè 86%. Sembra un progresso netto rispetto all'80%. Poi la misurate su un'unità nuova: 25 su 36. E su mille unità nuove: 80,0%, esattamente il valore vero.

Che cosa è successo? Nessuna variante era migliore. Avete scelto quella che, *per caso*, era andata meglio su quell'unità. Il suo 86% era vero come misura, ma era fortuna, e la fortuna non si ripete. Con cento varianti invece di venti, il laboratorio vi mostra che la migliore arriva a 35 su 36: 97%. Più varianti provate sullo stesso dato, più la vincitrice sembra brava, e più la sua misura è falsa.

### Nel vostro lavoro: le unità 1-6 sono dati di sviluppo

Applichiamo tutto questo al vostro protocollo, con i fatti delle [note editoriali](REPO:data/trascrizioni/A31_note-editoriali.md). Le correzioni emerse dalle prime quattro unità hanno prodotto il Prompt A v1.5 e il Prompt B v2.2, in vigore dall'unità 5. Le unità 5 e 6 hanno poi prodotto la v2.3 del Prompt B, che scrive in N8 il criterio e aggiunge la regola sul richiamo che ripete una parola intera.

Rispetto al Prompt B v2.3, quindi, tutte e sei le unità del lotto 1 sono **dati di sviluppo**: hanno contribuito a scriverlo. Nessuna è un test. Se misuraste la qualità della v2.3 rieseguendola sulle unità 5 e 6, trovereste quasi certamente un buon risultato, ma sarebbe come interrogare lo studente sugli esercizi di cui ha le soluzioni.

Un test onesto è la prossima unità, cc. 5v-6r, con tre condizioni: il prompt congelato prima di cominciare, le metriche dichiarate prima, e ogni correzione suggerita dall'unità applicata solo dalla successiva, che diventa il nuovo test. Il vostro protocollo applica già questa logica alle soglie: θ, N e K sono dichiarati a priori proprio perché, dice il PARAMETRI, una soglia ritagliata sui risultati non misura più nulla.

E c'è un'osservazione delle note che si legge benissimo con il laboratorio di oggi: nessuna graduatoria di stabilità regge da un'unità all'altra. All'unità 5 Gemini era più stabile di Claude, all'unità 6 il contrario. Un'unità di 36 righe è un campione piccolo, e su un campione piccolo la fortuna pesa. È la stessa ragione per cui la vincitrice delle venti varianti sembrava brava.

### Verifica

<details><summary>Nella curva dei k vicini, perché l'errore su addestramento sale sempre mentre quello su validazione scende e poi risale?</summary>

Perché aumentando k il modello aderisce sempre meno agli esempi (errore di addestramento in salita), ma fino a un certo punto smette di imparare il rumore (validazione in discesa); oltre, diventa troppo rigido e perde la regola (validazione in risalita).
</details>

<details><summary>Nella simulazione, perché la variante scelta sembra valere l'86% se vale l'80%?</summary>

Perché è stata scelta proprio in quanto era andata meglio su quell'unità: fra venti misure rumorose si prende la più fortunata. La sua misura è ottimista; su dati nuovi torna al valore vero.
</details>

<details><summary>Perché le unità 5 e 6 non possono servire da test per il Prompt B v2.3?</summary>

Perché la v2.3 è stata scritta correggendo proprio gli errori emersi su quelle unità: sono dati di sviluppo. Misurarla lì darebbe un risultato gonfiato.
</details>

## Livello 3 · Esperto

### Distorsione e varianza

L'errore atteso di un modello su un caso nuovo si scompone, per la perdita quadratica, in tre parti:

errore atteso = distorsione² + varianza + rumore

La **distorsione** (*bias*) è quanto il modello medio, addestrato su tanti registri diversi, si discosta dalla regola vera: alta per i modelli troppo rigidi. La **varianza** è quanto il modello cambia da un registro all'altro: alta per i modelli troppo liberi, che inseguono il rumore di ciascun registro. Il **rumore** è l'errore irriducibile, nei nostri dati la varianza 36 dei minuti attorno alla regola (deviazione standard 6). Nessun modello può scendere sotto 36: la retta con centocinquanta esempi, a 35,4, ci è arrivata, a meno della fluttuazione del campione di validazione. La memoria pura, per contro, tende a circa due volte il rumore, 72, perché restituisce un esempio rumoroso per prevedere un caso rumoroso: i due rumori si sommano. È ciò che il laboratorio misura con centocinquanta esempi, 72,6.

### Quando la curva a U non basta

Per decenni la curva a U è stata il quadro di riferimento. Poi le reti neurali l'hanno messo in crisi. Zhang e altri (2017) hanno mostrato che reti usate comunemente per la visione riescono a memorizzare perfettamente immagini con etichette assegnate *a caso*: hanno la capacità di imparare puro rumore, eppure, sulle etichette vere, generalizzano bene. La capacità da sola non spiega la generalizzazione. Belkin e altri (2019) hanno descritto la **doppia discesa** (*double descent*): oltre il punto in cui il modello ha abbastanza parametri da interpolare esattamente gli esempi, l'errore sui casi nuovi, invece di continuare a salire, può tornare a scendere. Le ragioni sono ancora oggetto di ricerca; una parte della risposta sembra stare nel fatto che la discesa del gradiente, fra le moltissime soluzioni che interpolano i dati, tende a trovarne di «semplici».

### Il test consumato

Il problema della simulazione non è accademico. Recht e altri (2019) hanno costruito un nuovo insieme di test per ImageNet, seguendo il più fedelmente possibile la procedura originale, e hanno trovato che i modelli perdono diversi punti di accuratezza rispetto al test storico, su cui la comunità aveva confrontato modelli per anni. Per i modelli linguistici il problema ha una forma ulteriore, la **contaminazione**: i test pubblici finiscono nei testi raccolti per l'addestramento, e il modello li ha visti. È lo studente che ha trovato le soluzioni dell'esame. Ne parliamo nel modulo 10. E i modelli linguistici memorizzano davvero: Carlini e altri (2021) hanno estratto da GPT-2 sequenze lunghe dei suoi dati di addestramento, incluse informazioni personali, semplicemente interrogandolo.

### Letture del livello 3

- Gareth James, Daniela Witten, Trevor Hastie, Robert Tibshirani, *An Introduction to Statistical Learning*, Springer, sezione 2.2 sul compromesso fra distorsione e varianza; libro liberamente scaricabile da statlearning.com.
- Chiyuan Zhang, Samy Bengio, Moritz Hardt, Benjamin Recht, Oriol Vinyals, *Understanding deep learning requires rethinking generalization*, ICLR 2017.
- Benjamin Recht, Rebecca Roelofs, Ludwig Schmidt, Vaishaal Shankar, *Do ImageNet Classifiers Generalize to ImageNet?*, ICML 2019.
- Nicholas Carlini e altri, *Extracting Training Data from Large Language Models*, USENIX Security 2021.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Google, *Machine Learning Crash Course*, modulo «Datasets, generalization, and overfitting» ([developers.google.com/machine-learning/crash-course](https://developers.google.com/machine-learning/crash-course)) | 40 min | la divisione in addestramento, validazione e test; le curve di perdita che divergono | dove, nelle loro curve, comincia il sovradattamento? |
| 2 | James e altri, *An Introduction to Statistical Learning*, sezione 2.2 | 60 min | la figura con le tre curve (flessibile, intermedia, rigida) | quale delle loro tre curve corrisponde a k = 1, k = 8, k = 30? |
| 3 | Goodfellow, Bengio, Courville, *Deep Learning*, sezioni 5.2 e 5.3 | 50 min | capacità, sovradattamento, insiemi di validazione | perché il libro dice che la validazione va presa dai dati di addestramento, non dal test? |
| 4 | Recht e altri, 2019, introduzione e figura 1 | 30 min | il confronto fra accuratezza sul test vecchio e sul nuovo | il calo colpisce tutti i modelli allo stesso modo, o cambia la loro graduatoria? |
| 5 | Nel repository: [note editoriali](REPO:data/trascrizioni/A31_note-editoriali.md), sezione «Provenienza e versioni», e [CHANGELOG](REPO:CHANGELOG.md) | 30 min | quali unità hanno prodotto quali versioni dei prompt | per ogni versione corrente, quali unità sono sviluppo e quale sarà il test? |

## Percorsi trasversali che passano da qui

- **Misurare e fidarsi** (moduli 1 → 10 → 12): la divisione fra sviluppo e test, e il divieto di sbirciare, sono il fondamento di ogni valutazione; il modulo 10 li applica ai modelli e agli agenti, e alla contaminazione dei test pubblici.
- **Costruire un agente per la trascrizione** (moduli 1 → 7 → 8 → 9): un agente si costruisce correggendo prompt e strumenti su casi di prova; senza un insieme di unità tenute da parte non si sa se le correzioni migliorano l'agente o lo adattano ai casi visti.

## Laboratorio 1.5 · Memoria, vicini e la variante fortunata

**Che cosa vi serve**: Python 3, nient'altro. **Tempo**: un'ora.

### Passo 1. Memoria contro retta

Copiate in `memoria.py` ed eseguite.

```python
# Sovradattamento: un modello che memorizza contro una retta.
import random
random.seed(7)
tutti = [(x, 2.0 * x + 5.0 + random.gauss(0, 6)) for x in range(10, 50)]
random.shuffle(tutti)
train, valid = tutti[:30], tutti[30:]

def mse(modello, dati):
    return sum((modello(x) - y) ** 2 for x, y in dati) / len(dati)

# Modello 1: memorizza. Per x restituisce la y dell'esempio di addestramento più vicino.
def memoria(x):
    return min(train, key=lambda p: abs(p[0] - x))[1]

# Modello 2: retta ai minimi quadrati (formula chiusa).
n = len(train)
mx = sum(x for x, _ in train) / n
my = sum(y for _, y in train) / n
w = sum((x - mx) * (y - my) for x, y in train) / sum((x - mx) ** 2 for x, _ in train)
b = my - w * mx
def retta(x):
    return w * x + b

for nome, m in [("memoria", memoria), ("retta", retta)]:
    print(f"{nome:8s} errore su addestramento {mse(m, train):7.1f}   su validazione {mse(m, valid):7.1f}")
```

Dovete ottenere:

```
memoria  errore su addestramento     0.0   su validazione    48.3
retta    errore su addestramento    25.3   su validazione    17.0
```

Domanda: i dati sono generati con un rumore di deviazione standard 6, quindi varianza 36. Come può la retta fare 17,0 sulla validazione, meno della metà del rumore?

<details><summary>Risposta</summary>

Perché la validazione ha solo dieci esempi, e su dieci esempi la misura fluttua molto: qui la fortuna ha messo nella validazione carte poco rumorose. È un avvertimento utile: una misura su pochi casi può essere molto lontana dal valore vero, in un verso o nell'altro. Il passo 2 usa trecento esempi di validazione.
</details>

### Passo 2. La curva a U dei k vicini

Copiate in `vicini.py` ed eseguite.

```python
# Tra memoria pura e media di tutto: il modello dei "k vicini".
# Dati COSTRUITI con la stessa legge del programma precedente (2 minuti a riga,
# 5 fissi, rumore), ma con 30 esempi di addestramento e 300 di validazione.
import random
random.seed(3)
def esempio():
    x = random.uniform(10, 50)
    return (x, 2.0 * x + 5.0 + random.gauss(0, 6))
valid = [esempio() for _ in range(300)]   # prima la validazione, poi l'addestramento
train = [esempio() for _ in range(30)]

def mse(modello, dati):
    return sum((modello(x) - y) ** 2 for x, y in dati) / len(dati)

def vicini(k):
    # restituisce la media delle y dei k esempi di addestramento più vicini a x
    def m(x):
        vic = sorted(train, key=lambda p: abs(p[0] - x))[:k]
        return sum(y for _, y in vic) / k
    return m

for k in [1, 2, 3, 5, 8, 12, 20, 30]:
    m = vicini(k)
    print(f"k={k:2d}  errore su addestramento {mse(m, train):6.1f}   su validazione {mse(m, valid):6.1f}")

# Per confronto, la retta ai minimi quadrati sugli stessi 30 esempi
n = len(train)
mx = sum(x for x, _ in train) / n
my = sum(y for _, y in train) / n
w = sum((x - mx) * (y - my) for x, y in train) / sum((x - mx) ** 2 for x, _ in train)
b = my - w * mx
print(f"retta  errore su addestramento {mse(lambda x: w * x + b, train):6.1f}   su validazione {mse(lambda x: w * x + b, valid):6.1f}")
```

Dovete ottenere:

```
k= 1  errore su addestramento    0.0   su validazione   55.3
k= 2  errore su addestramento   18.6   su validazione   44.0
k= 3  errore su addestramento   23.1   su validazione   43.8
k= 5  errore su addestramento   27.8   su validazione   41.7
k= 8  errore su addestramento   28.8   su validazione   40.5
k=12  errore su addestramento   46.5   su validazione   48.7
k=20  errore su addestramento  241.7   su validazione  161.0
k=30  errore su addestramento  816.7   su validazione  562.9
retta  errore su addestramento   24.2   su validazione   35.0
```

Domanda: quale k scegliereste, e su quale colonna vi basate?

<details><summary>Risposta</summary>

k = 8, guardando la colonna della validazione: è il minimo della curva a U. La colonna dell'addestramento sceglierebbe k = 1, la memoria pura, cioè il modello peggiore. Notate però che, avendo scelto k guardando la validazione, il 40,5 è un po' ottimista: per una misura onesta servirebbe un terzo mucchio, il test.
</details>

### Passo 3. Più esempi di addestramento

Sostituite `train = [esempio() for _ in range(30)]` con `train = [esempio() for _ in range(150)]`. La validazione resta la stessa, perché è generata prima. Eseguite. Dovete ottenere:

```
k= 1  errore su addestramento    0.0   su validazione   72.6
k= 2  errore su addestramento   16.9   su validazione   55.2
k= 3  errore su addestramento   23.6   su validazione   46.6
k= 5  errore su addestramento   29.7   su validazione   40.7
k= 8  errore su addestramento   33.4   su validazione   38.6
k=12  errore su addestramento   34.7   su validazione   36.9
k=20  errore su addestramento   36.3   su validazione   36.2
k=30  errore su addestramento   39.7   su validazione   35.9
retta  errore su addestramento   36.9   su validazione   35.4
```

Domanda: con più dati la memoria pura (k = 1) non migliora, mentre i k grandi sì. Perché?

<details><summary>Risposta</summary>

La memoria restituisce un singolo esempio rumoroso per prevedere un caso rumoroso: i due rumori si sommano, e il suo errore tende a circa il doppio del rumore (2 × 36 = 72), con qualunque quantità di dati. I k grandi fanno la media di molti esempi vicini, e con più dati i vicini sono più vicini e più numerosi: il rumore si compensa e la regola emerge.
</details>

### Passo 4. La variante fortunata

Copiate in `sbirciare.py` ed eseguite.

```python
# Sbirciare il test. Venti varianti di un prompt, tutte ugualmente buone:
# ciascuna legge giusta una riga con probabilità 0,80 (dato COSTRUITO).
# Le misuriamo su un'unità di 36 righe e teniamo la migliore.
import random
random.seed(11)
P_VERA, RIGHE, VARIANTI = 0.80, 36, 20

def misura():                      # righe giuste su un'unità di 36 righe
    return sum(random.random() < P_VERA for _ in range(RIGHE))

punteggi = [misura() for _ in range(VARIANTI)]
migliore = max(range(VARIANTI), key=lambda i: punteggi[i])
print("punteggi delle venti varianti:", punteggi)
print(f"variante scelta: n. {migliore + 1}, {punteggi[migliore]}/36 = {punteggi[migliore] / RIGHE:.0%}")
print(f"la stessa variante su un'unità nuova: {misura()}/36")
nuove = [misura() for _ in range(1000)]
print(f"media su mille unità nuove: {sum(nuove) / len(nuove) / RIGHE:.1%}")
```

Dovete ottenere:

```
punteggi delle venti varianti: [31, 27, 29, 27, 26, 30, 27, 30, 27, 26, 31, 26, 31, 26, 29, 27, 30, 31, 29, 31]
variante scelta: n. 1, 31/36 = 86%
la stessa variante su un'unità nuova: 25/36
media su mille unità nuove: 80.0%
```

Domanda: cinque varianti hanno ottenuto 31. Se doveste scrivere nel CHANGELOG che la variante 1 «migliora la lettura del 6%», che cosa direste in realtà?

<details><summary>Risposta</summary>

Che, fra venti varianti equivalenti misurate su 36 righe, una delle più fortunate ha ottenuto cinque righe giuste in più del valore atteso. Nessuna informazione sulla qualità della variante. Su un'unità sola, differenze di qualche riga sono compatibili con il puro caso.
</details>

### Passo 5. Cento varianti

Nella riga `P_VERA, RIGHE, VARIANTI = 0.80, 36, 20` sostituite 20 con 100. Eseguite. Le ultime tre righe devono essere:

```
variante scelta: n. 38, 35/36 = 97%
la stessa variante su un'unità nuova: 30/36
media su mille unità nuove: 79.9%
```

Domanda: provando più varianti, la vincitrice sembra ancora più brava. Che regola di lavoro ne ricavate per le prossime versioni dei prompt?

<details><summary>Risposta</summary>

Che più confronti si fanno sullo stesso dato, più la misura del vincitore è gonfiata. Regola: scegliere fra le versioni su unità di sviluppo, poi misurare la versione scelta, una volta sola, su un'unità mai usata, con il prompt congelato e le metriche dichiarate prima. E diffidare delle differenze piccole misurate su una sola unità.
</details>
