# Lezione 5.2 · Che cosa resta nei pesi: perplessità, frequenza e prior

**Parte**: Modulo 5 · Addestrare un LLM · lezione 2 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, 45 minuti · laboratorio, un'ora
**Percorsi**: P1, P2

## Dove eravamo rimasti

Nella lezione precedente abbiamo visto l'obiettivo del pre-addestramento: prevedere il token successivo, con una perdita, l'entropia incrociata, che punisce il modello quando dà poca probabilità al token vero. E abbiamo visto un risultato che sembra innocuo e invece pesa moltissimo: il modello che minimizza quella perdita riproduce le frequenze dei dati. Dopo «diede», se il corpus dice 95 volte *segno* e 2 volte `segne`, il modello dice 95% e 2%.

Oggi facciamo un passo avanti. Ci chiediamo che cosa resta, alla fine, dentro il modello: che cosa sa, come lo sa, e come possiamo misurarlo. La risposta passa per due parole che vi accompagneranno fino alla fine del corso. La prima è **perplessità**, il modo più semplice di misurare quanto un testo sorprende un modello. La seconda è **prior**, il bagaglio di attese con cui il modello arriva davanti a una pagina prima ancora di guardarla.

## Livello 1 · Essenziale

### Una misura della sorpresa

Partiamo da un dado. Se lanciate un dado onesto e dovete indovinare la faccia, siete indecisi fra sei possibilità ugualmente probabili. Ora immaginate un modello linguistico che, davanti a una certa posizione di un testo, sia indeciso come chi deve indovinare una faccia fra sei. Diremo che in quel punto la sua **perplessità** è 6.

La perplessità è proprio questo: **fra quante alternative equiprobabili il modello è indeciso, in media**. Perplessità 1 vuol dire certezza, e certezza giusta. Perplessità 2, indecisione fra due. Perplessità 50, il modello è smarrito come se dovesse pescare fra cinquanta token a caso.

Da dove viene questo numero? Dalla perdita della lezione 5.1. Se la perdita media su un testo è L, la perplessità è e elevato alla L. Con una perdita di 0,69 la perplessità è 2, perché 0,69 è il logaritmo di 2. Con una perdita di 3,9 è circa 50. È la stessa informazione della perdita, solo detta in un modo che si capisce al volo.

E qui c'è la cosa importante. La perplessità non è una proprietà del testo, e nemmeno del modello: **è una proprietà della coppia**. Lo stesso testo è prevedibile per un modello e sorprendente per un altro. Dipende da che cosa il modello ha letto.

### Un modello che ha letto solo A 31

Facciamo l'esperimento più piccolo possibile. Nel laboratorio di oggi c'è un modello linguistico minuscolo, un **modello a bigrammi di caratteri**: per ogni lettera conta quale lettera la segue, e così impara, per esempio, che dopo la *q* viene quasi sempre la *u*. Lo addestriamo su un solo brano, l'inizio della vita alle cc. 1r-1v di A 31, in minuscolo e senza barre: «nacque questa venerabil madre nella città di palermo...». Sono 352 caratteri in tutto.

Poi gli facciamo leggere tre frasi e misuriamo la perplessità. Ecco i risultati.

| frase | perplessità |
|---|---|
| già vista: «e fù di nobil sangue come anche la madre» | 6,79 |
| nuova, stesso testimone (c. 4r): «diede segne della futura santità che dio ci hauea di dare» | 12,05 |
| nuova, italiano moderno: «il modello calcola la probabilità del token successivo» | 18,55 |

Leggiamo insieme. La frase già vista è la meno sorprendente: ovvio, il modello l'ha imparata. La frase nuova di A 31 è più difficile, ma non tanto: ha `hauea` con la *u*, ha `fù`, ha i nessi che il modello ha già incontrato. La frase in italiano di oggi è la più sorprendente di tutte. Per questo modellino, che conosce soltanto la scrivente di A 31, **la lingua moderna è l'anomalia**.

### Il mondo alla rovescia

Adesso rovesciate l'esperimento nella vostra testa. Un modello linguistico vero ha letto migliaia di miliardi di token, quasi tutti di lingua contemporanea, e pochissimi di italiano del Cinquecento nella sua grafia originale. Per lui la situazione è esattamente speculare a quella del nostro modellino. `segne`, `hauea`, `Concettione`, `Colleggio` hanno una perplessità alta. *Segno*, *aveva*, *Concezione*, *Collegio*, bassa.

Nel laboratorio lo vedrete con i vostri occhi. Prendiamo una riga di c. 3r in due versioni, quella diplomatica, «hauea in quell'offitio sì grande attitudine e destrezza», e la stessa normalizzata, «aveva in quell'ufficio sì grande attitudine e destrezza». Il modello addestrato su A 31 trova più sorprendente la versione normalizzata. Basta sostituire il testo di addestramento con qualche riga di italiano moderno, e il verdetto si rovescia: ora è la diplomatica a sorprendere di più.

Ora unite questo fatto con quello della lezione 5.1. Un modello che genera testo sceglie, a ogni passo, fra le continuazioni che trova più probabili. Le forme che lo sorprendono sono, per definizione, quelle a cui dà poca probabilità. Ne segue una regola che vale la pena scrivere su un foglio e appendere sopra la scrivania: **ciò che è perplesso, il modello tende a correggerlo verso ciò che non lo è**.

### Lo zero proibito

Un dettaglio del laboratorio vi farà capire un principio generale. Il nostro modellino non ha mai visto, nel suo brano, alcune coppie di lettere che compaiono nelle frasi di prova. Che probabilità deve dar loro? Se dà zero, e poi la coppia compare, la perdita è infinita: ricordate, −ln 0 non esiste. Nel laboratorio toglierete la protezione e vedrete il programma fermarsi con un errore.

La protezione si chiama **lisciatura** (*smoothing*): si aggiunge a ogni conteggio un piccolo numero, così nessuna coppia ha probabilità esattamente zero. I modelli neurali non hanno bisogno di questo trucco, perché la softmax non dà mai zero a nessun token, ma il principio è lo stesso: **un modello deve riservare un po' di probabilità all'inatteso**. È questo margine che permette a un modello di scrivere `segne` quando glielo chiedete con decisione. Ed è anche la ragione per cui quel margine, se nessuno lo sollecita, resta quasi sempre inutilizzato.

### La conoscenza come sottoprodotto

C'è un'altra cosa che resta nei pesi, ed è più sorprendente. Per prevedere bene il token dopo «entrarono nella Compagnia di», il modello deve in qualche modo rappresentare che esiste una Compagnia di Gesù. Per prevedere la cifra dopo «nacque nel» in una biografia, deve aver memorizzato delle date. Nessuno gli ha insegnato la storia. L'ha imparata perché saperla aiuta a prevedere.

La conoscenza fattuale di un modello è dunque un **sottoprodotto della previsione**, e ne eredita i caratteri. È immagazzinata nei pesi in forma distribuita, non come un archivio di schede. Per i fatti frequenti è affidabile. Per i fatti rari è fragile, e spesso viene ricostruita per somiglianza con fatti più frequenti.

### Il prior

Mettiamo tutto insieme in una parola. Il **prior**, in italiano si direbbe «conoscenza a priori», è l'insieme delle attese che il modello porta con sé prima di guardare la vostra pagina: quali forme sono probabili, quali parole seguono quali, quali nomi esistono, quali fatti sono veri. È tutto ciò che il pre-addestramento ha lasciato nei pesi.

Quando il modello trascrive c. 4r, mette insieme due fonti: ciò che vede nell'immagine e ciò che si aspetta. Dove l'immagine è chiara, l'immagine vince. Dove è ambigua, sbiadita, abbreviata, o semplicemente inattesa, **vince il prior**. E il prior di un modello addestrato sul web parla italiano contemporaneo.

### Verifica

<details><summary>Che cosa significa che un modello ha perplessità 12 su una frase?</summary>

Che, in media, davanti a ogni posizione della frase è indeciso come se dovesse scegliere fra 12 alternative equiprobabili. È l'esponenziale della perdita media.
</details>

<details><summary>Perché lo stesso testo può avere perplessità bassa per un modello e alta per un altro?</summary>

Perché la perplessità misura la sorpresa del modello, e la sorpresa dipende da che cosa il modello ha letto. Il modellino addestrato su A 31 trova più sorprendente l'italiano moderno; un LLM addestrato sul web trova più sorprendente la grafia di A 31.
</details>

<details><summary>Che cos'è il prior di un modello, detto in una frase?</summary>

L'insieme delle attese, sulle forme, sulle parole e sui fatti, che il pre-addestramento ha lasciato nei pesi e che il modello porta davanti a ogni pagina prima ancora di guardarla.
</details>

### Riepilogo in cinque righe

1. La perplessità è e elevato alla perdita media: fra quante alternative il modello è indeciso.
2. Dipende dalla coppia testo e modello: la grafia di A 31 sorprende un modello che ha letto il web.
3. Ciò che sorprende il modello riceve poca probabilità, e tende a essere corretto verso ciò che non sorprende.
4. Ogni modello deve riservare un po' di probabilità all'inatteso, ma quel margine va sollecitato.
5. La conoscenza dei fatti è un sottoprodotto della previsione: solida per i fatti frequenti, ricostruita per somiglianza per quelli rari.

## Livello 2 · Approfondito

### Leggere i numeri del laboratorio

Il programma misura la perdita in bit per carattere, cioè con il logaritmo in base 2, e quindi la perplessità è 2 elevato alla perdita. Sulla frase già vista la perdita è 2,76 bit, e 2 alla 2,76 fa 6,79. L'alfabeto del modello ha 32 simboli: un modello che non sapesse nulla, e desse la stessa probabilità a tutti, avrebbe perplessità 32. Il nostro modellino, con soli 352 caratteri di addestramento, ha già ridotto l'incertezza da 32 a meno di 7 sul testo che conosce, e a circa 12 su un testo nuovo dello stesso testimone. Ha imparato qualcosa di reale sulla lingua della scrivente.

### Pochi dati, molta lisciatura

Il programma stampa anche che cosa si aspetta dopo la *q*: la *u*, ma solo al 40%. Come mai, se nel brano dopo la *q* viene sempre la *u*? Perché la *q* compare solo due volte, in «nacque» e in «questa», e la lisciatura aggiunge 0,1 a ognuno dei 32 simboli possibili: (2 + 0,1) / (2 + 3,2) = 0,40. Con così pochi dati, la prudenza pesa più dell'esperienza.

Nel laboratorio aggiungerete al brano la c. 2r, e la *u* dopo la *q* salirà al 50%. Ma guardate che cosa succede alle tre perplessità: quella della frase nuova di A 31 scende da 12,05 a 10,91, quella dell'italiano moderno da 18,55 a 15,14, e quella della frase già vista *sale*, da 6,79 a 7,42. Il modello ricorda un po' meno a memoria la singola frase e generalizza un po' meglio. È la tensione fra **memorizzare** e **generalizzare**, che attraversa tutto l'apprendimento automatico, e che nei modelli grandi non scompare: si sposta.

### Da dove vengono i dati

Se il prior viene dai dati, conviene sapere qualcosa sui dati. Nei modelli descritti pubblicamente, il grosso del pre-addestramento viene da pagine web raccolte in massa, a cui si aggiungono libri, articoli scientifici, codice, testi in molte lingue. Il testo grezzo del web però è pieno di rumore: menù, pubblicità, pagine duplicate, testo generato automaticamente. Per questo passa per una lunga catena di filtri: si estrae il testo dall'HTML, si identifica la lingua, si eliminano i duplicati, si scartano le pagine giudicate di bassa qualità, spesso con classificatori addestrati a riconoscere il testo «buono».

Pensate a che cosa significa per una pagina con `hauea` e `offitio`. Un filtro di qualità addestrato sull'italiano contemporaneo può scambiarla per testo guasto, pieno di errori di ortografia. Un filtro di lingua può esitare. E i testi di età moderna che sopravvivono ai filtri sono spesso edizioni moderne, normalizzate, o trascrizioni automatiche piene di errori. Non abbiamo dati pubblici precisi su quanto pesi ciascun fattore nei singoli modelli, ma la direzione è chiara: **la grafia originale dei testimoni antichi è una minoranza minuscola, e in parte filtrata, dei dati di addestramento**.

### La coda lunga

C'è uno studio che dovete conoscere. Nel 2023 Nikhil Kandpal e colleghi hanno misurato quanto bene diversi modelli rispondono a domande fattuali, e lo hanno messo in relazione con il numero di documenti dei dati di addestramento che parlano di quell'argomento. La relazione è netta: più documenti, più risposte giuste. Sui fatti che compaiono in pochi documenti l'accuratezza crolla, e cresce solo lentamente con le dimensioni del modello.

Il monastero di San Giovanni del Riglione, a Palermo, è un fatto della coda. Lo è la forma `segne` dopo «diede». Lo è il cognome di un gesuita che scrive un sommario latino. Sono esattamente i punti in cui il prior è debole e la ricostruzione per somiglianza è forte.

### Nel vostro lavoro: due meccanismi d'errore

Le [note editoriali](REPO:data/trascrizioni/A31_note-editoriali.md) distinguono, all'unità cc. 3v-4r, «due meccanismi d'errore distinti», ed è una distinzione che adesso potete spiegare con il prior.

Il primo è l'**oscillazione paleografica**. L'iniziale del toponimo del monastero cambia da una passata all'altra: le note parlano di una «sesta variante registrata». Qui l'immagine è ambigua e il prior è debole: il modello non sa quale nome aspettarsi, e la sua scelta oscilla. È un errore che si segnala da sé, perché le passate non concordano.

Il secondo è la **regolarizzazione verso il previsto**. `fù` per `fu` lo fanno tutte e quattro le passate; *segno* per `segne` lo fa Gemini due volte su due. Qui l'immagine è leggibile, ma il prior è fortissimo e punta da un'altra parte. Il modello non oscilla, perché non è incerto: completa con sicurezza la forma attesa. È un errore che nessun controllo di coerenza intercetta.

Il log della prima applicazione, nell'[Archive](REPO:Archive/data/csv/LOG_ERRORI.csv), registra un terzo caso, ancora diverso, all'evento `A-017`: Claude legge correttamente `Riglione` a c. 4r, ma porta nel testo l'identificazione del monastero come «Origlione». È la conoscenza fattuale che si sovrappone alla forma vergata. Il modello non ha letto male: ha saputo troppo.

### Verifica

<details><summary>Perché, aggiungendo la c. 2r all'addestramento, la perplessità della frase già vista sale?</summary>

Perché il modello ora distribuisce le sue probabilità su un brano più ampio: la frase già vista pesa meno nei conteggi e viene ricordata meno esattamente, mentre il modello diventa più bravo con il testo nuovo. È il passaggio da memorizzazione a generalizzazione.
</details>

<details><summary>Qual è la differenza fra oscillazione paleografica e regolarizzazione verso il previsto, in termini di prior?</summary>

Nell'oscillazione l'immagine è ambigua e il prior debole, quindi le passate divergono. Nella regolarizzazione l'immagine è leggibile ma il prior è forte e punta verso una forma diversa, quindi le passate convergono sull'errore.
</details>

<details><summary>Che cosa dice lo studio di Kandpal e colleghi sui fatti rari?</summary>

Che l'accuratezza di un modello su un fatto dipende fortemente da quanti documenti dei dati di addestramento ne parlano: sui fatti della coda lunga i modelli sbagliano molto di più, e il miglioramento con la scala è lento.
</details>

## Livello 3 · Esperto

### Definizione e proprietà

Su un testo di T token, la perplessità è

PPL = exp( −(1/T) · Σ_t ln p(x_t | x_<t) )

cioè l'inverso della media geometrica delle probabilità date ai token veri. Per una distribuzione uniforme su V simboli la perplessità è esattamente V; per un modello perfetto su un testo deterministico è 1. Poiché dipende dal tokenizzatore, la perplessità per token di modelli con vocabolari diversi non è confrontabile; si confrontano i bit per carattere o per byte, come nel laboratorio.

### Il canale rumoroso: prior e verosimiglianza

La lettura di un'immagine si può scrivere con la regola di Bayes. Sia I l'immagine e W una trascrizione candidata:

P(W | I) ∝ P(I | W) · P(W)

P(I | W), la **verosimiglianza**, dice quanto l'immagine è compatibile con quella trascrizione; P(W), il **prior**, quanto quella trascrizione è probabile come testo. È il modello del **canale rumoroso** (*noisy channel*), che risale a Shannon e che i sistemi di riconoscimento della scrittura usano da decenni, abbinando un modello ottico a un modello di lingua. Un modello multimodale non separa esplicitamente i due fattori, ma il suo comportamento si legge bene così. Quando la verosimiglianza è piatta, cioè quando l'immagine non distingue `segne` da *segno* con nettezza, decide P(W). E P(segno) supera P(segne) di ordini di grandezza.

C'è un'evidenza sperimentale diretta di questo effetto, fuori dalla paleografia. Thomas McCoy e colleghi, in *Embers of Autoregression* (2023), hanno mostrato che i modelli linguistici sono molto più accurati quando la risposta corretta è un testo ad alta probabilità che quando è un testo a bassa probabilità, a parità di compito. Per esempio, decifrano molto meglio un codice cifrato quando il testo in chiaro è una frase comune. È la firma del prior dentro compiti che in teoria dovrebbero essere deterministici.

### Memorizzazione, deduplicazione, ripetizione

I modelli memorizzano alla lettera parte dei loro dati, tanto più quanto più un testo è ripetuto. Lee e colleghi (2022) hanno mostrato che eliminare i duplicati dai dati riduce la memorizzazione letterale e migliora i modelli. Muennighoff e colleghi (2023) hanno studiato che cosa succede quando i dati scarseggiano: ripetere lo stesso testo per qualche epoca aiuta quasi quanto avere testo nuovo, ma il beneficio cala rapidamente con le ripetizioni. Per un testimone come A 31 la conseguenza è doppia: se fosse nei dati, comparirebbe poche volte, e quindi peserebbe poco; ma un testo che non sta nei dati non può nemmeno essere «ricordato», e la trascrizione deve venire tutta dalla lettura.

### Letture del livello 3

- Nikhil Kandpal e altri, *Large Language Models Struggle to Learn Long-Tail Knowledge*, ICML 2023.
- R. Thomas McCoy e altri, *Embers of Autoregression: Understanding Large Language Models Through the Problem They Are Trained to Solve*, 2023.
- Katherine Lee e altri, *Deduplicating Training Data Makes Language Models Better*, ACL 2022.
- Guilherme Penedo e altri, *The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale*, 2024: una descrizione pubblica e dettagliata della catena di filtri su dati web.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Daniel Jurafsky e James H. Martin, *Speech and Language Processing*, 3ª ed. in preparazione, [capitolo sui modelli a n-grammi](https://web.stanford.edu/~jurafsky/slp3/) | 60 min | la perplessità e la lisciatura additiva (*Laplace smoothing*) | la loro formula della perplessità coincide con quella del livello 3? |
| 2 | Andrej Karpathy, *The spelled-out intro to language modeling: building makemore* (YouTube, 2022), la parte sul modello a bigrammi | 45 min | la tabella dei conteggi e il «+1» che evita gli zeri | che cosa rappresenta, nella sua tabella, la riga della *q*? |
| 3 | Hugging Face, *FineWeb: decanting the web for the finest text data at scale* (articolo del blog, 2024) | 40 min | i filtri di qualità e di deduplicazione | quale filtro, secondo voi, rischia di più di scartare una trascrizione diplomatica? |
| 4 | Kandpal e altri, 2023, introduzione e prima figura | 30 min | la curva accuratezza contro numero di documenti | dove collochereste San Giovanni del Riglione su quella curva? |
| 5 | McCoy e altri, 2023, sezione sul cifrario a rotazione | 40 min | l'accuratezza che dipende dalla probabilità dell'uscita | quale esperimento analogo si potrebbe fare con le grafie di A 31? |

## Percorsi trasversali che passano da qui

- **Capire perché il modello regolarizza e allucina** (moduli 3 → 4 → 5 → 6 → 12): è la lezione in cui la regolarizzazione riceve il suo nome tecnico. Il prior è ciò che vince quando l'immagine non basta, e la conoscenza fattuale ricostruita per somiglianza è la radice di errori come quello registrato in `A-017`.
- **Dal manoscritto al modello** (moduli 3 → 4 → 5 → 6): dopo token, vettori e attenzione, qui si vede che cosa i numeri del modello contengono davvero. Nel modulo 6 il prior incontrerà l'immagine, e la formula del canale rumoroso diventerà concreta.

## Laboratorio 5.2 · Un modello che ha letto solo A 31

**Che cosa vi serve**: Python 3, nient'altro. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Copiate il programma in un file `bigrammi.py` ed eseguitelo con `python3 bigrammi.py`.

```python
# Un modello a bigrammi di caratteri: impara P(carattere successivo | carattere corrente)
# contando, in un brano di A 31 (c. 1r-1v, minuscolo, senza barre), e misura la perplessita'.
import math
from collections import Counter, defaultdict

addestramento = ("nacque questa venerabil madre nella città di palermo in giorno di vennerdì "
    "alli 13 di maggio festa di santa restituta l'anno 1534 suo padre si chiamò gio luigi riggio "
    "e fù di nobil sangue come anche la madre che si chiamaua giouanna d'afflitto nel battesimo "
    "si chiamò giulia e fù alleuata nel tempo della sua fanciullezza con gran cura del timor di dio")
prove = [("già visto", "e fù di nobil sangue come anche la madre"),
         ("nuovo, stesso testimone", "diede segne della futura santità che dio ci hauea di dare"),
         ("nuovo, italiano moderno", "il modello calcola la probabilità del token successivo")]

alfabeto = sorted(set(addestramento + "".join(t for _, t in prove)))
conteggi = defaultdict(Counter)
for a, b in zip(addestramento, addestramento[1:]):
    conteggi[a][b] += 1

def prob(a, b, alfa=0.1):
    # lisciatura additiva: nessuna coppia ha probabilita' zero
    c = conteggi[a]
    return (c[b] + alfa) / (sum(c.values()) + alfa * len(alfabeto))

def entropia_incrociata(testo):
    # media di -log2 P(carattere vero): bit per carattere
    coppie = list(zip(testo, testo[1:]))
    return sum(-math.log2(prob(a, b)) for a, b in coppie) / len(coppie)

print(f"caratteri di addestramento: {len(addestramento)}, alfabeto: {len(alfabeto)} simboli\n")
for nome, t in prove:
    h = entropia_incrociata(t)
    print(f"{nome:26s} entropia incrociata {h:.2f} bit/car  perplessità {2**h:5.2f}")

print()
for c in "qh":
    print(f"dopo '{c}' il modello si aspetta:",
          ", ".join(f"'{b}' {prob(c, b):.0%}" for b, _ in conteggi[c].most_common(3)))
```

Dovete ottenere esattamente questo:

```
caratteri di addestramento: 352, alfabeto: 32 simboli

già visto                  entropia incrociata 2.76 bit/car  perplessità  6.79
nuovo, stesso testimone    entropia incrociata 3.59 bit/car  perplessità 12.05
nuovo, italiano moderno    entropia incrociata 4.21 bit/car  perplessità 18.55

dopo 'q' il modello si aspetta: 'u' 40%
dopo 'h' il modello si aspetta: 'i' 38%, 'e' 26%
```

Domanda: dopo la *h* il modello si aspetta solo *i* ed *e*. Da quali parole del brano lo ha imparato, e che cosa farebbe davanti a `huomo` o `hebbe`?

<details><summary>Risposta</summary>

Da *che*, *chiamò*, *chiamaua*, *anche*, dove la *h* sta dopo la *c*. Nel brano non c'è nessuna *h* etimologica a inizio parola. Davanti a `huomo` la coppia *h*-*u* non è mai stata vista: riceve solo la piccola probabilità della lisciatura, e la perplessità in quel punto è alta. Il modello conosce la *h* come segno di *ch*, non come grafia latineggiante.
</details>

### Passo 2. Togliete la lisciatura

Nella definizione di `prob` cambiate `alfa=0.1` in `alfa=0`. Eseguite. Il programma stampa la prima riga, `già visto ... entropia incrociata 2.54 bit/car  perplessità  5.81`, e poi si ferma con `ValueError: math domain error`. Domanda: perché la frase già vista viene calcolata, e la seconda no? E perché la perplessità della prima è scesa?

<details><summary>Risposta</summary>

Tutte le coppie della frase già vista compaiono nel brano, quindi hanno probabilità positiva anche senza lisciatura; anzi, senza la quota riservata all'inatteso, le coppie viste ricevono più probabilità e la perplessità scende. La seconda frase contiene almeno una coppia mai vista: probabilità zero, e il logaritmo di zero non esiste. Un modello senza margine per l'inatteso è più sicuro di sé su ciò che conosce, e infinitamente sorpreso da tutto il resto.
</details>

### Passo 3. Più dati dello stesso testimone

Rimettete `alfa=0.1`. Allungate il testo di addestramento con l'inizio di c. 2r: sostituite l'ultima riga dell'assegnazione, quella che finisce con `di dio")`, con queste quattro righe (il `4(t)o` del manoscritto è sciolto in *quarto*):

```python
    "si chiamò giulia e fù alleuata nel tempo della sua fanciullezza con gran cura del timor di dio "
    "cenzo et il quarto stefano li tre primi entrarono nella compagnia di gesù doue uissero "
    "e morirono con fama di molta santità e dottrina poiche li dui primi furono buonissimi "
    "predicatori et il terzo fù dottissimo di uita innocentissima")
```

Il risultato deve essere:

```
caratteri di addestramento: 586, alfabeto: 32 simboli

già visto                  entropia incrociata 2.89 bit/car  perplessità  7.42
nuovo, stesso testimone    entropia incrociata 3.45 bit/car  perplessità 10.91
nuovo, italiano moderno    entropia incrociata 3.92 bit/car  perplessità 15.14

dopo 'q' il modello si aspetta: 'u' 50%
dopo 'h' il modello si aspetta: 'i' 34%, 'e' 34%
```

Domanda: anche la perplessità dell'italiano moderno è scesa. Il modello è diventato «più moderno»?

<details><summary>Risposta</summary>

No. Ha imparato di più sull'italiano in generale: più coppie di lettere comuni, più parole frequenti, conteggi meno dominati dalla lisciatura. Ma il vantaggio maggiore va al testo dello stesso testimone. In proporzione, il divario fra A 31 e l'italiano moderno resta. È lo stesso principio per cui, nei modelli veri, aggiungere testi di un dominio specifico aiuta soprattutto su quel dominio.
</details>

### Passo 4. La stessa riga in due grafie

Togliete le righe aggiunte al passo 3, tornando al brano originale. Aggiungete due frasi in fondo alla lista `prove`, sostituendo la parentesi quadra finale:

```python
         ("nuovo, italiano moderno", "il modello calcola la probabilità del token successivo"),
         ("c. 3r, diplomatica", "hauea in quell'offitio sì grande attitudine e destrezza"),
         ("c. 3r, normalizzata", "aveva in quell'ufficio sì grande attitudine e destrezza")]
```

Le due nuove righe dell'output devono essere:

```
c. 3r, diplomatica         entropia incrociata 3.73 bit/car  perplessità 13.31
c. 3r, normalizzata        entropia incrociata 3.85 bit/car  perplessità 14.39
```

Domanda: la differenza è piccola. Perché, secondo voi, non è più grande?

<details><summary>Risposta</summary>

Perché le due righe sono quasi identiche: cambiano solo *hauea/aveva* e *offitio/ufficio*, e il resto pesa allo stesso modo. E perché un modello a bigrammi vede una sola lettera indietro: non riconosce `hauea` come parola, solo coppie come *h*-*a*, *a*-*u*, *u*-*e*. Un modello che vede contesti più lunghi distinguerebbe le due grafie molto più nettamente.
</details>

### Passo 5. Rovesciate il mondo

Ora sostituite l'intero testo di addestramento con un brano di italiano moderno, costruito per l'esempio. Al posto dell'assegnazione `addestramento = (...)` scrivete:

```python
addestramento = ("nacque in questa città il figlio del medico che aveva studiato a palermo "
    "e diede segno di grande talento fin dai primi anni della sua infanzia quando giocava "
    "con i compagni della scuola e mostrava una memoria che i maestri lodavano spesso "
    "davanti a tutti e la madre ne era fiera")
```

Le ultime due righe di prova devono diventare:

```
c. 3r, diplomatica         entropia incrociata 3.64 bit/car  perplessità 12.46
c. 3r, normalizzata        entropia incrociata 3.39 bit/car  perplessità 10.46
```

Domanda: che cosa è successo, e che cosa ne segue per un LLM che trascrive c. 3r?

<details><summary>Risposta</summary>

Il verdetto si è rovesciato: per il modello addestrato su A 31 era più sorprendente la versione normalizzata, per quello addestrato su italiano moderno è più sorprendente la diplomatica. Un LLM vero è nella situazione del secondo modello, con un'esperienza miliardi di volte più grande. Quando l'immagine lascia spazio, la sua attesa spinge `hauea` verso *aveva* e `offitio` verso *ufficio*. È la ragione per cui il Prompt A deve dire esplicitamente di conservare la *h* etimologica e i nessi latineggianti.
</details>
