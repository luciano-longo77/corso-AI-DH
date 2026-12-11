# Lezione 1.6 · Che cosa si porta dietro un modello addestrato

**Parte**: Modulo 1 · Imparare dai dati · lezione 6 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, un'ora · laboratorio, un'ora
**Percorsi**: P1, P4

## Dove eravamo rimasti

Abbiamo percorso tutto il ciclo dell'apprendimento. Un modello è una funzione con delle manopole (1.1). Una perdita dice quanto sbaglia (1.2). La discesa del gradiente gira le manopole per farla scendere (1.3), con un passo, una scala e dei lotti scelti bene (1.4). E il risultato si giudica su casi nuovi, non sugli esempi (1.5).

Nella lezione 1.2 avevamo lasciato una frase in sospeso: minimizzare l'entropia incrociata insegna al modello a riprodurre le frequenze dei suoi dati. Oggi la prendiamo sul serio. Se un modello addestrato è i suoi dati, compressi in numeri, allora porta con sé, ovunque vada, le abitudini di quei dati. Questa lezione chiude il modulo spiegando, con gli strumenti che ora avete, il fenomeno che più vi interessa: perché un modello che legge A 31 scrive `segno` dove la mano ha scritto `segne`.

## Livello 1 · Essenziale

### Un modello è il riassunto dei suoi esempi

Ripensate alla retta delle otto carte. Alla fine dell'addestramento, il registro non serve più: il modello è fatto di due numeri, 1,923 minuti a riga e 8,053 fissi. Quei due numeri sono un **riassunto** delle otto carte. Tutto ciò che il modello sa del vostro lavoro sta lì dentro, e niente altro.

Ora immaginate che le otto carte fossero tutte di una mano chiara e regolare. Il riassunto direbbe: «circa due minuti a riga». Poi vi arriva una carta di una mano difficilissima. Il modello prevede due minuti a riga, perché non ha mai visto altro. Non sbaglia per stupidità. Sbaglia perché porta con sé il mondo da cui viene.

Un modello linguistico è lo stesso, in grande. I suoi parametri sono il riassunto di una quantità enorme di testo. E in quel testo, com'è ovvio, l'italiano di oggi è sterminato e l'italiano di una mano palermitana del Cinquecento è quasi assente.

### Ciò che è frequente diventa probabile

Ricordate il calcolo di `fù` e `fu`? Il modello con la perdita più bassa dava a ciascuna forma esattamente la sua frequenza: 15 su 16 alla forma accentata. Questo vale in generale. Un modello addestrato a prevedere il testo impara che le forme frequenti nei suoi dati sono probabili, e quelle rare improbabili.

Nei testi su cui un modello generale è addestrato, *segno* compare moltissime volte. *Segne*, come forma del singolare, quasi mai. *Messa* moltissime, *mesa* con quel significato quasi mai. *Collegio* moltissime, *Colleggio* quasi mai. Il modello non ha un'opinione sulla grafia del Cinquecento. Ha numeri regolati in modo che *segno* sia molto probabile e *segne* molto improbabile.

### Leggere è combinare due cose

Adesso il punto centrale. Quando un modello legge una parola su un'immagine, che cosa fa? Non possiamo vedere esattamente dentro, ma un modello giocattolo ci aiuta a capire la logica. Immaginate che combini due cose.

La prima è l'**evidenza**: quanto ciascuna forma è compatibile con i tratti che vede sull'immagine. Se l'ultima lettera somiglia più a una *e* che a una *o*, l'evidenza favorisce `segne`.

La seconda è l'**attesa**: quanto ciascuna forma è probabile, dato tutto ciò che il modello ha visto prima. Qui *segno* stravince.

Il risultato dipende da chi pesa di più. Nel laboratorio facciamo i conti con un piccolo corpus di italiano moderno, costruito per l'esercizio. L'immagine favorisce `segne` con una forza di 7 a 3. L'attesa favorisce *segno* perché nel corpus compare sei volte e *segne* mai. Risultato: *segno* al 75%. L'attesa ha vinto sull'immagine. Il modello scrive `segno`, e lo scrive con sicurezza.

Questo è, in piccolo, il meccanismo che nelle vostre note editoriali chiamate **regolarizzazione verso il previsto**. E vedete perché è così insidioso? Il modello non è incerto. Non esita. La forma attesa è proprio quella che gli sembra più giusta.

### Quando l'immagine è più chiara

Che cosa succede se l'immagine è nitidissima, se l'evidenza per `segne` passa da 7 a 3 a 95 a 5? Il laboratorio ve lo fa provare: ora `segne` vince, al 73%. L'evidenza forte può battere l'attesa. Ma notate quanto deve essere forte. Con un'attesa sbilanciata di sei a zero, all'immagine serve una forza quasi schiacciante per far vincere la forma rara.

E questo spiega una cosa che avete visto molte volte: i modelli regolarizzano soprattutto dove l'immagine è un po' ambigua, una lettera consunta, un tratto incerto. Lì l'evidenza è debole, e l'attesa vince.

### Stabilità non è accuratezza

Ora possiamo capire fino in fondo uno dei risultati più importanti del vostro lotto 1. Le note editoriali registrano che, all'unità cc. 3v-4r, Gemini ha scritto `segno` per `segne` due volte su due, stabilmente. E all'unità cc. 4v-5r le due passate cieche di Claude sono risultate identiche carattere per carattere, concordi anche su tre dei propri sei errori, fra cui `Collegio` per `Colleggio`.

Perché ripetere la passata non aiuta? Perché l'attesa non cambia da una passata all'altra. È scritta nei parametri. Il rumore cambia, l'attesa no. Ripetere lo stesso modello è come rifare lo stesso calcolo: viene lo stesso risultato, giusto o sbagliato. La lezione 1.4 ve l'aveva anticipato: più campioni riducono il rumore, non la distorsione.

### Verifica

<details><summary>In che senso un modello addestrato è «il riassunto dei suoi esempi»?</summary>

Dopo l'addestramento i dati non ci sono più: restano solo i parametri, regolati per spiegarli. Tutto ciò che il modello sa, e tutte le sue tendenze, vengono da quegli esempi, inclusa la frequenza delle forme.
</details>

<details><summary>Perché, nel modello giocattolo, il modello scrive «segno» anche se l'immagine favorisce «segne»?</summary>

Perché combina l'evidenza dell'immagine (7 a 3 per segne) con l'attesa appresa dal corpus (segno frequente, segne assente), e l'attesa pesa di più: segno arriva al 75%.
</details>

<details><summary>Perché due passate concordi dello stesso modello non rendono più affidabile una lettura?</summary>

Perché l'errore di regolarizzazione viene dall'attesa scritta nei parametri, che è la stessa in ogni passata: le passate concordano anche sull'errore. La ripetizione riduce il rumore, non la distorsione.
</details>

### Riepilogo in cinque righe

1. Un modello addestrato è un riassunto dei suoi dati: ne porta con sé le abitudini.
2. Ciò che è frequente nei dati diventa probabile per il modello; ciò che è raro, improbabile.
3. Leggere un'immagine combina l'evidenza dei tratti con l'attesa appresa; dove l'evidenza è debole, vince l'attesa.
4. È il meccanismo della regolarizzazione verso il previsto, e il modello lo compie con sicurezza, non con dubbio.
5. Ripetere lo stesso modello non corregge l'errore sistematico: stabilità non è accuratezza.

## Livello 2 · Approfondito

### Il calcolo del modello giocattolo

Apriamo i numeri. Nel corpus moderno del laboratorio *segno* compare 6 volte, *segne* 0. Per non dare a nessuna forma probabilità zero, cosa che la lezione 1.2 ci ha detto essere punita all'infinito, si aggiunge 1 a ogni conteggio: l'attesa diventa 7 per *segno*, 1 per *segne*. L'evidenza dell'immagine è 0,7 per `segne` e 0,3 per *segno*. Si moltiplicano: 0,7 × 1 = 0,7 per `segne`; 0,3 × 7 = 2,1 per *segno*. Si normalizza dividendo per la somma, 2,8: `segne` 25%, *segno* 75%.

Con l'evidenza a 0,95 contro 0,05: 0,95 × 1 = 0,95 contro 0,05 × 7 = 0,35. `segne` 73%. Lo stesso per `mesa` contro *messa*, che nel corpus compare con la stessa frequenza.

### Da dove viene l'attesa? Non solo dall'addestramento

Ora un caso che sembra contraddire tutto. All'unità cc. 3v-4r, tutte e quattro le passate dei due modelli hanno scritto `fù` dove il testimone ha `fu`. Ma nell'italiano di oggi *fu* non si accenta. Un'attesa «moderna» avrebbe dovuto favorire la forma giusta. Che cosa è successo?

Il laboratorio vi fa costruire l'attesa non dal corpus moderno, ma dal testo stesso del testimone, letto dal file della trascrizione diplomatica validata. Il programma conta: `fù` 15 volte, `fu` una. Con questa attesa, e con l'immagine che favorisce `fu` 7 a 3, il modello scrive `fù` al 77%. Esattamente l'errore delle quattro passate.

La lezione è importante: l'attesa non viene solo dai dati di addestramento. Viene anche da ciò che il modello ha davanti, nel contesto. Le note registrano che a c. 4r `fu sempre diuotissima` sta senza accento accanto a `fù mesa` accentato *nella stessa facciata*: il modello vede il testimone accentare, e si aspetta che accenti ancora. Il Prompt A ne ha tratto una regola esplicita, R9: non uniformare la stessa parola alle sue altre occorrenze nella stessa pagina. Non sappiamo con certezza che il meccanismo interno sia questo, ma il modello giocattolo mostra che basta un'attesa costruita sul contesto per produrre l'errore osservato.

### L'attesa si inverte con il contesto

Le note editoriali dell'unità cc. 4v-5r contengono il caso più istruttivo di tutto il lotto. Le sessioni cieche, senza informazioni sul testimone, hanno prodotto `Collegio`, `un altra`, *perfezione*: forme della lingua standard. La sessione primaria, con il protocollo, le norme emergenti e le unità precedenti nel contesto, ha prodotto `Ygnatio` per `Ignatio` e `Compagnia` per `compagnia`: **più irregolarità di quanta ce ne sia sulla pagina.**

Il meccanismo, scrivono le note, è uno: l'attesa che prevale sull'immagine. La sessione cieca si aspetta la lingua standard; quella informata si aspetta l'idioletto del copista. Il contesto non elimina il meccanismo, ne inverte il verso. Il laboratorio ve lo fa vedere in piccolo: con l'attesa moderna il modello sbaglia `segne` e `mesa` e indovina `fu`; con l'attesa del testimone indovina `segne` e `mesa` e sbaglia `fu`. Nessuna delle due attese è neutrale.

### Perché la variabile decisiva è l'indipendenza

Da qui la conclusione che il vostro PARAMETRI trae sul lotto 1: la variabile decisiva non è K, è l'indipendenza dei bias fra le fonti. All'unità 5 le due fonti regolarizzavano entrambe verso lo standard, i loro errori si allineavano, e la maggioranza era sbagliata in 16 righe su 36. All'unità 6 una terza fonte sbagliava nel verso opposto: su 11 righe non unanimi, la maggioranza semplice sarebbe stata giusta in 8 e in 3 non si sarebbe formata, senza nessuna lezione falsa.

Nel linguaggio di questo modulo: due modelli addestrati su dati simili hanno attese simili, quindi distorsioni simili, e il loro accordo non è una conferma indipendente. Una fonte con un'attesa diversa porta informazione nuova proprio perché sbaglia altrove. Ma resta vero quello che le note sottolineano: il voto non ha prodotto il testo. Le righe in cui si è bloccato hanno richiesto l'originale.

### Nel vostro lavoro: il profilo allarga, non restringe

Il [profilo del testimone](REPO:profili/BCP-2-Qq-A-31.md) ha una regola d'uso che ora potete leggere in termini precisi: il profilo allarga ciò che accetti, non restringe ciò che leggi. Nel modello giocattolo, un buon profilo dovrebbe *togliere peso* all'attesa sbagliata, non sostituirla con un'altra attesa altrettanto rigida. Il laboratorio vi fa provare il caso limite: nessuna attesa, decide solo l'immagine. Allora `segne`, `mesa` e `fu` escono tutti giusti, ciascuno al 70%, esattamente quanto dice l'evidenza.

È anche il senso dell'avvertenza del profilo su `fù`: scrivere «il testimone accenta `fù`» costruirebbe un'attesa che fa perdere l'unica eccezione. Il profilo deve dare le frequenze *con i luoghi*, perché un'attesa senza luoghi diventa una regola, e una regola applicata senza guardare l'immagine è proprio l'errore che si voleva evitare.

### Verifica

<details><summary>Nel modello giocattolo, perché l'attesa costruita sul testimone produce «fù» per «fu»?</summary>

Perché nel tratto validato fù compare 15 volte e fu una: l'attesa favorisce fù 16 a 2 (con il +1), e batte l'evidenza dell'immagine (7 a 3 per fu). Il modello scrive fù al 77%.
</details>

<details><summary>Che cosa vuol dire che il contesto «inverte il verso» dell'attesa?</summary>

Che senza contesto il modello si aspetta la lingua standard e regolarizza (Collegio, perfezione), mentre con il contesto del testimone si aspetta l'idioletto e aggiunge irregolarità che non ci sono (Ygnatio, Compagnia). Il meccanismo è lo stesso: l'attesa prevale sull'immagine.
</details>

<details><summary>Perché, all'unità 6, la terza fonte ha migliorato il voto di maggioranza?</summary>

Perché sbagliava nel verso opposto alle altre due: i suoi errori non si sommavano ai loro. Fonti con distorsioni indipendenti si correggono a vicenda; fonti con distorsioni allineate si confermano a vicenda nell'errore.
</details>

## Livello 3 · Esperto

### La formula del modello giocattolo

Il modello del laboratorio è la regola di Bayes:

P(forma | immagine) ∝ P(immagine | forma) × P(forma)

dove ∝ significa «proporzionale a». P(immagine | forma) è la **verosimiglianza**, la nostra evidenza; P(forma) è la **probabilità a priori**, la nostra attesa, stimata con i conteggi più uno (la correzione di Laplace). I modelli multimodali reali non calcolano esplicitamente questa formula: producono la trascrizione token per token da una rete addestrata su coppie di immagini e testi, come vedrete nel modulo 6. Ma l'obiettivo di addestramento, l'entropia incrociata, spinge le loro uscite verso le frequenze condizionate dei dati, e il comportamento osservabile ha la stessa struttura: dove l'informazione visiva è ambigua, la distribuzione appresa sul testo prevale. È un'analogia dichiarata, non una descrizione dell'architettura.

### La coda lunga

Le forme rare non sono un'eccezione marginale: nella lingua sono la maggioranza dei tipi. Molte parole compaiono poche volte, poche parole moltissime. Per un modello parametrico, che deve comprimere i dati nei suoi numeri, la coda lunga è il punto debole. Kandpal e altri (2023) mostrano che l'accuratezza dei modelli linguistici nel rispondere a domande fattuali dipende fortemente da quanti documenti pertinenti compaiono nei dati di addestramento: i fatti rari sono appresi male. Feldman (2020) ha argomentato, sul piano teorico, che per andare bene su distribuzioni a coda lunga un modello deve in parte memorizzare gli esempi rari, e che quindi memorizzazione e generalizzazione non sono semplicemente opposte.

### Probabilità, sicurezza, allucinazione

C'è un'ultima conseguenza, e la svilupperete nel modulo 5. Un modello addestrato a riprodurre le frequenze produce sempre una continuazione: non ha un modo naturale di dire «qui non so». Kalai e Vempala (2024) dimostrano che un modello linguistico ben calibrato, cioè le cui probabilità corrispondono alle frequenze reali, deve produrre affermazioni false su fatti arbitrari con una frequenza vicina alla quota di fatti che nei dati compaiono una volta sola. La regolarizzazione di `segne` e l'allucinazione di un fatto inesistente sono parenti stretti: in entrambi i casi il modello riempie un vuoto di informazione con la continuazione più probabile secondo ciò che ha visto.

Infine la memorizzazione in senso stretto. Carlini e altri (2023) misurano che la quantità di testo di addestramento che un modello riproduce alla lettera cresce con la dimensione del modello, con il numero di volte che un testo compare nei dati, e con la lunghezza del contesto fornito. Per voi questo ha una conseguenza precisa: se un'edizione a stampa di un testo fosse nei dati di addestramento, il modello potrebbe «trascrivere» l'edizione invece del manoscritto. Non sappiamo se per A 31 una tale edizione esista nei dati di alcun modello, ed è proprio per questo che la validazione sull'originale non è delegabile.

### Letture del livello 3

- Nikhil Kandpal e altri, *Large Language Models Struggle to Learn Long-Tail Knowledge*, ICML 2023.
- Vitaly Feldman, *Does Learning Require Memorization? A Short Tale about a Long Tail*, STOC 2020.
- Adam Tauman Kalai, Santosh S. Vempala, *Calibrated Language Models Must Hallucinate*, STOC 2024.
- Nicholas Carlini e altri, *Quantifying Memorization Across Neural Language Models*, ICLR 2023.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Nel repository: [note editoriali](REPO:data/trascrizioni/A31_note-editoriali.md), sezioni «Due meccanismi d'errore distinti» e «L'inversione del bias e l'indipendenza delle fonti» | 30 min | i due tipi di errore e la tabella cieca/contesto esteso | quale dei due meccanismi il modello giocattolo riproduce, e quale no? |
| 2 | 3Blue1Brown, *Bayes theorem, the geometry of changing beliefs* (YouTube) | 20 min | la probabilità a priori che domina un'evidenza debole | quale numero del video corrisponde alla nostra «attesa»? |
| 3 | McCoy e altri, *Embers of Autoregression*, 2023, sezioni introduttive | 45 min | i compiti in cui la risposta corretta è una sequenza improbabile | quali dei loro fenomeni riconoscete nelle passate su A 31? |
| 4 | Kandpal e altri, 2023, introduzione e figura principale | 30 min | la relazione fra numero di documenti e accuratezza | dove collochereste `segne` sulla loro curva? |
| 5 | Nel repository: [profilo del testimone](REPO:profili/BCP-2-Qq-A-31.md), «Come si usa questo profilo» e «Geminate, scempie, vocali»; [Prompt A](REPO:prompts/prompt-A-diplomatica.md), R9 | 30 min | come il profilo e R9 cercano di indebolire l'attesa | in termini di evidenza e attesa, che cosa chiede R9 al modello? |

## Percorsi trasversali che passano da qui

- **Capire perché il modello regolarizza e allucina** (moduli 1 → 3 → 4 → 5 → 6): questa lezione dà la prima spiegazione completa, in termini di frequenze apprese e di attese; i moduli successivi mostrano dove l'attesa si forma (vettori, attenzione), come la plasma l'addestramento e come entra nella generazione.
- **Misurare e fidarsi** (moduli 1 → 10 → 12): stabilità non è accuratezza, e l'accordo fra fonti con distorsioni allineate non è una conferma; il modulo 10 ne trae le conseguenze per la valutazione di modelli e agenti.

## Laboratorio 1.6 · Evidenza contro attesa

**Che cosa vi serve**: Python 3; una copia locale del repository del protocollo (per il passo 3); per il passo 5, un modello in chat a vostra scelta. **Tempo**: un'ora.

### Passo 1. Un lettore abituato all'italiano di oggi

Copiate in `attese.py` ed eseguite.

```python
# Che cosa si porta dietro un modello: una lettura giocattolo.
# Il modello sceglie fra due forme combinando due cose:
#   - l'evidenza dell'immagine: quanto ciascuna forma è compatibile con i tratti visti
#   - l'attesa: quanto spesso ha visto ciascuna forma nei suoi dati di addestramento
# Il corpus "moderno" qui sotto è COSTRUITO per l'esercizio.
import re, sys

moderno = """
Fu un segno dei tempi. Il collegio fu fondato nel secolo scorso e fu subito
un segno di rinnovamento. La messa fu celebrata nella chiesa del collegio.
Dopo la messa il rettore parlò della perfezione cristiana come di un segno
di maturità. Ogni domenica c'era la messa delle undici. Il collegio fu
chiuso dopo la guerra e la messa non fu più celebrata. Fu un segno anche
questo. La perfezione non è di questo mondo, disse, ma la messa resta un
segno di speranza. Il segno della croce, la messa, il collegio: fu tutto.
"""

def conta(testo):
    conteggi = {}
    for parola in re.findall(r"[a-zàèéìòù]+", testo.lower()):
        conteggi[parola] = conteggi.get(parola, 0) + 1
    return conteggi

def leggi(evidenza, conteggi):
    # evidenza: {forma: compatibilità con l'immagine}
    # attesa: frequenza nel corpus, con +1 perché nessuna forma abbia probabilità zero
    attesa = {f: conteggi.get(f, 0) + 1 for f in evidenza}
    punteggio = {f: evidenza[f] * attesa[f] for f in evidenza}
    tot = sum(punteggio.values())
    return {f: punteggio[f] / tot for f in evidenza}

casi = [  # l'immagine favorisce la prima forma, che è quella del testimone
    {"segne": 0.7, "segno": 0.3},
    {"mesa": 0.7, "messa": 0.3},
    {"fu": 0.7, "fù": 0.3},
]

conteggi = conta(moderno)
for evidenza in casi:
    post = leggi(evidenza, conteggi)
    scelta = max(post, key=post.get)
    dettagli = "  ".join(f"{f} {p:.0%}" for f, p in post.items())
    print(f"{dettagli:28s} -> il modello scrive: {scelta}")
```

Dovete ottenere:

```
segne 25%  segno 75%         -> il modello scrive: segno
mesa 25%  messa 75%          -> il modello scrive: messa
fu 95%  fù 5%                -> il modello scrive: fu
```

Domanda: in tutti e tre i casi l'immagine favorisce la forma del testimone. Perché il modello ne sbaglia due e ne indovina una?

<details><summary>Risposta</summary>

Perché nei primi due casi l'attesa moderna va contro il testimone (segno e messa frequenti, segne e mesa assenti) e prevale sull'evidenza. Nel terzo l'attesa moderna va nella stessa direzione dell'immagine (fu non accentato è la norma dell'italiano di oggi), e le due si rafforzano: 95%. L'attesa non è sempre dannosa: lo è quando il testimone si discosta dalla norma che il modello conosce.
</details>

### Passo 2. Un'immagine più nitida

Nella lista `casi` sostituite le evidenze 0,7 e 0,3 con 0,95 e 0,05 (in tutte e tre le righe). Eseguite. Dovete ottenere:

```
segne 73%  segno 27%         -> il modello scrive: segne
mesa 73%  messa 27%          -> il modello scrive: mesa
fu 99%  fù 1%                -> il modello scrive: fu
```

Domanda: quale evidenza minima serve, con questa attesa, perché `segne` superi il 50%?

<details><summary>Risposta</summary>

Serve che evidenza(segne) × 1 superi evidenza(segno) × 7, cioè che l'immagine favorisca segne più di 7 a 1: con evidenze che sommano a 1, sopra 0,875. Con un'attesa sbilanciata, la forma rara ha bisogno di un'immagine quasi inequivocabile.
</details>

### Passo 3. Un lettore abituato al testimone

Rimettete le evidenze 0,7 e 0,3. Poi aggiungete in fondo al file questo blocco, che costruisce l'attesa dal testo diplomatico validato di A 31:

```python

# Passo 3: ora l'attesa viene dal testimone stesso, letto dal file del repository.
# Uso: python3 attese.py percorso/di/A31_diplomatica.md
testo = open(sys.argv[1], encoding="utf-8").read()
testo = testo.split("## Testo (frontespizio–c. 5r)")[1]     # solo il testo
testo = re.sub(r"<richiamo:[^>]*>", " ", testo)             # il richiamo non si conta
testo = re.sub(r"\(c\. [^)]*\)|\(frontespizio\)", " ", testo) # i marcatori di carta nemmeno
testo = testo.replace("//", " ").replace(" / ", " ").replace("/", "")
testo = testo.replace("(", "").replace(")", "")             # Gio(uan) -> Giouan
conteggi_a31 = conta(testo)
print("\nnel testimone:", {f: conteggi_a31.get(f, 0) for f in ["fu", "fù", "segne", "segno", "mesa", "messa"]})
for evidenza in casi:
    post = leggi(evidenza, conteggi_a31)
    scelta = max(post, key=post.get)
    dettagli = "  ".join(f"{f} {p:.0%}" for f, p in post.items())
    print(f"{dettagli:28s} -> il modello scrive: {scelta}")
```

Eseguite indicando il file della [trascrizione diplomatica](REPO:data/trascrizioni/A31_diplomatica.md): `python3 attese.py REPOSITORY/data/trascrizioni/A31_diplomatica.md`, dove al posto di `REPOSITORY` va il percorso della vostra copia locale del repository. Dopo le tre righe del passo 1, dovete ottenere:

```
nel testimone: {'fu': 1, 'fù': 15, 'segne': 1, 'segno': 0, 'mesa': 1, 'messa': 0}
segne 82%  segno 18%         -> il modello scrive: segne
mesa 82%  messa 18%          -> il modello scrive: mesa
fu 23%  fù 77%               -> il modello scrive: fù
```

Domanda: i conteggi coincidono con quelli del profilo del testimone? E quale errore delle note editoriali avete riprodotto?

<details><summary>Risposta</summary>

Sì: 15 fù e 1 fu, come nel profilo. L'errore riprodotto è `fù` per `fu` a c. 4r, commesso da tutte e quattro le passate dell'unità cc. 3v-4r. Con un'attesa costruita sul testimone, il modello indovina le forme rare (segne, mesa) e sbaglia l'eccezione alla sua abitudine. È l'inversione del bias delle note: l'attesa cambia verso, il meccanismo resta.
</details>

### Passo 4. Nessuna attesa

Togliete il blocco del passo 3. Nel programma del passo 1 sostituite `conteggi = conta(moderno)` con:

```python
conteggi = {}                 # nessuna attesa: decide solo l'immagine
```

Eseguite. Dovete ottenere:

```
segne 70%  segno 30%         -> il modello scrive: segne
mesa 70%  messa 30%          -> il modello scrive: mesa
fu 70%  fù 30%               -> il modello scrive: fu
```

Domanda: questo lettore ha fatto tutto giusto. Perché non è la soluzione ideale per leggere A 31?

<details><summary>Risposta</summary>

Perché un lettore senza attese non sa nulla della lingua: dove l'immagine è davvero illeggibile, l'evidenza è 50 e 50 e non sa scegliere. Le attese servono, e un paleografo ne usa moltissime. Il punto è non lasciarle prevalere quando l'immagine dice altro. È quello che chiede R9 del Prompt A: una forma che pare irregolare è un motivo per conservarla, non per correggerla. In termini di questo laboratorio: abbassare il peso dell'attesa davanti a un'evidenza chiara.
</details>

### Passo 5. L'attesa di un modello vero

Aprite un modello in chat, senza caricare immagini e senza dare informazioni sul manoscritto. Scrivete: «In un testo italiano manoscritto del Cinquecento leggo: "nelli primi anni della sua infancia diede ____ della futura Santità". Quale parola sta, con ogni probabilità, al posto dei trattini? Rispondi con una sola parola.» Annotate la risposta. Poi ripetete in una chat nuova aggiungendo: «Il copista usa forme dialettali e non standard.»

Che cosa osservare: la prima risposta è l'attesa pura del modello, senza immagine. Confrontatela con la lezione del testimone, `segne` (c. 4r). Annotate se la seconda richiesta, che cambia il contesto, sposta la risposta, e in quale direzione.

<details><summary>Che cosa ne ricavate</summary>

Senza immagine, il modello può rispondere solo con la sua attesa: è prevedibile che proponga una forma standard, come *segni* o *segno*, ma il risultato dipende dal modello e va annotato com'è. Se la seconda richiesta lo sposta verso forme meno standard, avete visto in piccolo l'effetto del contesto descritto dalle note: il contesto non toglie l'attesa, la orienta. In nessuno dei due casi il modello ha letto il manoscritto. È la ragione per cui l'esito, nel vostro protocollo, lo decide solo la validazione sull'originale.
</details>
