# Lezione 3.1 · Dal testo ai numeri: dove si taglia una riga

**Parte**: Modulo 3 · Rappresentare il linguaggio · lezione 1 di 6
**Durata**: livello 1, 30 minuti · livello 2, 35 minuti · livello 3, 45 minuti · laboratorio, 45 minuti
**Percorsi**: P2, P6

## Dove eravamo rimasti

Nel modulo 2 abbiamo aperto una rete neurale e ci abbiamo trovato dentro una cosa sola: numeri. Numeri che entrano, numeri che vengono moltiplicati per altri numeri (i pesi), numeri che escono. E abbiamo visto che la rete impara aggiustando i pesi, un poco alla volta, con la retropropagazione.

Ma c'è una domanda che finora abbiamo lasciato in sospeso, ed è quella da cui dipende tutto il resto del corso. Voi non date numeri a un modello linguistico. Gli date una riga di un manoscritto: «il 3(z)o Vin». Come diventa numero, quella riga? Chi decide dove finisce un pezzo e comincia l'altro? E che cosa si perde nel passaggio?

Questo modulo risponde in sei lezioni. Oggi cominciamo dalla prima operazione, la più semplice in apparenza e la più gravida di conseguenze: tagliare il testo in unità.

## Livello 1 · Essenziale

### Una riga, tre modi di tagliarla

Prendete c. 1v di A 31, nella trascrizione diplomatica. Comincia così: «si chiamò Giulia, e fù alleuata nel tempo della sua fanciullezza». Supponete di doverla consegnare a una macchina che sa trattare soltanto numeri interi, uno dopo l'altro. Dovete prima decidere *che cosa* numerare.

La prima idea che viene a tutti è: le parole. `si` diventa un numero, `chiamò` un altro, `Giulia` un altro ancora. Si fa un elenco di tutte le parole conosciute, lo si chiama **vocabolario**, e ogni parola riceve come numero la sua posizione nell'elenco. È esattamente quello che fa un indice dei lemmi, o una concordanza.

La seconda idea è più radicale: le lettere. `s`, `i`, spazio, `c`, `h`, `i`, `a`, `m`, `ò`... Ogni carattere un numero. Il vocabolario diventa piccolissimo: le lettere dell'alfabeto, le maiuscole, qualche accento, la punteggiatura.

C'è poi una terza strada, che vi sembrerà strana all'inizio ma che è quella scelta da tutti i modelli che usate: tagliare in pezzi *intermedi*. Né parole intere né lettere singole, ma frammenti di parola, che in inglese si chiamano *subword*, sottoparole. Le parole frequenti restano intere, le parole rare si spezzano in pezzi più piccoli.

Ognuno di questi pezzi, qualunque sia la strada scelta, si chiama **token**. È una parola che sentirete in ogni lezione da qui alla fine del corso, quindi fissiamola bene: un token è l'unità minima che il modello legge e scrive. Non è la parola, non è la lettera: è il pezzo che il modello ha deciso di trattare come un tutto.

### Perché non le parole?

Le parole hanno un vantaggio evidente: hanno un significato. Ma pensate a che cosa succede con un testo come il vostro.

In c. 1v la stessa sequenza di suoni compare come `fù`. Altrove nel testimone compare `fu` senza accento. Per una macchina che numera le parole, `fù` e `fu` sono due voci diverse del vocabolario, senza alcun legame fra loro. Lo stesso vale per `hauea` e `havea`, per `Giesù` e `Gesù`, per `Concettione` e `Concezione`. E poi le forme flesse: `chiamò`, `chiamarono`, `chiamato`, `chiamaua`. Ogni forma, ogni grafia, ogni maiuscola è una voce in più.

Nel laboratorio di oggi facciamo una prova piccola ma eloquente. Costruiamo un vocabolario di parole a partire da c. 1v: sono 82 parole, 66 forme diverse. Poi passiamo a c. 2r e chiediamo: quante parole di questa carta conosciamo già? Su 48 parole, 37 non sono nel vocabolario. Più di tre quarti. E non sono parole esotiche: sono `il`, `li`, `tre`, `primi`, `Stefano`.

Certo, con un vocabolario costruito su milioni di pagine la proporzione sarebbe molto più bassa. Ma il problema non sparisce mai del tutto: ci sarà sempre una forma mai vista. Un nome proprio raro, un refuso, una grafia dialettale, un'abbreviazione come `2(ond)o`. Che cosa fa la macchina davanti a una parola che non ha nel vocabolario? Nella soluzione «a parole» non ha scelta: la sostituisce con un segnaposto, «parola sconosciuta». Per un filologo è il peggio che possa capitare: la forma rara, cioè proprio quella che vi interessa, diventa un buco.

### Perché non le lettere?

Allora le lettere. Il problema delle parole sconosciute sparisce: qualunque parola, anche mai vista, è fatta di lettere conosciute. Nel laboratorio il vocabolario di caratteri di c. 1v ha 31 voci in tutto.

Ma guardate il prezzo. La stessa carta, che a parole era lunga 82 unità, a caratteri è lunga 477. Quasi sei volte tanto. E questo ha due conseguenze.

La prima è di costo. Un modello lavora su sequenze, e come vedremo nel modulo 4 il lavoro cresce molto in fretta con la lunghezza della sequenza. Sei volte più lungo vuol dire molto più di sei volte più lavoro.

La seconda è più sottile. Se il modello vede solo lettere, deve imparare da solo che `c`, `h`, `i`, `a`, `m`, `ò` insieme fanno una parola, e che quella parola significa qualcosa. È come chiedere a un lettore di capire un testo guardandolo una lettera alla volta attraverso un buco nella carta. Si può fare, ma è un lavoro enorme.

### Il compromesso: le sottoparole

Ecco perché si è arrivati alla terza strada. Le sottoparole prendono il meglio delle due:

- le parole molto frequenti, come `della`, `che`, `il`, restano intere, e quindi la sequenza resta corta;
- le parole rare si spezzano in pezzi conosciuti, e quindi non esiste mai una parola sconosciuta.

Un tokenizzatore a sottoparole, per esempio, potrebbe lasciare intero `della` e tagliare `alleuata` in qualcosa come `all` + `eu` + `ata`. Non sono sillabe, non sono morfemi: sono pezzi scelti con un criterio statistico che vedremo nella prossima lezione. Per ora vi basta l'idea: **il testo viene tagliato in pezzi la cui grandezza dipende da quanto sono frequenti.**

Lo strumento che fa questo taglio si chiama **tokenizzatore** (in inglese *tokenizer*). Ogni modello ha il suo. E qui c'è un fatto da tenere a mente per tutto il corso: il tokenizzatore viene costruito *prima* dell'addestramento del modello, e poi non cambia più. Il modello impara a leggere il mondo attraverso quei pezzi, e soltanto attraverso quelli.

### Dal pezzo al numero

Una volta tagliato il testo, ogni token riceve un numero: la sua posizione nel vocabolario. Nel laboratorio, con il vocabolario a parole di c. 1v ordinato alfabeticamente, `si` diventa 51, `chiamò` 13, `Giulia` 2, `e` 22, `fù` 29.

Fermatevi un momento su questi numeri, perché qui c'è un equivoco che fanno quasi tutti. Il numero di un token è soltanto un **indice**, come la segnatura di un volume in biblioteca. Il volume con segnatura 51 non è «più grande» o «più importante» del volume con segnatura 13, e non è «più simile» al 50 che al 2. È solo un modo di ritrovarlo sullo scaffale. Allo stesso modo, il token 29 (`fù`) non ha niente in comune con il token 28 o 30.

Allora dove sta il significato? Non nel numero. Il numero serve a una cosa sola: andare a prendere, in una grande tabella dentro il modello, una riga di numeri che rappresentano quel token. Quella riga si chiama **embedding**, ed è l'argomento delle lezioni 3.4, 3.5 e 3.6. Per adesso tenete la catena:

**testo → tokenizzatore → token → numero (indice) → riga della tabella (embedding) → rete neurale.**

### Verifica

<details><summary>Perché un vocabolario di parole intere è un problema per un testo come A 31?</summary>

Perché ogni variante grafica, ogni accento, ogni forma flessa e ogni abbreviazione diventa una voce a sé, e qualunque forma non vista in addestramento diventa una «parola sconosciuta». Le forme rare, che sono proprio quelle che interessano a un editore, finirebbero sostituite da un segnaposto.
</details>

<details><summary>Che cosa si guadagna e che cosa si perde tagliando a caratteri?</summary>

Si guadagna un vocabolario minuscolo e l'assenza di parole sconosciute. Si perde in lunghezza: c. 1v passa da 82 parole a 477 caratteri, e il modello deve ricostruire da solo le parole a partire dalle lettere.
</details>

<details><summary>Il token numero 29 è più simile al 30 che al 2?</summary>

No. Il numero è solo un indice nel vocabolario, come una segnatura. La somiglianza fra token si misura sui loro embedding, non sui numeri.
</details>

### Riepilogo in cinque righe

1. Un modello linguistico riceve solo numeri: prima bisogna tagliare il testo in unità, i token.
2. Tagliare a parole crea vocabolari enormi e lascia fuori le forme mai viste.
3. Tagliare a caratteri non lascia fuori niente, ma rende le sequenze lunghissime.
4. I modelli che usate tagliano a sottoparole: intere le parole frequenti, a pezzi le rare.
5. Il numero di un token è solo un indice; il significato sta nella riga della tabella che quell'indice richiama.

## Livello 2 · Approfondito

### I numeri del laboratorio, uno per uno

Riprendiamo con più calma i dati che il programma del laboratorio vi darà.

| modo di tagliare | lunghezza di c. 1v | vocabolario |
|---|---|---|
| parole | 82 | 66 forme |
| caratteri | 477 | 31 caratteri |
| byte (UTF-8) | 487 | 256 valori possibili |

Le prime due righe le abbiamo commentate. La terza merita una spiegazione, perché è quella che si avvicina di più a come lavorano davvero i tokenizzatori moderni.

### Che cos'è un byte, e perché `fù` è più lungo di `fu`

Il computer non conserva lettere: conserva byte, cioè numeri da 0 a 255. Lo standard con cui oggi quasi tutti i testi sono scritti si chiama **UTF-8**, ed è un codice che traduce ogni carattere in uno o più byte. Le lettere dell'alfabeto latino senza segni occupano un byte. Le lettere accentate ne occupano due. Altri sistemi di scrittura ne occupano tre o quattro.

Il laboratorio ve lo mostra:

| parola | caratteri | byte |
|---|---|---|
| fu | 2 | 2: 102, 117 |
| fù | 2 | 3: 102, 195, 185 |
| dà | 2 | 3: 100, 195, 160 |
| Giesù | 5 | 6 |

Vedete che cosa succede? La `ù` non è un byte: è la coppia 195, 185. Ecco perché c. 1v, che ha 477 caratteri, occupa 487 byte: dieci caratteri accentati, dieci byte in più.

Perché i tokenizzatori moderni partono dai byte e non dalle lettere? Perché i byte possibili sono 256, sempre, qualunque lingua e qualunque simbolo. Un tokenizzatore che parte dai byte non incontrerà mai un carattere che non sa rappresentare: un segno paleografico raro, una lettera greca, un'emoji, tutto è una sequenza di byte. Nel laboratorio vedrete che c. 2r contiene sei caratteri mai visti in c. 1v: le parentesi tonde, la cifra 4, le maiuscole `P`, `R`, `S`. Un vocabolario di caratteri costruito su c. 1v sarebbe già in difficoltà. Uno di byte no.

### Il vocabolario è chiuso

Tornate per un momento alla frase del livello 1: il tokenizzatore viene costruito prima dell'addestramento e poi non cambia più. Che cosa vuol dire in pratica?

Vuol dire che il vocabolario di un modello è un elenco **chiuso**, di dimensione fissa. Nei modelli descritti pubblicamente va in genere da qualche decina di migliaia a qualche centinaio di migliaia di voci. Per fare un esempio documentato, il tokenizzatore di GPT-2 (2019) aveva 50.257 voci. Qualunque testo, in qualunque lingua, deve essere espresso con quelle voci e solo con quelle.

Ne segue una cosa importante per voi. Quando un fornitore aggiorna il modello, a volte cambia anche il tokenizzatore. Lo stesso testo può allora essere tagliato in modo diverso, e costare un numero diverso di token. Per questo, quando registrate un dato di costo o di lunghezza, dovete annotare anche quale modello lo ha prodotto: il numero vale solo per quel tokenizzatore.

### Nel vostro lavoro: le unità del protocollo e le unità del modello

Il vostro protocollo ragiona per unità di due facciate, per righe, per carte. Sono unità materiali, che hanno senso per chi guarda il manoscritto. Il modello ragiona per token, che non hanno alcun rapporto con la pagina. Una riga di A 31 è per il modello una sequenza di qualche decina di token; il segno `/` che nella diplomatica marca il cambio di riga è anch'esso un token, o un pezzo di token.

Questa differenza ha un effetto che conoscete già. Pensate alla convenzione della diplomatica per le parole spezzate: `Bene/detta` senza spazio, `nel / tempo` con lo spazio. Per voi è una distinzione chiara. Per il modello sono due sequenze di token diverse, e la differenza fra «c'è uno spazio» e «non c'è uno spazio» cambia il modo in cui il tokenizzatore taglia le parole vicine. Non c'è niente di misterioso, se il modello a volte sbaglia proprio lì: sta lavorando su pezzi che non coincidono con le vostre unità.

### Verifica

<details><summary>Perché c. 1v occupa 487 byte ma ha 477 caratteri?</summary>

Perché in UTF-8 le lettere accentate occupano due byte invece di uno. Nella carta ci sono dieci caratteri accentati (fra cui `ò`, `ù`, `à`), e ognuno aggiunge un byte.
</details>

<details><summary>Che vantaggio ha un tokenizzatore che parte dai byte invece che dai caratteri?</summary>

I byte possibili sono sempre 256: qualunque carattere, anche mai visto in addestramento, si può scrivere come sequenza di byte. Non esistono simboli irrappresentabili.
</details>

<details><summary>Perché, quando annotate quanti token costa una carta, dovete indicare il modello?</summary>

Perché ogni modello ha il suo tokenizzatore, con un vocabolario chiuso e proprio: lo stesso testo può essere tagliato in modo diverso e dare un numero diverso di token.
</details>

## Livello 3 · Esperto

### Normalizzazione e pre-tokenizzazione

Fra il testo grezzo e il taglio in sottoparole, i tokenizzatori reali fanno in genere due passaggi preliminari, che vale la pena conoscere perché toccano proprio le grafie che vi interessano.

Il primo è la **normalizzazione Unicode**. La stessa lettera accentata può essere scritta in due modi: come carattere unico (`ù`, il punto di codice U+00F9) oppure come lettera più accento combinante (`u` seguita da U+0300). A schermo sono identiche, in byte no. Lo standard Unicode definisce forme normali, chiamate NFC e NFD, che riconducono l'una all'altra. Alcuni tokenizzatori normalizzano, altri no. Per chi codifica testi antichi questo è un punto pratico: se nel vostro file `fù` compare in due codifiche diverse, il modello potrebbe ricevere due sequenze di byte diverse per la stessa forma.

Il secondo è la **pre-tokenizzazione**: prima di applicare le sottoparole, il testo viene diviso in blocchi grossolani, di solito con un'espressione regolare che separa parole, numeri, punteggiatura e spazi. Nei tokenizzatori della famiglia GPT lo spazio che precede una parola viene in genere attaccato alla parola stessa: ` della` con lo spazio davanti e `della` a inizio riga possono essere token diversi. Le sottoparole non attraversano mai il confine fra due blocchi.

### Tre famiglie di algoritmi

Le sottoparole si ottengono con algoritmi diversi, che nei modelli in uso appartengono a tre famiglie.

- **BPE** (*byte pair encoding*): parte dalle unità minime e fonde le coppie più frequenti. È l'oggetto della prossima lezione. Introdotto per i modelli linguistici da Sennrich, Haddow e Birch nel 2016; nella variante a byte è usato dai modelli GPT a partire da GPT-2.
- **WordPiece**: simile al BPE, ma sceglie le fusioni con un criterio di verosimiglianza invece che di semplice frequenza. È il tokenizzatore di BERT.
- **Unigram** (Kudo, 2018): procede al contrario. Parte da un vocabolario molto grande e toglie via via le voci meno utili secondo un modello probabilistico; per ogni parola può considerare più segmentazioni possibili. È disponibile nella libreria SentencePiece (Kudo e Richardson, 2018), che lavora direttamente sul testo grezzo, spazi compresi, senza pre-tokenizzazione.

Dei tokenizzatori dei modelli commerciali più recenti si sa, pubblicamente, poco: alcuni fornitori li pubblicano, altri no. Le conseguenze che vedremo nelle lezioni 3.2 e 3.3 valgono per tutte e tre le famiglie, perché dipendono da un fatto comune: il vocabolario riflette le frequenze del corpus su cui è stato costruito.

### La lunghezza come vincolo di progetto

Il compromesso fra parole e caratteri si può dire in termini quantitativi. Chiamate V la dimensione del vocabolario e n la lunghezza media della sequenza per un dato testo. Aumentare V accorcia n, ma ingrandisce due tabelle del modello, quella degli embedding all'ingresso e quella di uscita, entrambe con V righe; e rende più rari, nei dati di addestramento, molti token del vocabolario, che quindi vengono imparati peggio. Diminuire V allunga n, e il costo dell'attenzione cresce con n². I progettisti scelgono V cercando un equilibrio fra questi effetti, ed è per questo che i vocabolari dei modelli più recenti tendono a essere più grandi di quelli dei primi modelli: servono meglio molte lingue senza allungare troppo le sequenze.

### Letture del livello 3

- Sennrich, Haddow e Birch, *Neural Machine Translation of Rare Words with Subword Units*, ACL 2016: il problema delle parole rare e la soluzione a sottoparole.
- Kudo e Richardson, *SentencePiece: A simple and language independent subword tokenizer and detokenizer for Neural Text Processing*, 2018.
- Radford e altri, *Language Models are Unsupervised Multitask Learners*, 2019 (il rapporto tecnico di GPT-2), sezione 2.2 sul BPE a livello di byte.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Jurafsky e Martin, *Speech and Language Processing*, 3ª ed. in bozza, capitolo 2 ([web.stanford.edu/~jurafsky/slp3](https://web.stanford.edu/~jurafsky/slp3/)), sezioni su parole e tokenizzazione | 45 min | la distinzione fra *type* (forma) e *token* (occorrenza) | quante *type* e quanti *token* ha c. 1v secondo il laboratorio? |
| 2 | Andrej Karpathy, *Let's build the GPT Tokenizer* (YouTube, 2024), prima mezz'ora | 30 min | il passaggio da caratteri Unicode a byte UTF-8 | perché Karpathy non usa direttamente i punti di codice Unicode come vocabolario? |
| 3 | Hugging Face, *LLM Course*, capitolo 6 sui tokenizzatori, sezioni su normalizzazione e pre-tokenizzazione | 40 min | gli esempi di pre-tokenizzazione di BERT e di GPT-2 a confronto | che fine fa lo spazio davanti a una parola nei due casi? |
| 4 | Lo strumento online di conteggio dei token di un fornitore (per esempio la pagina *Tokenizer* di OpenAI) | 15 min | come viene tagliata una riga di A 31 | `fù` e `fu` sono tagliati allo stesso modo? |
| 5 | Radford e altri, 2019, sezione 2.2 | 20 min | la motivazione del BPE a byte | quale problema dei vocabolari a caratteri Unicode risolve? |

## Percorsi trasversali che passano da qui

- **Dal manoscritto al modello** (moduli 3, 4, 6): è il primo anello della catena. Prima di parlare di vettori, di attenzione e di generazione bisogna sapere che il modello non vede né righe né parole, ma token.
- **L'AI in un progetto di ricerca** (moduli 3, 8, 11, 12): il token è l'unità con cui si paga un modello e si misura la sua memoria. Ogni stima di costo per l'edizione di A 31 parte da qui.

## Laboratorio 3.1 · Tre modi di tagliare una carta

**Che cosa vi serve**: Python 3, nient'altro. **Tempo**: 45 minuti.

### Passo 1. Eseguite il programma

Copiate il programma in un file `unita.py` ed eseguitelo con `python3 unita.py`. Il brano è c. 1v della [diplomatica](REPO:data/trascrizioni/A31_diplomatica.md), senza i segni di riga; il secondo brano è l'inizio di c. 2r.

```python
# Tre modi di tagliare lo stesso testo: parole, caratteri, byte.
# Il brano è c. 1v di A 31 nella trascrizione diplomatica, senza i segni di riga.
from collections import Counter

c1v = ("si chiamò Giulia, e fù alleuata nel tempo della sua fanciullezza con gran cura "
       "del timor di Dio, e si uedeua sin dà quella tenera età La buona riuscita, che hauea "
       "dà fare, perche fù sempre notata in Lei una grauità senile, et un senno, che "
       "s'auanzaua sopra L'ordinario di quell'età fuggiua i giuochi, et altri trattenimenti "
       "puerili, e spesso La trouauano ritirata in qualche cantone della Casa, che faceua "
       "oratione, ò uero occupata in fare altaretti, ò altre cose di deuotione.")
c2r = ("cenzo, et il 4(t)o Stefano. li tre primi entrarono nella Compagnia di Gesù. doue "
       "uissero, e morirono con fama di molta Santità, e dottrina, poiche Li dui primi furono "
       "buonissimi Predicatori, et il terzo fù dottissimo, di uita innocentissima, e nella "
       "sua Religione hebbe alcuni gouerni de principali.")

def parole(t):
    return t.replace(",", "").replace(".", "").split()

# 1. Parole intere: il vocabolario è l'elenco delle forme viste in c. 1v.
voc_parole = sorted(set(parole(c1v)))
print("PAROLE   lunghezza sequenza:", len(parole(c1v)), "  vocabolario:", len(voc_parole))

# 2. Caratteri.
voc_car = sorted(set(c1v))
print("CARATTERI lunghezza sequenza:", len(c1v), "  vocabolario:", len(voc_car))

# 3. Byte (UTF-8): il vocabolario possibile è sempre di 256 valori.
b = c1v.encode("utf-8")
print("BYTE     lunghezza sequenza:", len(b), "  vocabolario possibile: 256")

# Ogni unità riceve un numero: la sua posizione nel vocabolario.
indice = {w: i for i, w in enumerate(voc_parole)}
print("\nprime parole come numeri:", [(w, indice[w]) for w in parole(c1v)[:6]])

# Che cosa succede su una carta nuova? Parole di c. 2r mai viste in c. 1v.
nuove = [w for w in parole(c2r) if w not in indice]
print(f"\nc. 2r: {len(parole(c2r))} parole, {len(nuove)} sconosciute al vocabolario di c. 1v")
print("esempi:", nuove[:8])
car_nuovi = sorted(set(c2r) - set(voc_car))
print("caratteri di c. 2r mai visti in c. 1v:", car_nuovi)

# Le lettere accentate occupano più di un byte.
for w in ["fu", "fù", "dà", "Giesù"]:
    print(f"{w:6s} caratteri {len(w)}  byte {len(w.encode('utf-8'))}  ->", list(w.encode("utf-8")))
```

Dovete ottenere esattamente questo:

```
PAROLE   lunghezza sequenza: 82   vocabolario: 66
CARATTERI lunghezza sequenza: 477   vocabolario: 31
BYTE     lunghezza sequenza: 487   vocabolario possibile: 256

prime parole come numeri: [('si', 51), ('chiamò', 13), ('Giulia', 2), ('e', 22), ('fù', 29), ('alleuata', 6)]

c. 2r: 48 parole, 37 sconosciute al vocabolario di c. 1v
esempi: ['cenzo', 'il', '4(t)o', 'Stefano', 'li', 'tre', 'primi', 'entrarono']
caratteri di c. 2r mai visti in c. 1v: ['(', ')', '4', 'P', 'R', 'S']
fu     caratteri 2  byte 2  -> [102, 117]
fù     caratteri 2  byte 3  -> [102, 195, 185]
dà     caratteri 2  byte 3  -> [100, 195, 160]
Giesù  caratteri 5  byte 6  -> [71, 105, 101, 115, 195, 185]
```

Domanda: perché `Giulia` ha il numero 2 e `si` il numero 51?

<details><summary>Risposta</summary>

Perché il vocabolario è ordinato alfabeticamente con `sorted`, e in Python le maiuscole vengono prima delle minuscole: `Casa`, `Dio`, `Giulia` stanno in testa. Il numero dipende solo dalla posizione nell'elenco, non dal significato: è la prova concreta che l'indice di un token non dice nulla sulla parola.
</details>

### Passo 2. Guardate le parole sconosciute

Nell'elenco degli esempi compare `cenzo`. Per un vocabolario a parole, `cenzo` è un oggetto sconosciuto, che non ha niente a che fare con `Vin` (che peraltro non c'è nemmeno, perché in c. 1v del programma la carta finisce prima). Domanda: in quale dei tre modi di tagliare `cenzo` non è mai un problema?

<details><summary>Risposta</summary>

A caratteri e a byte: `c`, `e`, `n`, `z`, `o` sono tutti già noti. Con le sottoparole, come vedremo, `cenzo` sarebbe spezzato in pezzi conosciuti, e il modello potrebbe poi riunirlo a `Vin` grazie all'attenzione (lezione 4.2).
</details>

### Passo 3. Un vocabolario più grande

Sostituite la riga `voc_parole = sorted(set(parole(c1v)))` con

```python
voc_parole = sorted(set(parole(c1v)) | set(parole(c2r)))
```

ed eseguite di nuovo. Ora il vocabolario contiene anche c. 2r: la prima riga deve dire `vocabolario: 100`, e la riga su c. 2r `48 parole, 0 sconosciute` (l'etichetta «di c. 1v» nel messaggio è rimasta quella vecchia: ignoratela). Notate anche che i numeri delle parole sono cambiati: `si` adesso è 81. Domanda: questo risolve il problema?

<details><summary>Risposta</summary>

No: lo sposta. Il vocabolario conosce c. 2r solo perché gliel'abbiamo data. Basterebbe passare a c. 2v per ritrovare forme nuove (`Vrbano`, `femine`, `Cappuccino`). Con un vocabolario a parole ci sarà sempre una carta successiva con parole mai viste: è esattamente la ragione per cui i modelli usano le sottoparole.
</details>

### Passo 4. Due codifiche della stessa lettera

Aggiungete in fondo al programma queste righe:

```python
import unicodedata
a = "fù"                                        # ù come carattere unico
b = unicodedata.normalize("NFD", a)             # u + accento combinante
print(a == b, len(a), len(b), list(a.encode("utf-8")), list(b.encode("utf-8")))
print(unicodedata.normalize("NFC", b) == a)
```

Dovete ottenere:

```
False 2 3 [102, 195, 185] [102, 117, 204, 128]
True
```

Domanda: perché per un editore di testi antichi questo dettaglio non è affatto pedante?

<details><summary>Risposta</summary>

Perché le due forme sono identiche a schermo ma diverse in memoria. Se in un file di trascrizione `fù` compare a volte in un modo e a volte nell'altro (succede facilmente copiando da fonti diverse), una ricerca, un conteggio o un tokenizzatore che non normalizza le tratteranno come due parole diverse. Prima di contare o di confrontare trascrizioni conviene normalizzare tutto in NFC.
</details>

### Passo 5. Contate da soli

Scegliete una carta della [interpretativa](REPO:data/trascrizioni/A31_interpretativa.md), per esempio c. 3v, incollatela al posto di `c1v` e rieseguite. Annotate le tre lunghezze (parole, caratteri, byte) e confrontatele con quelle di c. 1v diplomatica.

<details><summary>Che cosa osservare</summary>

Il testo interpretativo ha meno accenti grafici del diplomatico (cadono, per la classe N6 della [Nota al testo](REPO:docs/Nota_al_testo.md), `à` preposizione, `ò` congiunzione, `fù`), quindi la differenza fra caratteri e byte tende a ridursi. Tenete i numeri: nella lezione 3.3 faremo lo stesso confronto, ma in token.
</details>
