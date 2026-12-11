# Lezione 10.3 · Stabilità non è accuratezza

**Parte**: Modulo 10 · Valutare modelli e agenti · lezione 3 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, 45 minuti · laboratorio, un'ora
**Percorsi**: P1, P4

## Dove eravamo rimasti

Nella lezione precedente abbiamo costruito la metrica: la distanza di modifica, il CER e il WER, e accanto a loro la tassonomia degli errori. Abbiamo visto che due errori con lo stesso CER, `Biata` per `Riata` e `segno` per `segne`, hanno meccanismi opposti: il primo è un'oscillazione, il secondo una regolarizzazione sicura.

Oggi prendiamo sul serio quella differenza, perché porta a uno dei risultati più importanti di tutto il corso per chi valuta modelli. Lo dico subito, e poi lo dimostriamo con i vostri dati: **che un modello ripeta la stessa risposta non dice niente sul fatto che sia giusta.** La ripetizione misura una cosa; la correttezza è un'altra cosa. Confonderle è l'errore più comune, e più costoso, nella valutazione dei modelli.

## Livello 1 · Essenziale

### La bilancia del mercato

Cominciamo lontano dai modelli. Avete una bilancia da cucina e un pacco di farina da un chilo esatto. Lo pesate cinque volte. La bilancia dice: 1.080, 1.080, 1.080, 1.080, 1.080 grammi.

È una buona bilancia? Da un certo punto di vista sì: è perfettamente **stabile**, ripete sempre lo stesso valore. Ma sbaglia sempre di ottanta grammi. È stabilmente sbagliata. Se l'unico controllo che fate è ripesare, non ve ne accorgerete mai: ogni pesata conferma la precedente.

Prendete ora una seconda bilancia. Dice: 990, 1.010, 1.005, 995, 1.000. Oscilla, è meno stabile. Ma la media è esattamente un chilo. È più **accurata**.

Queste due proprietà hanno un nome in statistica. La tendenza a cambiare da una misura all'altra si chiama **varianza**. La tendenza a sbagliare sempre nella stessa direzione si chiama **errore sistematico**, o **distorsione** (*bias*, che in questo senso tecnico non ha niente di morale: è solo lo scarto medio dal vero). Una misura può avere varianza bassa e distorsione alta, come la prima bilancia, o il contrario, come la seconda. E soprattutto: **ripesare misura solo la varianza.** Per scoprire la distorsione serve un peso campione, qualcosa di cui conoscete già il valore vero.

### I vostri dati dicono la stessa cosa

Adesso guardate le vostre note editoriali, unità cc. 3v-4r, livello A, 36 righe di testo. Ciascun modello ha fatto due passate in contesti indipendenti.

| | righe divergenti fra le proprie due passate | scostamenti dall'esito validato |
|---|---|---|
| Claude | 16 | K1: 13 · K2: 11 |
| Gemini | 9 | K1: 11 · K2: 12 |

Leggiamo la tabella colonna per colonna. La prima colonna è la stabilità: quante righe cambiano da una passata all'altra. Gemini cambia in 9 righe, Claude in 16. Gemini è quasi due volte più stabile. La seconda colonna è l'accuratezza: quante righe sono sbagliate rispetto al testo validato. Qui i due modelli sono pari: fra 11 e 13 errori ciascuno.

Ecco la bilancia del mercato, con i manoscritti. Un modello più stabile e uno meno stabile, ugualmente accurati. Le note lo dicono in una frase: «Stabilità e accuratezza non si implicano, e la stessa unità lo mostra in un colpo solo».

### Il caso estremo

L'unità successiva, cc. 4v-5r, porta l'argomento all'estremo. Claude ha ripetuto la trascrizione **identica, carattere per carattere**, in due chat indipendenti. Zero righe divergenti. È la bilancia che dice sempre 1.080.

E ha sbagliato in 6 righe su 36. E le due passate coincidenti concordano anche su tre di quei sei errori: `Collegio` per `Colleggio`, `un altra` per `un'altra`, `La` maiuscolo dove il testimone ha la minuscola. Le note concludono: «La coincidenza fra passate non è un indizio di correttezza, e il ramo "deterministico" del loop è quello in cui l'errore stabile passa in silenzio».

Rileggete quest'ultima frase, perché è controintuitiva. Viene spontaneo pensare: se il modello dà sempre la stessa risposta, quella risposta è affidabile. È il contrario. Quando le passate divergono, almeno sapete che c'è un problema e andate a guardare l'originale. Quando coincidono, siete tentati di fidarvi, ed è proprio lì che l'errore sistematico passa.

### Da dove viene l'errore stabile

Perché un modello dovrebbe sbagliare sempre nello stesso modo? Lo avete visto nel modulo 6, e il percorso trasversale sulla regolarizzazione lo ha seguito dall'inizio del corso. Un modello genera la continuazione più probabile *secondo tutto quello che ha letto*. E in tutto quello che ha letto, `Collegio` è enormemente più frequente di `Colleggio`, `segno` di `segne`, `fu` accentato in certi contesti di `fu` senza accento. Quando l'immagine è chiara, l'immagine vince. Quando l'immagine lascia anche un minimo margine, vince l'attesa.

Le note editoriali chiamano questo meccanismo **regolarizzazione verso il previsto**, e lo distinguono con cura dall'oscillazione paleografica. L'oscillazione è varianza: il modello è incerto e a ogni passata sceglie diversamente. La regolarizzazione è distorsione: il modello è sicuro, e sbaglia sempre allo stesso modo. Per questo le note registrano che `fù` per `fu` lo hanno fatto *tutte e quattro* le passate dei due modelli all'unità cc. 3v-4r. Quattro su quattro: accordo perfetto, errore perfetto.

### E se votassimo?

Viene un'idea naturale: se un modello a volte sbaglia, facciamogli fare molte passate e prendiamo la lezione più frequente. Si chiama **consenso a maggioranza**, ed era previsto dal vostro protocollo come «forma di consenso».

Funziona contro la varianza. Se in una riga difficile il modello indovina sei volte su dieci e sbaglia ogni volta in un modo diverso, la maggioranza tenderà a scegliere la lettura giusta. Ma contro la distorsione il voto non solo non funziona: **la ratifica**. Se il modello scrive `fù` nove volte su dieci, la maggioranza sarà `fù`, e con più passate sarà `fù` con più sicurezza.

All'unità cc. 3v-4r le note fanno il conto. In 16 righe su 36 la lezione di maggioranza delle quattro passate era sbagliata. In 3 righe nessuna passata aveva ragione. In 5 righe aveva ragione una passata sola, e ogni volta una diversa. Un consenso a maggioranza «avrebbe prodotto un testo sbagliato in almeno otto punti». Per questo il pilota ha scelto un numero **pari** di passate, K = 2: con due passate una maggioranza non esiste mai, nessuna lezione viene accolta per voto, e ogni divergenza torna all'editore.

### L'unico rimedio: un riferimento esterno

Se la ripetizione non vede la distorsione, che cosa la vede? Lo stesso strumento della bilancia: un peso campione. Per voi, il **confronto con un riferimento esterno**, cioè la diplomatica validata sull'originale. È il motivo per cui il vostro protocollo prevede la validazione umana a ogni livello, e per cui la frase più importante della sezione sul loop dice: «Il consenso misura la stabilità del modello, non l'accuratezza della lezione: una forma stabile può essere stabilmente errata».

### Verifica

<details><summary>Che cosa misura la ripetizione di una passata, e che cosa non misura?</summary>

Misura la varianza, cioè quanto il modello cambia da una passata all'altra. Non misura la distorsione, cioè l'errore che il modello ripete sempre uguale. Per quella serve un riferimento esterno.
</details>

<details><summary>Claude ha ripetuto identico all'unità cc. 4v-5r. Che cosa potete concludere sulla sua accuratezza in quell'unità?</summary>

Niente. E infatti ha sbagliato in 6 righe su 36, le stesse nelle due passate. La coincidenza dice soltanto che il modello è stato stabile.
</details>

<details><summary>Perché il consenso a maggioranza non corregge `fù` per `fu`?</summary>

Perché è un errore sistematico: tutte le passate lo producono. Il voto premia la lezione più frequente, e qui la più frequente è quella sbagliata. Più passate rendono il consenso sull'errore più solido, non più debole.
</details>

### Riepilogo in cinque righe

1. Varianza: quanto una misura cambia da una ripetizione all'altra. Distorsione: quanto sbaglia in media, sempre nello stesso verso.
2. La ripetizione misura la varianza e non vede la distorsione.
3. Nei vostri dati Gemini è due volte più stabile di Claude a cc. 3v-4r, e i due sono ugualmente accurati.
4. La regolarizzazione verso il previsto è distorsione: il voto a maggioranza la ratifica invece di correggerla.
5. Solo un riferimento esterno, la diplomatica validata sull'originale, misura l'accuratezza.

## Livello 2 · Approfondito

### Una simulazione

Per vedere il meccanismo senza il rumore dei dati reali, il laboratorio usa una simulazione costruita. Un «modello» legge 36 righe di tre tipi:

- 20 righe facili, che legge giuste con probabilità 0,97;
- 10 righe difficili, scrittura ambigua: giuste con probabilità 0,5, altrimenti una di tre letture sbagliate a caso;
- 6 righe «attese», dove la forma del testimone è insolita come `segne` o `fu`: con probabilità 0,9 il modello scrive la forma standard, sempre la stessa.

Con due passate il programma trova 12 e 11 errori, e 8 righe divergenti. Poi vota a maggioranza su K passate:

| passate | righe sbagliate | di cui «attese» | pareggi |
|---|---|---|---|
| K = 3 | 10 | 6 | 4 |
| K = 5 | 9 | 6 | 2 |
| K = 9 | 6 | 6 | 3 |
| K = 25 | 6 | 6 | 5 |
| K = 51 | 6 | 6 | 10 |

Guardate la terza colonna: le sei righe attese restano sbagliate per qualunque K. Il voto elimina via via gli errori casuali, quelli delle righe facili e difficili, e lascia intatto l'errore sistematico. Con K grande, *tutti* gli errori rimasti sono errori di regolarizzazione. Il voto non ha ridotto la distorsione: l'ha isolata e certificata.

E guardate l'ultima colonna, i pareggi. Nelle righe davvero ambigue, dove il modello è al 50%, crescendo K non si forma una maggioranza assoluta: il voto si blocca. È ciò che le note hanno trovato in carne e ossa: «le tre righe in cui si è bloccato sono esattamente quelle che hanno richiesto l'originale».

### Il voto peggiora il bias debole

Nel laboratorio c'è una variante ancora più istruttiva. Abbassate la probabilità di regolarizzare da 0,9 a 0,6: il modello scrive la forma standard sei volte su dieci. Con K = 3 la maggioranza sbaglia solo una delle righe attese; con K = 5 ne sbaglia cinque; da K = 9 in su tutte e sei. Più passate, più il consenso converge sulla forma che il modello preferisce, anche quando la preferisce di poco. Una singola passata, in questo caso, sbaglia più o meno sei volte su dieci; il consenso di molte passate sbaglia sempre.

### La variabile decisiva: da dove vengono le passate

Se il voto fra passate dello stesso modello non serve, a che cosa serve votare? La risposta è nell'unità cc. 4v-5r, e le note la formulano in modo molto preciso. Lì le passate erano cinque, da **tre fonti**: Claude cieco (due passate), Gemini cieco (due passate) e una sessione primaria a contesto esteso, che conosceva il testimone. E la terza fonte aveva un bias *opposto*: dove le sessioni cieche regolarizzavano verso lo standard (`Collegio`, `un altra`, `perfezione`), la sessione a contesto esteso produceva più irregolarità di quante ce ne fossero (`Ygnatio` per `Ignatio`, `Compagnia` per `compagnia`).

Risultato: su 11 righe non unanimi, la maggioranza semplice sarebbe stata giusta in 8 e in 3 non si sarebbe formata. Nessuna lezione falsa ratificata. Le note concludono: «La variabile decisiva non è K, è l'indipendenza dei bias fra le fonti. Ripetere lo stesso modello non aggiunge informazione, Claude K1 e K2 sono una sola osservazione ripetuta, mentre aggiungere una fonte che sbaglia in un'altra direzione ne aggiunge molta».

La simulazione lo riproduce: con cinque passate, tre delle quali da una fonte con un bias diverso sulle righe attese, le righe sbagliate scendono a zero, e restano cinque pareggi da portare all'editore. Se invece le cinque passate vengono tutte dalla stessa fonte, si torna a sei righe sbagliate, tutte «attese».

### Nel vostro lavoro: la stabilità non è una proprietà del modello

Un'ultima osservazione, che le note fanno con grande onestà. Le graduatorie di stabilità **cambiano da un'unità all'altra**. A cc. 3v-4r livello A Gemini era più stabile (9 contro 16). A cc. 4v-5r livello A lo era Claude (0 contro 3). Al livello B, Claude 3 e Gemini 1 all'unità 5, Claude 2 e Gemini 5 all'unità 6. «Nessuna graduatoria di stabilità regge da un'unità all'altra: la stabilità non è una proprietà del modello, e va misurata unità per unità».

E al livello B le note trovano qualcosa di ancora più interessante: dove il Prompt B prescrive, le quattro passate convergono parola per parola; dove tace o si contraddice, divergono anche da sé stesse. «La variabilità al livello B non misura il modello: misura i buchi del prompt». La varianza, dunque, non è inutile: è un ottimo **rivelatore di ambiguità**, nel testo o nella norma. Semplicemente non è un rivelatore di errori.

### Verifica

<details><summary>Nella simulazione, perché le righe «attese» restano sbagliate per ogni K?</summary>

Perché il modello vi produce la forma standard nove volte su dieci: la maggioranza è sempre la forma sbagliata, e con più passate lo è con più sicurezza.
</details>

<details><summary>Perché la sessione a contesto esteso, che sbagliava, ha migliorato il voto all'unità cc. 4v-5r?</summary>

Perché sbagliava in una direzione diversa dalle sessioni cieche. I suoi errori non si sommavano a quelli degli altri, e quindi il voto o trovava la lezione giusta o si bloccava, invece di ratificare un errore comune.
</details>

<details><summary>Se la varianza non rivela gli errori, a che cosa serve misurarla?</summary>

A trovare i punti ambigui: righe di lettura incerta al livello A, lacune o contraddizioni della norma al livello B. È il dato della garanzia V7, ed è un'informazione utile per correggere i prompt, non per certificare il testo.
</details>

## Livello 3 · Esperto

### La scomposizione

Per una misura numerica la relazione fra le due grandezze si scrive in una riga. Se y è il valore vero e ŷ la stima, ripetuta su molte prove, l'errore quadratico medio si scompone così:

E[(ŷ − y)²] = (E[ŷ] − y)² + E[(ŷ − E[ŷ])²]

Il primo termine è la distorsione al quadrato: quanto la media delle stime dista dal vero. Il secondo è la varianza: quanto le stime oscillano intorno alla loro media. Le due grandezze sono indipendenti: una può essere zero mentre l'altra è grande. Ripetere la misura e confrontare le ripetizioni fra loro stima solo il secondo termine. Per stimare il primo serve y, cioè il riferimento.

### Il teorema della giuria

Che il voto a maggioranza possa funzionare, e quando, lo si sa dal Settecento. Il **teorema della giuria** di Condorcet (1785) dice: se ogni giurato ha probabilità p > 0,5 di votare giusto, e i giurati votano in modo indipendente, la probabilità che la maggioranza sia giusta tende a 1 al crescere del numero di giurati. Ma se p < 0,5 tende a 0. È esattamente ciò che vedete nella simulazione: righe facili (p = 0,97) corrette dal voto, righe attese (p = 0,1 di giusto) rese sistematicamente sbagliate, righe difficili (p = 0,5) bloccate.

E c'è la seconda ipotesi del teorema, spesso dimenticata: l'**indipendenza**. Passate dello stesso modello non sono giurati indipendenti: condividono gli stessi pesi, cioè le stesse attese. La loro correlazione nell'errore è massima proprio dove conta, sulle forme regolarizzate. Il numero effettivo di giurati indipendenti è molto minore di K. Fonti con bias diversi, come i due modelli ciechi e la sessione a contesto esteso, sono più vicine all'ipotesi del teorema.

### Perché altrove il voto funziona

Nella ricerca sui modelli il voto fra più risposte dello stesso modello ha un nome, **autoconsistenza** (*self-consistency*, Wang e altri, 2022), e migliora molto i risultati su problemi di ragionamento matematico. Non è una contraddizione con quanto detto. Nei problemi di matematica le catene di ragionamento sbagliate tendono a sbagliare in modi *diversi* fra loro, mentre quelle giuste convergono sulla stessa risposta: gli errori sono varianza, e il voto la elimina. Nella trascrizione di un testo con forme non standard gli errori più importanti sono distorsione, e il voto la conferma. Lo stesso strumento, su distribuzioni d'errore diverse, ha effetti opposti. Prima di adottare un metodo d'insieme, chiedetevi che forma hanno gli errori del vostro compito.

### Letture del livello 3

- Wang e altri, *Self-Consistency Improves Chain of Thought Reasoning in Language Models*, 2022.
- Una presentazione del teorema della giuria di Condorcet, per esempio la voce *Condorcet's jury theorem* della Wikipedia inglese, con la sezione sulle generalizzazioni a voti correlati.
- Nel repository: [note editoriali](REPO:data/trascrizioni/A31_note-editoriali.md), «L'inversione del bias e l'indipendenza delle fonti».

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | [Note editoriali](REPO:data/trascrizioni/A31_note-editoriali.md), «Confronto dei modelli e non-determinismo (V7)» | 40 min | le quattro tabelle dei livelli A e B | in quale unità la maggioranza avrebbe prodotto più errori, e perché? |
| 2 | [PARAMETRI](REPO:docs/PARAMETRI.md), «Il consenso richiede K dispari» e «Pilota: K = 2» | 20 min | la motivazione della scelta di K pari | che cosa si perde rinunciando alla maggioranza? |
| 3 | [Protocollo](REPO:protocollo/Protocollo_v1.2.md), «Controllo del non-determinismo (loop)» | 15 min | la frase su che cosa misura il consenso | come la riformulereste dopo l'unità cc. 4v-5r? |
| 4 | Wang e altri, 2022, introduzione e figura 1 | 30 min | il meccanismo del voto fra catene di ragionamento | perché lì gli errori si disperdono e nella trascrizione no? |
| 5 | Voce *Condorcet's jury theorem*, Wikipedia inglese | 20 min | le due ipotesi del teorema | quale delle due è violata da K passate dello stesso modello? |

## Percorsi trasversali che passano da qui

- **Capire perché il modello regolarizza e allucina** (moduli 3 → 6 → 10 → 12): qui il percorso arriva alla misura; la regolarizzazione, vista nei moduli precedenti come effetto della previsione più probabile, diventa una distorsione che la ripetizione non può vedere.
- **Misurare e fidarsi (valutazione)** (moduli 6 → 10 → 12 → 13): è la lezione che separa le due domande di ogni valutazione, «quanto è stabile?» e «quanto è giusto?».

## Laboratorio 10.3 · Votare non basta

**Che cosa vi serve**: Python 3. **Tempo**: un'ora.

### Passo 1. Eseguite la simulazione

Copiate il programma in `stabilita.py` ed eseguitelo con `python3 stabilita.py`.

```python
# Stabilità e accuratezza sono due grandezze diverse.
# Simulazione COSTRUITA: un "modello" legge 36 righe. Tre tipi di riga:
#  - facili (20): legge giusto con probabilità 0,97;
#  - difficili (10): la scrittura è ambigua, legge giusto con probabilità 0,5,
#    altrimenti sceglie a caso fra tre letture sbagliate;
#  - attese (6): la forma del testimone è insolita (come "segne", "fu"):
#    con probabilità 0,9 il modello scrive la forma standard, sempre la stessa.
import random
from collections import Counter

random.seed(3)
TIPI = ["facile"] * 20 + ["difficile"] * 10 + ["attesa"] * 6

def leggi(tipo, bias="standard"):
    if tipo == "facile":
        return "giusta" if random.random() < 0.97 else "svista"
    if tipo == "difficile":
        return "giusta" if random.random() < 0.5 else random.choice(["x", "y", "z"])
    # riga "attesa": il bias decide in che direzione si sbaglia
    if bias == "standard":
        return "standard" if random.random() < 0.9 else "giusta"
    return "giusta" if random.random() < 0.8 else "iper"   # fonte con bias diverso

def passata(bias="standard"):
    return [leggi(t, bias) for t in TIPI]

def errori(p):
    return sum(x != "giusta" for x in p)

def divergenze(p, q):
    return sum(a != b for a, b in zip(p, q))

def maggioranza(passate):
    esito = []
    for righe in zip(*passate):
        (forma, voti), = Counter(righe).most_common(1)
        esito.append(forma if voti > len(righe) / 2 else "pareggio")
    return esito

p1, p2 = passata(), passata()
print(f"due passate: errori {errori(p1)} e {errori(p2)}, righe divergenti {divergenze(p1, p2)}")

for K in (3, 5, 9):
    esito = maggioranza([passata() for _ in range(K)])
    sbagliate = sum(x not in ("giusta", "pareggio") for x in esito)
    attese = sum(x == "standard" for x in esito)
    print(f"maggioranza su K = {K}: righe sbagliate {sbagliate}, "
          f"di cui 'attese' {attese}, pareggi {esito.count('pareggio')}")

# Seconda fonte con un bias diverso sulle righe attese
miste = [passata(), passata(), passata("altro"), passata("altro"), passata("altro")]
esito = maggioranza(miste)
sbagliate = sum(x not in ("giusta", "pareggio") for x in esito)
print(f"maggioranza su 5 passate da due fonti: righe sbagliate {sbagliate}, "
      f"di cui 'attese' {sum(x == 'standard' for x in esito)}, "
      f"pareggi {esito.count('pareggio')}")
```

Dovete ottenere:

```
due passate: errori 12 e 11, righe divergenti 8
maggioranza su K = 3: righe sbagliate 10, di cui 'attese' 6, pareggi 4
maggioranza su K = 5: righe sbagliate 9, di cui 'attese' 6, pareggi 2
maggioranza su K = 9: righe sbagliate 6, di cui 'attese' 6, pareggi 3
maggioranza su 5 passate da due fonti: righe sbagliate 0, di cui 'attese' 0, pareggi 5
```

Domanda: le due passate divergono in 8 righe ma hanno 12 e 11 errori. Come è possibile che gli errori siano più delle divergenze?

<details><summary>Risposta</summary>

Perché molti errori sono gli stessi nelle due passate: nelle righe attese entrambe scrivono la forma standard, e lì non c'è divergenza. Le divergenze contano solo gli errori che cambiano; gli errori stabili sono invisibili al confronto fra passate. È la tabella di cc. 3v-4r in piccolo.
</details>

### Passo 2. Aumentate le passate

Cambiate la riga del ciclo in `for K in (3, 5, 9, 25, 51):` ed eseguite. Compaiono due righe in più:

```
maggioranza su K = 25: righe sbagliate 6, di cui 'attese' 6, pareggi 5
maggioranza su K = 51: righe sbagliate 6, di cui 'attese' 6, pareggi 10
```

e l'ultima riga diventa `righe sbagliate 1, di cui 'attese' 0, pareggi 7` (cambia perché il generatore casuale ha consumato più numeri prima di arrivarci). Domanda: che cosa resta, con 51 passate, e che cosa è stato eliminato?

<details><summary>Risposta</summary>

Sono state eliminate tutte le sviste delle righe facili. Restano le sei righe attese, sbagliate con certezza, e un numero crescente di pareggi nelle righe difficili, dove nessuna lettura raggiunge la maggioranza assoluta. Con molte passate il voto separa nettamente le tre categorie: corrette, sistematicamente sbagliate, indecidibili. Ma la seconda categoria esce dal voto con l'aspetto di un consenso solidissimo.
</details>

### Passo 3. Un bias più debole

Partendo dalla versione del passo 2, sostituite nella funzione `leggi` la condizione `random.random() < 0.9` delle righe attese con `random.random() < 0.6`. Eseguite. Le righe della maggioranza devono diventare:

```
maggioranza su K = 3: righe sbagliate 5, di cui 'attese' 1, pareggi 4
maggioranza su K = 5: righe sbagliate 8, di cui 'attese' 5, pareggi 2
maggioranza su K = 9: righe sbagliate 6, di cui 'attese' 6, pareggi 3
```

con K = 25 e K = 51 identiche al passo 2. Cambiano anche la prima riga, che diventa `due passate: errori 12 e 7, righe divergenti 10`, e l'ultima, che resta `righe sbagliate 1, di cui 'attese' 0, pareggi 7`. Domanda: perché con un bias più debole il voto con molte passate dà lo stesso risultato del bias forte?

<details><summary>Risposta</summary>

Perché basta che la forma standard sia la più probabile, anche di poco, perché con molte passate diventi la maggioranza con certezza. Una singola passata, qui, sbaglia sei volte su dieci; il voto di molte passate sbaglia sempre. È il teorema della giuria con p < 0,5: più giurati, peggio va.
</details>

### Passo 4. Leggete la riga delle due fonti

Tornate al programma del passo 1. Guardate l'ultima riga: zero righe sbagliate, cinque pareggi. Nella funzione `leggi`, la fonte con `bias="altro"` sulle righe attese è giusta otto volte su dieci, e quando sbaglia scrive `iper`, cioè una forma più irregolare del vero, come `Ygnatio`. Domanda: a quale situazione reale delle note editoriali corrisponde, e che cosa sono i cinque pareggi?

<details><summary>Risposta</summary>

Corrisponde all'unità cc. 4v-5r, dove la sessione primaria a contesto esteso aveva un bias opposto a quello delle sessioni cieche. I pareggi sono le righe in cui le fonti si dividono senza maggioranza: sono le righe che vanno all'editore e all'originale, come le tre righe che a cc. 4v-5r hanno richiesto l'originale. Un pareggio non è un esito: è un'indicazione di dove guardare.
</details>

### Passo 5. Togliete l'indipendenza

Nel programma del passo 1 sostituite `passata("altro"), passata("altro"), passata("altro")` con `passata(), passata(), passata()`, così che le cinque passate vengano tutte dalla stessa fonte. Eseguite. L'ultima riga deve diventare `maggioranza su 5 passate da due fonti: righe sbagliate 6, di cui 'attese' 6, pareggi 3`. Scrivete in tre righe la regola che ne ricavate per il lotto successivo di A 31.

<details><summary>Una formulazione possibile</summary>

Aggiungere passate dello stesso modello aumenta la stabilità misurata ma non l'informazione sull'errore sistematico. Conviene invece aggiungere fonti con bias diversi (un altro modello, un altro contesto) e trattare i loro disaccordi come segnalazioni per l'editore. Nessuna lezione si accoglie per voto: il voto indica dove guardare, il riferimento decide. È la procedura che PARAMETRI.md dichiara per il lotto 2.
</details>
