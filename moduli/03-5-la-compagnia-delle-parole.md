# Lezione 3.5 · La compagnia delle parole: da dove vengono gli embedding

**Parte**: Modulo 3 · Rappresentare il linguaggio · lezione 5 di 6
**Durata**: livello 1, 30 minuti · livello 2, 35 minuti · livello 3, 45 minuti · laboratorio, un'ora
**Percorsi**: P1, P2, P5

## Dove eravamo rimasti

Nella lezione 3.4 abbiamo imparato a misurare quanto due vettori si somigliano, con il prodotto scalare e il coseno. E abbiamo detto che ogni modello ha una tabella degli embedding, un vettore per ogni token, che nessuno scrive a mano: i numeri si imparano durante l'addestramento.

Ma ci siamo fermati su una domanda. Perché, alla fine dell'addestramento, token usati in modo simile dovrebbero ritrovarsi con vettori simili? Nessuno dice al modello che `hauea` e `aveva` sono la stessa parola, o che Palermo e Messina sono due città. Eppure succede.

La risposta è un'idea della linguistica degli anni Cinquanta, molto più vecchia delle reti neurali, e molto semplice da enunciare. Oggi la mettiamo alla prova, prima su un corpus giocattolo e poi sul testo vero di A 31.

## Livello 1 · Essenziale

### Che cosa vuol dire `segne`?

Immaginate di non conoscere la parola `segne`. La trovate a c. 4r: «nelli primi anni della sua infancia diede segne della futura Santità». Che cosa fate?

Probabilmente, senza nemmeno accorgervene, guardate *dove* sta la parola. Viene dopo `diede`, prima di `della futura Santità`. Si «danno» segni, indizi, prove. In quel posto della frase ci starebbe bene `segno`, `segni`, `prova`, `indizio`. Ne concludete che `segne` vuol dire qualcosa come «segni», e che è una forma particolare di quella parola. È più o meno la conclusione a cui arriva l'editore, che nelle [note editoriali](REPO:data/trascrizioni/A31_note-editoriali.md) fissa `segne` come forma medio-dialettale e non come errore per *segno*.

Notate che cosa avete fatto. Non avete consultato un dizionario. Avete dedotto il significato dalla **compagnia** della parola: dalle parole che le stanno intorno.

### L'ipotesi distribuzionale

Questa intuizione ha un nome: **ipotesi distribuzionale**. Il linguista Zellig Harris la formulò negli anni Cinquanta, e J. R. Firth la condensò in una frase diventata famosa: «conoscerai una parola dalla compagnia che frequenta» (*you shall know a word by the company it keeps*, 1957).

Detta in modo più preciso: **parole che compaiono in contesti simili tendono ad avere significati simili.** Il significato di una parola è, almeno in parte, l'insieme dei contesti in cui può comparire.

Fermatevi un momento su quanto è potente questa idea per una macchina. Il significato è una cosa sfuggente, che nessuno sa misurare. Ma i contesti si possono *contare*. E se il significato si riflette nei contesti, allora contando i contesti si cattura qualcosa del significato.

### Contare i vicini

Facciamolo. Prendiamo un mini-corpus di otto frasi, costruito apposta per l'esercizio (non è testo di A 31): frasi a coppie, una con la forma antica e una con la forma moderna.

- la madre hauea gran deuotione alla vergine
- la madre aveva gran devozione alla vergine
- il padre hauea molta cura della casa
- il padre aveva molta cura della casa
- e così via, con `faceua oratione` e `faceva orazione`, e due frasi su Palermo e Messina.

Per ogni parola contiamo quali parole le stanno vicino, entro due posizioni a sinistra e due a destra. Questo intervallo si chiama **finestra**. Per `hauea` il programma del laboratorio trova:

`la` 1, `madre` 1, `gran` 1, `deuotione` 1, `il` 1, `padre` 1, `molta` 1, `cura` 1

Per `aveva`:

`la` 1, `madre` 1, `gran` 1, `devozione` 1, `il` 1, `padre` 1, `molta` 1, `cura` 1

Sono quasi identici. L'unica differenza è che `hauea` sta vicino a `deuotione` e `aveva` vicino a `devozione`. Ognuno di questi conteggi è un vettore, come quelli della lezione 3.4, solo con più posizioni. E possiamo calcolare il coseno.

### I risultati

| coppia | coseno |
|---|---|
| `hauea` ~ `aveva` | 0,87 |
| `oratione` ~ `orazione` | 0,75 |
| `palermo` ~ `messina` | 1,00 |
| `hauea` ~ `palermo` | 0,00 |
| `madre` ~ `padre` | 0,25 |
| `oratione` ~ `casa` | 0,00 |

Le prime righe fanno quello che ci aspettavamo. Le forme antiche e moderne della stessa parola sono vicine, perché stanno negli stessi contesti. Palermo e Messina sono perfettamente intercambiabili, come avevamo visto nella lezione 3.4. Parole che non c'entrano niente hanno coseno zero.

Ma guardate `madre` e `padre`: 0,25, poco simili. Eppure sono due parole di parentela, usate in modo molto simile. Che cosa è successo? Il laboratorio vi fa cercare la risposta, ma ve la anticipo: in questo corpus `madre` è sempre preceduta da `la` e `padre` sempre da `il`. L'articolo, che per noi è un dettaglio grammaticale, per il conteggio è un contesto come un altro, e separa le due parole. Con un corpus vero, enorme, in cui `madre` e `padre` compaiono in migliaia di contesti condivisi, la differenza dell'articolo pesa molto meno, e le due parole risultano vicine.

### La lezione del piccolo corpus

Questo è il punto da portare a casa. Il metodo distribuzionale **funziona, ma ha bisogno di moltissimi dati**. Con otto frasi, ogni coincidenza pesa: un articolo, una preposizione, la posizione nella frase. Con miliardi di frasi le coincidenze si compensano, e quello che resta è il comportamento tipico di ogni parola.

Nel laboratorio facciamo anche la prova sul testo vero: la diplomatica di A 31, dal frontespizio a c. 5r, circa mille parole. E il risultato è sorprendente: la parola più vicina a `giesù` è `gesù`, con coseno 0,79. Le due grafie compaiono nella stessa formula, «Compagnia di Giesù» nel frontespizio e «Compagnia di Gesù» da c. 2r in poi. Il metodo, senza sapere niente di ortografia, ha riconosciuto le due forme come varianti della stessa cosa.

Ma guardate anche i vicini di `fu` senza accento: `cose`, `scritta`, `vennerdì`. Non vogliono dire niente. `fu` compare una volta sola in quelle carte, e da un'occorrenza sola non si deduce nessuna compagnia.

### Dai conteggi agli embedding

Che cosa c'entra tutto questo con gli embedding dei modelli? Moltissimo. I vettori di conteggi che abbiamo costruito sono l'antenato diretto degli embedding. I modelli moderni non contano, ma il principio è lo stesso: imparano i vettori mentre cercano di **prevedere le parole a partire dal loro contesto**. E se due parole sono prevedibili dagli stessi contesti, il modo più economico di prevederle è dare loro vettori simili.

Il primo metodo a mostrarlo in modo spettacolare fu **word2vec** (Mikolov e altri, 2013): una rete molto semplice che, per ogni parola, impara un vettore che serve a indovinare le parole vicine. Gli LLM fanno qualcosa di più ricco, perché prevedono la parola successiva usando tutto il testo precedente, ma la tabella degli embedding nasce dalla stessa pressione: avere vettori che aiutano a prevedere.

### Verifica

<details><summary>Che cosa afferma l'ipotesi distribuzionale?</summary>

Che parole che compaiono in contesti simili tendono ad avere significati simili: il significato di una parola si riflette, almeno in parte, nell'insieme dei contesti in cui compare.
</details>

<details><summary>Perché nel mini-corpus `madre` e `padre` risultano poco simili?</summary>

Perché `madre` è sempre preceduta da `la` e `padre` da `il`, e in un corpus così piccolo questa differenza di contesto pesa molto. Con un corpus grande i contesti condivisi prevarrebbero.
</details>

<details><summary>Perché i vicini di `fu` nel testo di A 31 non hanno senso?</summary>

Perché `fu` senza accento compare una sola volta nelle carte analizzate: un solo contesto non basta a stabilire la «compagnia» di una parola.
</details>

### Riepilogo in cinque righe

1. L'ipotesi distribuzionale: parole in contesti simili hanno significati simili.
2. Contando le parole vicine entro una finestra si ottiene un vettore per ogni parola.
3. Il coseno fra questi vettori mette vicine le varianti grafiche e le parole intercambiabili.
4. Il metodo ha bisogno di molti dati: su un corpus piccolo ogni coincidenza pesa.
5. Gli embedding dei modelli nascono dallo stesso principio: vettori che servono a prevedere le parole dai loro contesti.

## Livello 2 · Approfondito

### La finestra cambia la somiglianza

Quanto deve essere grande la finestra? Non c'è una risposta giusta, e il laboratorio ve lo fa vedere. Con lo stesso mini-corpus:

| coppia | finestra 1 | finestra 2 | finestra 4 |
|---|---|---|---|
| `hauea` ~ `aveva` | 1,00 | 0,87 | 0,92 |
| `oratione` ~ `orazione` | 0,50 | 0,75 | 0,80 |
| `palermo` ~ `messina` | 1,00 | 1,00 | 0,71 |
| `madre` ~ `padre` | 0,29 | 0,25 | 0,17 |

Con la finestra 1 conta solo la parola immediatamente prima e immediatamente dopo. `hauea` e `aveva` hanno vicini identici (`madre`/`padre` prima, `gran`/`molta` dopo), quindi coseno 1. `oratione` e `orazione` invece no: la prima è preceduta da `faceua`, la seconda da `faceva`, e con un solo vicino per lato questa differenza dimezza la somiglianza.

Con la finestra 4 entrano parole più lontane, e le frasi su Palermo e Messina, che finiscono una con `al padre` e l'altra con `alla madre`, cominciano a differire. 

La regola generale, osservata anche su corpora grandi, è questa: **finestre piccole catturano somiglianze di funzione grammaticale**, cioè parole che possono stare nello stesso posto della frase; **finestre grandi catturano somiglianze di tema**, cioè parole che parlano delle stesse cose. Con finestra piccola `hauea` somiglia a ogni altro verbo che sta fra soggetto e complemento; con finestra grande somiglia alle parole del suo argomento.

### Somiglianza non è sinonimia

Nel laboratorio aggiungete al corpus quattro frasi, fra cui «la madre fece gran cura della casa» e «il padre fece gran cura della casa». E i vicini di `hauea` diventano: `aveva` 0,87, `fece` 0,82, `padre` 0,45.

`fece` è quasi altrettanto vicino a `hauea` di `aveva`. Non perché significhi la stessa cosa, ma perché sta nello stesso posto: dopo `madre` o `padre`, prima di `gran`. Il metodo distribuzionale non distingue fra «stesso significato», «stessa funzione» e «stesso argomento». Mette vicino tutto ciò che si comporta allo stesso modo. Anche i contrari, che compaiono negli stessi contesti («una giornata calda», «una giornata fredda»), finiscono spesso vicini.

### Nel vostro lavoro: le varianti come vicini

Tornate al risultato più importante del laboratorio: nel testo vero di A 31, `giesù` e `gesù` sono reciprocamente il vicino più prossimo. Su mille parole, e con otto occorrenze in tutto. Immaginate che cosa succede su miliardi di parole di testo antico e moderno, dove le due grafie compaiono negli stessi contesti migliaia di volte: per la rappresentazione sono quasi lo stesso punto.

La [Nota al testo](REPO:docs/Nota_al_testo.md), § 4, dice esattamente il contrario di quello che la rappresentazione suggerisce: «L'oscillazione interna al testimone è un dato del testimone e sopravvive nel testo interpretativo: dove il testo alterna, alterna il manoscritto». E il log archiviato della prima applicazione del protocollo registra proprio questo tipo di errore: l'evento `B-029` (uniformazione di `Giesù` in `Gesù` a c. 12v) e l'evento `B-031` (otto forme uniformate fra cc. 11v e 16r, fra cui `Immaculata`, `Giesù`, `difficultà`), entrambi classificati come normalizzazione indebita delle «oscillazioni del testimone da mantenere» ([LOG_ERRORI.csv](REPO:Archive/data/csv/LOG_ERRORI.csv)).

Il meccanismo distribuzionale non basta a spiegare da solo questi errori: c'entra anche il modo in cui il modello sceglie la parola, che vedremo nel modulo 6. Ma è la condizione che li rende possibili. Per il modello le due grafie sono vicine nello spazio; per l'editore sono due fatti distinti. La regola del prompt deve colmare, con le parole, una distanza che la rappresentazione non vede.

### Verifica

<details><summary>Perché con la finestra 1 `oratione` e `orazione` hanno coseno 0,50 e non 1?</summary>

Perché con un solo vicino per lato contano soltanto `faceua`/`faceva` a sinistra e `nella` a destra: il vicino di sinistra è diverso per le due forme, e metà dei contesti non coincide.
</details>

<details><summary>Perché `fece` diventa vicino a `hauea` dopo l'aggiunta delle frasi?</summary>

Perché compare nella stessa posizione (dopo `madre` o `padre`, prima di `gran`): il metodo distribuzionale misura la somiglianza di comportamento, non di significato.
</details>

<details><summary>Che relazione c'è fra il risultato `giesù` ~ `gesù` e gli eventi `B-029` e `B-031` del log?</summary>

Il risultato mostra che il metodo distribuzionale avvicina le due grafie perché compaiono negli stessi contesti; i due eventi registrano modelli che, in trascrizione, hanno uniformato proprio questo tipo di oscillazione. La vicinanza nella rappresentazione è una condizione che rende plausibile l'uniformazione.
</details>

## Livello 3 · Esperto

### Dai conteggi grezzi alla PMI

I conteggi grezzi hanno un difetto, che il laboratorio lascia intravedere: le parole grammaticali (`la`, `il`, `di`, `della`) sono vicine a tutto, e dominano i vettori. La soluzione classica è pesare ogni contesto per quanto è *sorprendente*. La **PMI** (*pointwise mutual information*) di una parola w e di un contesto c è

PMI(w, c) = log₂ [ P(w, c) ÷ ( P(w) · P(c) ) ]

cioè il logaritmo del rapporto fra quanto spesso w e c compaiono insieme e quanto spesso ci aspetteremmo di vederli insieme se fossero indipendenti. È positiva se stanno insieme più del caso, negativa se meno. In pratica si usa la **PPMI**, che sostituisce con zero i valori negativi, poco affidabili sui corpora finiti. Con la PPMI, `la` vicino a `madre` pesa poco, perché `la` sta vicino a tutto; `deuotione` vicino a `gran` pesa molto.

### word2vec come fattorizzazione implicita

Il modello *skip-gram* di word2vec impara due vettori per ogni parola, uno come «parola» e uno come «contesto», e li addestra in modo che il prodotto scalare fra il vettore di una parola e quello di un contesto sia alto per le coppie osservate nel corpus e basso per coppie estratte a caso (il *negative sampling*). Levy e Goldberg (2014) hanno mostrato che, all'ottimo, questo prodotto scalare approssima la PMI della coppia, spostata di una costante che dipende dal numero di esempi negativi. In altre parole, word2vec comprime implicitamente in vettori densi di poche centinaia di numeri la stessa matrice di PMI che si potrebbe costruire contando. GloVe (Pennington, Socher e Manning, 2014) rende esplicito questo legame, addestrando i vettori direttamente sui conteggi di co-occorrenza.

È un risultato che vale la pena ricordare, perché toglie un po' di mistero: gli embedding densi non sono una magia neurale, sono una versione compressa e levigata delle statistiche di co-occorrenza.

### Le analogie, e le loro cautele

Mikolov, Yih e Zweig (2013) mostrarono che nei vettori di parole appresi da una rete neurale (una rete ricorrente, nel loro caso; lo stesso vale poi per word2vec) certe relazioni corrispondono a direzioni: il vettore di *king* meno *man* più *woman* è vicino a *queen*. Il risultato ha fatto il giro del mondo, ma va letto con cautela. Nel test standard si escludono dalle risposte le parole della domanda (altrimenti spesso la risposta più vicina sarebbe *king* stesso), e studi successivi hanno mostrato che una parte del successo dipende da questa e da altre scelte di valutazione. Le regolarità esistono, ma sono meno nette di quanto suggerisca l'esempio famoso.

### Letture del livello 3

- Mikolov e altri, *Efficient Estimation of Word Representations in Vector Space*, 2013; e Mikolov e altri, *Distributed Representations of Words and Phrases and their Compositionality*, NeurIPS 2013 (il *negative sampling*).
- Levy e Goldberg, *Neural Word Embedding as Implicit Matrix Factorization*, NeurIPS 2014.
- Pennington, Socher e Manning, *GloVe: Global Vectors for Word Representation*, EMNLP 2014.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Jay Alammar, [*The Illustrated Word2vec*](https://jalammar.github.io/illustrated-word2vec/), dalla sezione sul modello linguistico fino al *negative sampling* | 45 min | come si costruiscono le coppie (parola, contesto) dalla finestra scorrevole | quale finestra usa nei suoi esempi, e che cosa cambierebbe con una più piccola? |
| 2 | Jurafsky e Martin, *Speech and Language Processing*, 3ª ed. in bozza ([web.stanford.edu/~jurafsky/slp3](https://web.stanford.edu/~jurafsky/slp3/)), capitolo 5 (*Embeddings*), sezioni su word2vec, e appendice J sulla PPMI | 60 min | il calcolo della PPMI su una piccola tabella | sapreste rifare il loro calcolo con i nostri conteggi di `hauea`? |
| 3 | TensorFlow, *Embedding Projector* (projector.tensorflow.org), con uno dei dataset word2vec di esempio | 30 min | la ricerca di una parola e la lista dei suoi vicini più prossimi | i vicini di una parola sono sinonimi, parole della stessa funzione o dello stesso tema? |
| 4 | Levy e Goldberg, 2014, introduzione e sezione 3 | 45 min | il legame fra il prodotto scalare di word2vec e la PMI | che cosa vuol dire «fattorizzazione implicita»? |
| 5 | [Nota al testo](REPO:docs/Nota_al_testo.md), § 4, e [LOG_ERRORI.csv](REPO:Archive/data/csv/LOG_ERRORI.csv), righe `B-029` e `B-031` | 20 min | le oscillazioni da conservare e quelle uniformate dai modelli | quali delle forme uniformate in `B-031` sarebbero vicine in uno spazio distribuzionale? |

## Percorsi trasversali che passano da qui

- **Capire perché il modello regolarizza e allucina** (moduli 3, 4, 5, 6, 12): qui si vede perché le varianti grafiche finiscono vicine nella rappresentazione, condizione che rende possibile l'uniformazione.
- **Dal manoscritto al modello** (moduli 3, 4, 6): spiega da dove vengono i numeri della tabella degli embedding.
- **La matematica minima** (moduli 1, 2, 3, 4, 6): applica coseno e conteggi a un caso reale, e introduce al livello 3 la PMI, un primo incontro con il logaritmo di un rapporto di probabilità.

## Laboratorio 3.5 · Contare la compagnia

**Che cosa vi serve**: Python 3; per il passo 4, il repository del protocollo sul vostro computer. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Copiate il programma in un file `distribuzione.py` ed eseguitelo.

```python
# L'ipotesi distribuzionale in miniatura: ogni parola è descritta dalle parole che le
# stanno vicino. Mini-corpus COSTRUITO per l'esercizio (non è testo di A 31):
# forme antiche e moderne messe in contesti simili.
import math
from collections import Counter, defaultdict

FINESTRA = 2      # quante parole a sinistra e a destra contano come "vicine"

frasi = """la madre hauea gran deuotione alla vergine
la madre aveva gran devozione alla vergine
il padre hauea molta cura della casa
il padre aveva molta cura della casa
la monaca faceua oratione nella chiesa
la monaca faceva orazione nella chiesa
la città di palermo diede onori al padre
la città di messina diede onori alla madre""".split("\n")

vettori = defaultdict(Counter)
for f in frasi:
    p = f.split()
    for i, w in enumerate(p):
        for j in range(max(0, i - FINESTRA), min(len(p), i + FINESTRA + 1)):
            if j != i:
                vettori[w][p[j]] += 1          # conta i vicini entro la finestra

def coseno(a, b):
    va, vb = vettori[a], vettori[b]
    prodotto = sum(va[k] * vb[k] for k in va)
    norma = math.sqrt(sum(v * v for v in va.values())) * math.sqrt(sum(v * v for v in vb.values()))
    return prodotto / norma

print("vettore di 'hauea':", dict(vettori["hauea"]))
print("vettore di 'aveva':", dict(vettori["aveva"]))
print()
for a, b in [("hauea", "aveva"), ("oratione", "orazione"), ("palermo", "messina"),
             ("hauea", "palermo"), ("madre", "padre"), ("oratione", "casa")]:
    print(f"{a:9s} ~ {b:9s} coseno = {coseno(a, b):.2f}")

def vicini(parola, k=3):
    punti = [(coseno(parola, q), q) for q in vettori if q != parola]
    return [(q, round(s, 2)) for s, q in sorted(punti, reverse=True)[:k]]

print()
for p in ["hauea", "deuotione", "madre"]:
    print(f"vicini di {p:9s}:", vicini(p))
```

Dovete ottenere esattamente questo:

```
vettore di 'hauea': {'la': 1, 'madre': 1, 'gran': 1, 'deuotione': 1, 'il': 1, 'padre': 1, 'molta': 1, 'cura': 1}
vettore di 'aveva': {'la': 1, 'madre': 1, 'gran': 1, 'devozione': 1, 'il': 1, 'padre': 1, 'molta': 1, 'cura': 1}

hauea     ~ aveva     coseno = 0.87
oratione  ~ orazione  coseno = 0.75
palermo   ~ messina   coseno = 1.00
hauea     ~ palermo   coseno = 0.00
madre     ~ padre     coseno = 0.25
oratione  ~ casa      coseno = 0.00

vicini di hauea    : [('aveva', 0.87), ('padre', 0.41), ('madre', 0.41)]
vicini di deuotione: [('devozione', 0.75), ('madre', 0.58), ('alla', 0.55)]
vicini di madre    : [('devozione', 0.58), ('deuotione', 0.58), ('monaca', 0.41)]
```

Domanda: verificate a mano il coseno 0,87 fra `hauea` e `aveva`.

<details><summary>Risposta</summary>

I due vettori hanno 8 contesti ciascuno, tutti con conteggio 1; ne condividono 7 (tutti tranne `deuotione`/`devozione`). Il prodotto scalare è 7, le lunghezze sono √8 ciascuna, e 7 ÷ 8 = 0,875. Il programma stampa 0,87 perché, in virgola mobile, √8 × √8 non fa esattamente 8 ma un'inezia di più, e il risultato è 0,87499…: un piccolo promemoria del fatto che i calcoli del computer sui numeri reali sono approssimati.
</details>

### Passo 2. Cambiate la finestra

Cambiate `FINESTRA = 2` in `FINESTRA = 1`, eseguite, poi in `FINESTRA = 4`. Confrontate i coseni con la tabella del livello 2. Con la finestra 4 i vicini di `hauea` devono diventare `[('aveva', 0.92), ('molta', 0.62), ('cura', 0.62)]`. Domanda: perché con la finestra 4 `palermo` e `messina` non sono più identiche?

<details><summary>Risposta</summary>

Perché con quattro parole per lato entrano nella finestra di `palermo` anche `al padre`, e in quella di `messina` anche `alla madre`, in fondo alle due frasi. Con la finestra 2 quelle parole erano troppo lontane per contare.
</details>

### Passo 3. Più dati

Rimettete `FINESTRA = 2`. Aggiungete al corpus queste quattro righe, prima delle tre virgolette di chiusura:

```
la madre diede onori alla vergine
il padre diede onori alla vergine
la madre fece gran cura della casa
il padre fece gran cura della casa
```

Eseguite. Il coseno fra `madre` e `padre` deve salire a 0,34, e i vicini di `hauea` devono diventare `[('aveva', 0.87), ('fece', 0.82), ('padre', 0.45)]`. Domanda: perché `madre` e `padre` restano comunque poco simili, nonostante le frasi aggiunte siano identiche a parte il nome?

<details><summary>Risposta</summary>

Perché anche nelle frasi nuove `madre` è preceduta da `la` e `padre` da `il`. Con la finestra 2 l'articolo è sempre uno dei quattro vicini, e lo è in tutte le frasi. Per avvicinarle davvero servirebbero molti contesti in cui l'articolo non compare nella finestra, oppure un corpus così grande che l'articolo pesi poco rispetto al resto. È anche l'argomento per pesare i contesti con la PMI del livello 3.
</details>

### Passo 4. Sul testo vero di A 31

Ora la prova sul testo vero. Copiate questo programma in `vicini_a31.py` ed eseguitelo passando il percorso della [diplomatica](REPO:data/trascrizioni/A31_diplomatica.md) nel vostro repository:

```
python3 vicini_a31.py data/trascrizioni/A31_diplomatica.md
```

```python
# I vicini distribuzionali sul testo vero: la diplomatica di A 31 (frontespizio-c. 5r).
# Uso: python3 vicini_a31.py percorso/di/data/trascrizioni/A31_diplomatica.md
import math, re, sys
from collections import Counter, defaultdict

FINESTRA = 2
t = open(sys.argv[1], encoding="utf-8").read()
t = t[t.index("**(frontespizio)**"):]                        # salta l'intestazione del file
t = re.sub(r"\*\*\(.*?\)\*\*|<richiamo:[^>]*>|//|\*", " ", t)  # sigle di carta, richiami, marcatori
t = t.replace("/", "")                                       # i cambi di riga: ricompone le parole spezzate
parole = re.findall(r"[a-zàèéìòóù']+", t.lower())
parole = [p for w in parole for p in w.split("'") if p]      # l'apostrofo separa le parole
occorrenze = Counter(parole)
print(len(parole), "parole,", len(occorrenze), "forme diverse")

vettori = defaultdict(Counter)
for i, w in enumerate(parole):
    for j in range(max(0, i - FINESTRA), min(len(parole), i + FINESTRA + 1)):
        if j != i:
            vettori[w][parole[j]] += 1

def coseno(a, b):
    va, vb = vettori[a], vettori[b]
    p = sum(va[k] * vb[k] for k in va)
    return p / (math.sqrt(sum(v * v for v in va.values())) * math.sqrt(sum(v * v for v in vb.values())))

def vicini(w, k=4):
    altri = sorted((q for q in vettori if q != w), key=lambda q: -coseno(w, q))
    return [(q, round(coseno(w, q), 2)) for q in altri[:k]]

for w in ["giesù", "gesù", "fù", "fu", "hauea", "monasterio"]:
    print(f"{w:11s} {occorrenze[w]:2d} occ.  vicini: {vicini(w)}")
```

Con il file attuale del repository dovete ottenere:

```
992 parole, 421 forme diverse
giesù        3 occ.  vicini: [('gesù', 0.79), ('essa', 0.75), ('nella', 0.63), ('maritarla', 0.61)]
gesù         5 occ.  vicini: [('giesù', 0.79), ('essa', 0.79), ('nella', 0.67), ('maritarla', 0.65)]
fù          15 occ.  vicini: [('uita', 0.55), ('ogni', 0.54), ('buone', 0.52), ('e', 0.5)]
fu           1 occ.  vicini: [('cose', 0.53), ('scritta', 0.41), ('vennerdì', 0.41), ('alli', 0.41)]
hauea        4 occ.  vicini: [('ci', 0.47), ('commune', 0.38), ('buone', 0.37), ('perche', 0.35)]
monasterio   8 occ.  vicini: [('detto', 0.51), ('timor', 0.44), ('gran', 0.4), ('concettione', 0.39)]
```

Domanda: quali di questi vicini sono informativi e quali sono rumore? Come lo decidete?

<details><summary>Risposta</summary>

`giesù` ~ `gesù` è informativo: le due forme compaiono nella stessa formula, «Compagnia di Giesù/Gesù», e il metodo le riconosce come varianti. `essa` e `nella` sono vicini perché compaiono anch'essi attorno a `Compagnia` («essa Compagnia», «nella Compagnia»): un effetto della formula più che del significato. I vicini di `fu` sono rumore: un'occorrenza sola. Quelli di `hauea` (4 occorrenze) sono quasi rumore. Il criterio è il numero di occorrenze: sotto qualche decina, la compagnia di una parola non è stimabile. Un modello vero ne vede migliaia o milioni per ogni forma comune.
</details>

### Passo 5. Uno spazio vero, da esplorare

Aprite nel browser l'*Embedding Projector* di TensorFlow (projector.tensorflow.org) e scegliete uno dei dataset di vettori word2vec di esempio, che sono in inglese. Nel campo di ricerca scrivete una parola (provate *church*, *mother*, *wrote*) e guardate l'elenco dei vicini più prossimi, che lo strumento calcola con il coseno. Per ciascuna parola, classificate i primi dieci vicini in tre gruppi: stesso significato, stessa funzione grammaticale, stesso argomento.

<details><summary>Che cosa osservare</summary>

Troverete tutti e tre i tipi mescolati, e spesso anche forme flesse della stessa parola (*wrote*, *written*, *writes*). È lo stesso fenomeno del passo 3 su scala reale: la vicinanza distribuzionale raccoglie ciò che si comporta allo stesso modo, non ciò che significa la stessa cosa. Annotate in particolare i casi di varianti di forma: sono l'equivalente inglese di `Giesù`/`Gesù`.
</details>
