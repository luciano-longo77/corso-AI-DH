# Lezione 3.3 · Il prezzo dei token: perché la grafia antica costa di più

**Parte**: Modulo 3 · Rappresentare il linguaggio · lezione 3 di 6
**Durata**: livello 1, 30 minuti · livello 2, 35 minuti · livello 3, 40 minuti · laboratorio, un'ora
**Percorsi**: P1, P2, P6

## Dove eravamo rimasti

Nella lezione 3.2 avete addestrato un tokenizzatore su c. 1v e poi su c. 1v modernizzata, e avete visto la situazione rovesciarsi: il tokenizzatore costruito sulla diplomatica taglia `uedeua` in 3 pezzi e `vedeva` in 5; quello costruito sull'interpretativa fa il contrario. Ne abbiamo tratto una regola: un tokenizzatore taglia in pochi pezzi ciò che somiglia al suo corpus, e in molti pezzi tutto il resto.

Oggi ci chiediamo: e allora? Che cosa cambia, per voi e per il modello, se `hauea` è fatto di cinque pezzi invece che di uno? La risposta occupa tutta la lezione, e tocca tre cose molto concrete: quanto pagate, quanto il modello «conosce» una forma, e che cosa il modello riesce a vedere dentro una parola.

## Livello 1 · Essenziale

### Un esperimento in piccolo

Cominciamo da un numero. Nel laboratorio di oggi costruiamo un tokenizzatore che fa la parte di un tokenizzatore commerciale: lo addestriamo su testo in grafia normalizzata, cioè l'interpretativa di A 31 da c. 2r a c. 4r. Poi gli diamo da tagliare un passo che non ha mai visto, cc. 1v-2r, due volte: una volta nella diplomatica e una volta nell'interpretativa. Stesso contenuto, stesse parole, grafia diversa.

Ecco il risultato, con un vocabolario di 150 fusioni:

| versione di cc. 1v-2r | parole | token | token per parola |
|---|---|---|---|
| diplomatica | 183 | 559 | 3,05 |
| interpretativa | 182 | 528 | 2,90 |

La diplomatica costa circa il 5% in più. Non sembra molto. Ma adesso guardate che cosa succede quando il vocabolario cresce, cioè quando il nostro tokenizzatore somiglia di più a quelli veri, che hanno decine di migliaia di voci:

| fusioni | diplomatica | interpretativa | differenza |
|---|---|---|---|
| 50 | 3,79 | 3,74 | circa 1% |
| 150 | 3,05 | 2,90 | circa 5% |
| 300 | 2,58 | 2,36 | circa 9% |
| 600 | 2,30 | 2,03 | circa 13% |

Più il vocabolario è ricco, più la forbice si allarga. Perché? Perché un vocabolario ricco contiene sempre più parole moderne *intere*: con 300 fusioni `avea` e `virtù` sono un token solo. Le forme antiche invece restano spezzate, perché le loro coppie di lettere non erano frequenti nel corpus di addestramento: `hauea` resta `h|a|u|e|a_`, cinque pezzi, qualunque sia il numero di fusioni.

Il nostro corpus è minuscolo, e i numeri esatti non valgono per nessun modello reale. Ma la direzione sì: quanto più un tokenizzatore è bravo con la lingua su cui è stato costruito, tanto più tratta male ciò che se ne discosta.

### Primo prezzo: i soldi e lo spazio

Il token è l'unità di misura di tutto, nei modelli linguistici. Si paga per token, in entrata e in uscita. La memoria di lavoro del modello, quella che chiamiamo finestra di contesto e che vedremo nel modulo 8, si misura in token. I limiti sulla lunghezza della risposta sono in token.

Quindi, se la vostra diplomatica costa più token dell'interpretativa, succedono due cose. Ogni passata al livello A vi costa di più della corrispondente passata al livello B. E nella stessa finestra di contesto entra meno testo diplomatico che testo interpretativo: se un giorno vorrete dare al modello, insieme alla carta da trascrivere, anche le carte precedenti come riferimento, ne entreranno meno.

C'è un fatto più generale, documentato dalla ricerca: le lingue diverse dall'inglese costano in genere più token dell'inglese per esprimere lo stesso contenuto, e per alcune lingue il divario è molto grande. Il latino, l'italiano antico, i dialetti, con le loro grafie, stanno tutti dalla parte sfavorita.

### Secondo prezzo: la familiarità

Il secondo prezzo è più sottile, ma per voi è il più importante.

Pensate a come il modello impara. Durante l'addestramento vede miliardi di frasi, e per ogni token aggiusta la riga di numeri che lo rappresenta (l'embedding, che vedremo dalla prossima lezione). Un token frequente, come `aveva`, lo ha visto in milioni di contesti diversi: la sua rappresentazione è ricca, stabile, affidabile. Il modello «sa» che cosa significa `aveva`.

Ma `hauea`, per il modello, non è un token: è una sequenza di frammenti, `h`, `a`, `u`, `e`, `a`. Ciascuno di quei frammenti compare in milioni di parole diverse, e non significa niente di preciso. Il modello deve ricostruire, strato dopo strato, che quella sequenza di frammenti, in quel contesto, vuol dire «aveva». Ci riesce, spesso. I modelli capiscono benissimo un testo seicentesco. Ma è un lavoro in più, e ogni lavoro in più è un'occasione di errore.

E soprattutto c'è una tentazione sempre presente. Quando il modello deve *scrivere* `hauea`, deve produrre cinque frammenti rari uno dopo l'altro, mentre lì accanto c'è `aveva`, che è un pezzo solo e familiarissimo. Ricordatevelo: ci torniamo nel modulo 6, quando vedremo come il modello sceglie la parola successiva, ed è una delle radici della regolarizzazione che conoscete bene.

### Terzo prezzo: la cecità alle lettere

Il terzo prezzo sorprende chiunque lo incontri la prima volta. Il modello non vede le lettere dentro un token.

Ripetiamolo, perché è controintuitivo. Quando il tokenizzatore ha trasformato `fu` nel token `fu_`, il modello riceve un numero, l'indice di quel token. Non riceve `f` e `u`. Se il token è `fù` diviso in `f` + `ù_`, riceve due numeri diversi. Le due sequenze, per il modello, non hanno niente in comune: nessuno gli ha detto che `fu` e `fù` differiscono «solo per un accento».

Nel laboratorio vedrete proprio questo. Con il nostro tokenizzatore, `fu` è un token solo, `fù` è `f|ù_`: zero pezzi in comune. `mesa` diventa `m|es|a_`, `messa` diventa `m|essa_`: la differenza di una lettera cambia il modo di tagliare tutta la parola.

Ecco perché i modelli linguistici sono, per un paleografo, stranamente goffi in compiti che a voi sembrano banali: contare le lettere di una parola, accorgersi di una doppia, distinguere `Colleggio` da `Collegio`. Non stanno guardando le lettere. Stanno guardando pezzi, e devono aver imparato in qualche modo, indirettamente, che cosa c'è dentro ciascun pezzo.

### Verifica

<details><summary>Perché, nell'esperimento, la differenza fra diplomatica e interpretativa cresce quando aumentano le fusioni?</summary>

Perché un vocabolario più ricco contiene sempre più parole moderne intere (`avea`, `virtù`, `devozione`), che diventano un token solo; le forme antiche restano spezzate perché le loro coppie di lettere non erano frequenti nel corpus di addestramento.
</details>

<details><summary>Quali sono i tre prezzi dell'essere spezzati in molti token?</summary>

Il costo (si paga e si riempie la finestra di contesto per token), la familiarità (una sequenza di frammenti rari ha una rappresentazione meno stabile di un token frequente) e la cecità alle lettere (il modello vede pezzi, non caratteri).
</details>

<details><summary>Perché per un modello `fu` e `fù` non sono «la stessa parola con un accento in più»?</summary>

Perché il tokenizzatore le trasforma in sequenze di token diverse, che per il modello sono numeri senza alcuna relazione visibile. L'eventuale legame fra le due forme il modello deve averlo imparato dall'uso, non lo vede.
</details>

### Riepilogo in cinque righe

1. Un tokenizzatore costruito su testo moderno spezza le grafie antiche in più pezzi.
2. Più token vuol dire più costo e meno testo nella stessa finestra di contesto.
3. Una forma spezzata in frammenti rari è rappresentata in modo meno stabile di una forma frequente intera.
4. Il modello non vede le lettere dentro un token: differenze di un carattere possono essere per lui invisibili o, al contrario, enormi.
5. Tutto questo prepara il terreno alla regolarizzazione: la forma moderna è un pezzo solo e familiare, quella antica una fila di pezzi rari.

## Livello 2 · Approfondito

### Le parole una per una

Il laboratorio mette a confronto alcune parole del passo nelle due grafie, con il tokenizzatore a 150 fusioni:

| diplomatica | token | interpretativa | token |
|---|---|---|---|
| `hauea` | 5: h·a·u·e·a_ | `avea` | 3: av·e·a_ |
| `uedeua` | 5: u·ed·e·u·a_ | `vedeva` | 5: v·ed·e·v·a_ |
| `honoratissimi` | 7 | `onoratissimi` | 6 |
| `uirtù` | 4: u·i·r·tù_ | `virtù` | 1 |
| `fù` | 2: f·ù_ | `fu` | 1 |

Notate due cose. La prima: dove la grafia antica aggiunge un carattere (la *h* di `honoratissimi`), il costo è di solito un token in più, perché quel carattere resta isolato. La seconda: dove la grafia antica *sostituisce* un carattere (la `u` di `uirtù`), l'effetto può essere molto più grande, perché impedisce a tutta la parola di essere riconosciuta come un pezzo del vocabolario: `virtù` è 1 token, `uirtù` 4.

Il laboratorio vi fa anche cercare le parole più costose della diplomatica, e il risultato è istruttivo: in testa ci sono `fanciullezza` (9 token), `trattenimenti` (8), `concettione` (7). Ma `fanciullezza` è anche nel corpus di addestramento! Ci compare una volta. E una volta non basta: il BPE salda le coppie frequenti, non le parole presenti. È il motivo per cui un nome proprio raro, anche se un modello lo ha «visto», resta spezzato in tanti pezzi.

### Il rapporto token per parola

La misura che abbiamo usato, token per parola, ha un nome nella letteratura: **fertilità** (*fertility*) del tokenizzatore. Una fertilità vicina a 1 vuol dire che quasi ogni parola è un token; una fertilità alta vuol dire che le parole sono spezzate in molti pezzi. Gli studi che hanno confrontato molte lingue mostrano che la fertilità dei tokenizzatori multilingui è più bassa per l'inglese e più alta per le lingue meno rappresentate nel corpus di addestramento, e che a una fertilità alta tendono ad associarsi prestazioni peggiori.

Per voi è una misura semplice e utile. Se avete accesso a uno strumento che conta i token per il modello che usate, potete misurare la fertilità di una carta diplomatica e della stessa carta interpretativa, e sapere quanto vi costa la differenza. Il laboratorio, al passo 5, vi guida.

### Nel vostro lavoro: tre errori del log letti con gli occhi del tokenizzatore

Le [note editoriali](REPO:data/trascrizioni/A31_note-editoriali.md) di A 31 registrano errori che ora potete leggere in modo nuovo.

**`fù` per `fu`.** A cc. 3v-4r il testimone ha «fu sempre diuotissima» senza accento accanto a «fù mesa» accentato nella stessa facciata. Le note registrano che `fù` per `fu` «lo fanno tutte e quattro le passate dei due modelli». Per il modello le due forme non sono «la stessa parola con o senza accento»: sono sequenze di token diverse, e quella che ha appena visto nella stessa pagina, accentata, gli rende più probabile ripetere la stessa sequenza. Il modello non ha «dimenticato» l'accento: non lo ha mai visto come accento.

**`Colleggio` ridotto a `Collegio`.** Le note registrano che lo stesso modello ha ridotto la geminata due volte nella stessa unità, al livello A leggendo dall'immagine (`A-044`) e al livello B applicando la norma (`B-012`). Una `g` in più, per un paleografo, è un dettaglio visibile a occhio nudo. Per il modello è la differenza fra una sequenza di pezzi rara e una sequenza familiare. La cecità alle lettere e la spinta verso il familiare lavorano insieme.

**`segno` per `segne`.** A c. 4r il testimone ha `segne`, forma che l'editore ha fissato come medio-dialettale e non come errore; le note registrano che un modello la normalizza in `segno` «stabilmente, due volte su due». Nel nostro tokenizzatore `segne` è `se|gn|e_` e `segno` è `se|gn|o_`: differiscono per un solo pezzo finale, e uno dei due finali è enormemente più frequente dell'altro in quella posizione.

Attenzione: queste sono spiegazioni plausibili, coerenti con il funzionamento dei tokenizzatori, non dimostrazioni. Non conosciamo nei dettagli i tokenizzatori dei modelli usati per A 31, e la regolarizzazione ha anche altre cause, che vedremo nei moduli 5 e 6. Ma la conclusione pratica regge comunque, ed è quella a cui le note arrivano per altra strada: i controlli sui singoli caratteri vanno affidati a strumenti che lavorano carattere per carattere, come il calcolo del tasso d'errore sui caratteri (modulo 10), e all'occhio dell'editore.

### Verifica

<details><summary>Perché `uirtù` costa 4 token e `virtù` 1, mentre `honoratissimi` costa solo un token più di `onoratissimi`?</summary>

Perché la `h` iniziale di `honoratissimi` è un carattere aggiunto, che resta isolato, mentre il resto della parola viene tagliato come la forma moderna. La `u` di `uirtù` invece sostituisce un carattere e impedisce di riconoscere la parola intera `virtù`, che nel vocabolario è un token solo.
</details>

<details><summary>Che cos'è la fertilità di un tokenizzatore?</summary>

Il numero medio di token per parola su un dato testo. Più è alta, più le parole sono spezzate in molti pezzi.
</details>

<details><summary>Perché `fanciullezza` costa 9 token anche se compare nel corpus di addestramento?</summary>

Perché compare una volta sola, e il BPE fonde le coppie frequenti, non le parole presenti: con 150 fusioni le coppie di `fanciullezza` non sono abbastanza frequenti da essere saldate.
</details>

## Livello 3 · Esperto

### Fertilità e prestazioni: che cosa dice la ricerca

Rust e altri (2021) hanno confrontato modelli monolingui e il modello multilingue mBERT su molte lingue, e hanno trovato che una parte della differenza di prestazioni si spiega con il tokenizzatore: sostituire il tokenizzatore multilingue con uno monolingue, a parità del resto, migliora i risultati per diverse lingue. Petrov e altri (2023) hanno misurato quanti token servono per esprimere lo stesso contenuto, su testi paralleli, con i tokenizzatori di vari modelli commerciali e aperti, e hanno trovato differenze fra lingue che in alcuni casi superano di un ordine di grandezza quelle dell'inglese. Ne discendono tre forme di svantaggio: costo, latenza e quantità di contesto utilizzabile.

Due precisazioni di metodo. La fertilità si misura su un testo e per un tokenizzatore: non esiste «la fertilità dell'italiano antico». E il confronto onesto si fa su contenuto parallelo, come abbiamo fatto noi con diplomatica e interpretativa della stessa carta, non su testi diversi.

### Che cosa sa il modello delle lettere dentro i token

Se il modello non vede i caratteri, come fa a fare lo spelling di una parola, quando glielo chiedete? Lo fa male, ma spesso lo fa. La spiegazione è che l'informazione sui caratteri entra indirettamente nell'embedding: durante l'addestramento il modello ha visto testi in cui le parole sono scritte lettera per lettera, liste di rime, giochi di parole, errori di battitura corretti. Kaushal e Mahowald (2022) hanno mostrato che dagli embedding di diversi modelli si può prevedere, meglio del caso, se un token contiene una certa lettera: l'informazione c'è, ma è imperfetta e distribuita in modo diseguale.

Per un compito come il vostro questo significa che le distinzioni grafiche fini (geminate, accenti, `u`/`v`, maiuscole) non sono mai «garantite» dalla rappresentazione: dipendono da quanto il modello ha potuto imparare, indirettamente, sui pezzi coinvolti. Nei modelli multimodali che leggono l'immagine del manoscritto (modulo 6) il problema si sposta ma non sparisce: la lettura parte dai pixel, ma l'uscita è comunque una sequenza di token.

### Il caso dei numeri e delle date

Un esempio che vi riguarda da vicino. I tokenizzatori trattano le cifre in modi diversi: alcuni tagliano i numeri a gruppi di cifre secondo la frequenza, altri li dividono cifra per cifra. Una data come `1534` (l'anno di nascita della Madre a c. 1r) può essere un token solo, due token di due cifre o quattro token di una cifra, a seconda del modello. Questo ha conseguenze documentate sulle capacità aritmetiche dei modelli, e una conseguenza pratica per voi: nelle note di A 31 la cifra 4 di `1534` corregge una 9 precedente, un dato che si accerta sull'originale e non si delega.

### Letture del livello 3

- Rust e altri, *How Good is Your Tokenizer? On the Monolingual Performance of Multilingual Language Models*, ACL 2021.
- Petrov e altri, *Language Model Tokenizers Introduce Unfairness Between Languages*, NeurIPS 2023.
- Kaushal e Mahowald, *What do tokens know about their characters and how do they know it?*, NAACL 2022.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Andrej Karpathy, *Let's build the GPT Tokenizer* (YouTube, 2024), la parte iniziale in cui elenca i problemi causati dalla tokenizzazione | 25 min | la lista dei comportamenti strani dei modelli che dipendono dal tokenizzatore | quali di quei problemi riconoscete negli errori di A 31? |
| 2 | Petrov e altri, 2023, introduzione e figure principali | 40 min | il confronto della lunghezza in token dello stesso testo in lingue diverse | in quale posizione si trova l'italiano rispetto all'inglese? |
| 3 | Uno strumento online di conteggio dei token di un fornitore | 20 min | la stessa carta di A 31, diplomatica e interpretativa | quale delle due costa di più, e di quanto in percentuale? |
| 4 | Le [note editoriali](REPO:data/trascrizioni/A31_note-editoriali.md) di A 31, sezioni sull'unità cc. 3v-4r | 30 min | gli errori su `fu`/`fù`, `segne`, `mesa` | quali di questi errori riguardano un solo carattere? |
| 5 | Kaushal e Mahowald, 2022, introduzione e risultati | 40 min | come si misura che cosa un token «sa» dei suoi caratteri | i risultati vi rassicurano o vi preoccupano per la trascrizione diplomatica? |

## Percorsi trasversali che passano da qui

- **Capire perché il modello regolarizza e allucina** (moduli 3, 4, 5, 6, 12): qui si vede la prima ragione meccanica per cui la forma moderna è «più facile» per il modello di quella antica; nel modulo 6 vedremo come questa facilità diventa probabilità.
- **Dal manoscritto al modello** (moduli 3, 4, 6): la cecità alle lettere è il punto in cui la rappresentazione del modello si allontana di più dallo sguardo del paleografo.
- **L'AI in un progetto di ricerca** (moduli 3, 8, 11, 12): la fertilità è la variabile che trasforma una stima di pagine in una stima di costo.

## Laboratorio 3.3 · Quanto costa la diplomatica

**Che cosa vi serve**: Python 3; per il passo 5, facoltativo, l'accesso allo strumento di conteggio dei token di un fornitore. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Copiate il programma in un file `costo.py` ed eseguitelo. I tre testi vengono dalla [diplomatica](REPO:data/trascrizioni/A31_diplomatica.md) e dalla [interpretativa](REPO:data/trascrizioni/A31_interpretativa.md), senza i segni di riga e di carta; nella diplomatica `Vin` e `cenzo` sono riuniti per rendere i due testi confrontabili parola per parola.

```python
# Quanto costa la grafia antica? Un tokenizzatore BPE addestrato su testo in grafia
# normalizzata (interpretativa di A 31, cc. 2r-4r) viene applicato a un brano che non ha
# mai visto (cc. 1v-2r), una volta in diplomatica e una volta in interpretativa.
from collections import Counter

N_FUSIONI = 150

addestramento = """La sorella si chiamò Laurea, e si maritò con un gentil uomo par suo chiamato Francesco La Croce, fu donna di molte virtù, ed ebbe tre figli maschi, e due femine, il primo fu fratre cappuccino, chiamato fra Urbano di Palermo famosissimo predicatore, il quale fece una molto aspra, ed esemplare vita, morì santamente. Il secondo per nome Giovan Luigi La Croce entrò nella Compagnia di Gesù, fu buon predicatore, governò, e servì a Dio nostro Signore sino alla morte. Il terzo fu prete secolare, di gran bontà, di vita molto ritirata e da tutti stimato per un buon servo di Dio chiamato don Francesco La Croce. Una delle dette femine si maritò, e fu donna molto virtuosa e l'altra si fece monaca nel monasterio dell'Immaculata Concezione, e si chiamò suoro Benedetta La Croce, la quale stando in compagnia d'una zia tanto santa, s'investì ben presto delle sue virtù, e fu donna di tanto spirito, e prudenza, tant'osservante, e zelante della disciplina religiosa, che la sua buona zia se ne serviva spesso per superiora, se ben contra sua voglia per la sua grande umiltà, avea in quell'offizio sì grande attitudine, e destrezza che si faceva amare, e temere di tutte le monache, doppo la morte della zia, fu eletta per abbadessa del detto monasterio di tutte le monache, e fu la prima abbadessa triennale. Governò con grandissima prudenza, dando a tutte buonissimo esempio di ogni virtù, e mantenne il monasterio in grandissima osservanza. Passò di questa vita un anno ed un mese in circa doppo di essere stata fatta abbadessa, con grandissimo sentimento, e pianto di tutte le monache, avendo perso in sì breve tempo una superiora di tante buone qualità, che avea sempre imitato tutte le virtù della sua buona, e santa zia. Ma tornamo a seguire la vita della nostra veneranda madre, quello che della sua fanciullezza, e gioventù, e della vita, che fece nel secolo, e come entrò a fondare il monasterio del Riglione. Si ha avuto notizia da un sommario della vita e morte di essa venerabil madre scritto a mano in lingua latina dal reverendo padre Francesco Riata della Compagnia di Gesù, quale tenino nelli scritti della Casa Professa di essa Compagnia nella città di Palermo; dice come nelli primi anni della sua infancia diede segne della futura santità che Dio ci avea di dare. Essendo etiam in quella età molto devota, umile, modesta, obediente, tutti li suoi giuochi erano in fare alterine, e fare altre cose di devozione, fu sempre divotissima della Beata Vergine."""

diplomatica = """si chiamò Giulia, e fù alleuata nel tempo della sua fanciullezza con gran cura del timor di Dio, e si uedeua sin dà quella tenera età La buona riuscita, che hauea dà fare, perche fù sempre notata in Lei una grauità senile, et un senno, che s'auanzaua sopra L'ordinario di quell'età fuggiua i giuochi, et altri trattenimenti puerili, e spesso La trouauano ritirata in qualche cantone della Casa, che faceua oratione, ò uero occupata in fare altaretti, ò altre cose di deuotione. Hebbe quattro fratelli, et una sorella, li fratelli si chiamarono il primo Pietro, il 2(ond)o Carlo, il 3(z)o Vincenzo, et il 4(t)o Stefano. li tre primi entrarono nella Compagnia di Gesù. doue uissero, e morirono con fama di molta Santità, e dottrina, poiche Li dui primi furono buonissimi Predicatori, et il terzo fù dottissimo, di uita innocentissima, e nella sua Religione hebbe alcuni gouerni de principali. Stefano poi si casò; fù gentil'huomo di buone e rare uirtù, à cui la Città di Palermo diede honoratissimi carichi, e mentre uisse, fù sempre Protettore del Monasterio dell'Immaculata Concettione."""

interpretativa = """si chiamò Giulia, e fu allevata nel tempo della sua fanciullezza con gran cura del timor di Dio, e si vedeva sin da quella tenera età la buona riuscita, che avea da fare, perché fu sempre notata in lei una gravità senile, ed un senno, che s'avanzava sopra l'ordinario di quell'età. Fuggiva i giuochi, ed altri trattenimenti puerili, e spesso la trovavano ritirata in qualche cantone della casa, che faceva orazione, overo occupata in fare altaretti, o altre cose di devozione. Ebbe quattro fratelli, ed una sorella. Li fratelli si chiamarono il primo Pietro, il secondo Carlo, il terzo Vincenzo, ed il quarto Stefano. Li tre primi entrarono nella Compagnia di Gesù, dove vissero, e morirono con fama di molta santità, e dottrina, poiché li dui primi furono buonissimi predicatori, ed il terzo fu dottissimo, di vita innocentissima, e nella sua religione ebbe alcuni governi de principali. Stefano poi si casò; fu gentil uomo di buone e rare virtù, a cui la città di Palermo diede onoratissimi carichi, e mentre visse, fu sempre protettore del monasterio dell'Immaculata Concezione."""

def parole(t):
    for segno in ",.;:()":
        t = t.replace(segno, "")
    return t.lower().replace("'", " ").split()

def coppie(corpus):
    c = Counter()
    for seq, n in corpus.items():
        for a, b in zip(seq, seq[1:]):
            c[(a, b)] += n
    return c

def fondi_seq(seq, coppia):
    s, i = [], 0
    while i < len(seq):
        if i < len(seq) - 1 and (seq[i], seq[i + 1]) == coppia:
            s.append(seq[i] + seq[i + 1]); i += 2
        else:
            s.append(seq[i]); i += 1
    return tuple(s)

corpus = Counter(tuple(p) + ("_",) for p in parole(addestramento))
regole = []
for _ in range(N_FUSIONI):
    c = coppie(corpus)
    if not c:
        break
    migliore = c.most_common(1)[0][0]
    regole.append(migliore)
    corpus = Counter({fondi_seq(s, migliore): n for s, n in corpus.items()})

def tokenizza(parola):
    seq = tuple(parola) + ("_",)
    for r in regole:
        seq = fondi_seq(seq, r)
    return seq

for nome, testo in [("diplomatica", diplomatica), ("interpretativa", interpretativa)]:
    p = parole(testo)
    n_tok = sum(len(tokenizza(w)) for w in p)
    print(f"{nome:15s} parole {len(p):3d}   token {n_tok:4d}   token per parola {n_tok / len(p):.2f}")

print("\nla stessa parola nelle due grafie:")
for antica, moderna in [("hauea", "avea"), ("uedeua", "vedeva"), ("deuotione", "devozione"),
                        ("honoratissimi", "onoratissimi"), ("uirtù", "virtù"), ("fù", "fu")]:
    a, m = tokenizza(antica), tokenizza(moderna)
    print(f"{antica:14s} {len(a)} token {'|'.join(a):28s} {moderna:13s} {len(m)} token {'|'.join(m)}")
```

Dovete ottenere esattamente questo:

```
diplomatica     parole 183   token  559   token per parola 3.05
interpretativa  parole 182   token  528   token per parola 2.90

la stessa parola nelle due grafie:
hauea          5 token h|a|u|e|a_                   avea          3 token av|e|a_
uedeua         5 token u|ed|e|u|a_                  vedeva        5 token v|ed|e|v|a_
deuotione      6 token de|u|o|ti|on|e_              devozione     6 token de|vo|z|i|on|e_
honoratissimi  7 token h|on|or|a|ti|ssim|i_         onoratissimi  6 token on|or|a|ti|ssim|i_
uirtù          4 token u|i|r|tù_                    virtù         1 token virtù_
fù             2 token f|ù_                         fu            1 token fu_
```

Domanda: perché le parole sono 183 nella diplomatica e 182 nell'interpretativa?

<details><summary>Risposta</summary>

Per `ò uero`, due parole nella diplomatica, che nell'interpretativa diventa `overo`, una parola sola. È l'unica differenza nel conteggio: tutte le altre parole si corrispondono una a una (anche `gentil'huomo` e `gentil uomo` contano due parole ciascuna, perché la funzione `parole` divide sull'apostrofo). Piccole differenze di questo tipo sono inevitabili: per questo confrontiamo i token *per parola* e non i totali.
</details>

### Passo 2. Fate crescere il vocabolario

Cambiate `N_FUSIONI = 150` in 300, eseguite, poi in 600. Le prime due righe devono diventare, con 300:

```
diplomatica     parole 183   token  473   token per parola 2.58
interpretativa  parole 182   token  430   token per parola 2.36
```

e con 600:

```
diplomatica     parole 183   token  420   token per parola 2.30
interpretativa  parole 182   token  370   token per parola 2.03
```

Calcolate la differenza percentuale nei due casi. Domanda: con 600 fusioni, quanti token costano `hauea` e `avea`?

<details><summary>Risposta</summary>

`hauea` costa ancora 5 token, `avea` uno solo (`avea_`). La differenza percentuale passa da circa il 9% (2,58 contro 2,36) a circa il 13% (2,30 contro 2,03). Le forme antiche non beneficiano dell'aumento del vocabolario, perché le loro coppie non sono frequenti nel corpus modernizzato.
</details>

### Passo 3. Una lettera di differenza

Rimettete `N_FUSIONI = 150` e aggiungete in fondo:

```python
print("\nuna lettera di differenza:")
for a, b in [("colleggio", "collegio"), ("segne", "segno"), ("mesa", "messa"), ("fù", "fu")]:
    ta, tb = tokenizza(a), tokenizza(b)
    comuni = sum(1 for x, y in zip(ta, tb) if x == y)
    print(f"{a:10s} {'|'.join(ta):22s} {b:9s} {'|'.join(tb):22s} token identici in testa: {comuni}")
```

Dovete ottenere:

```
una lettera di differenza:
colleggio  co|l|l|e|g|g|io_       collegio  co|l|l|e|g|io_         token identici in testa: 5
segne      se|gn|e_               segno     se|gn|o_               token identici in testa: 2
mesa       m|es|a_                messa     m|essa_                token identici in testa: 1
fù         f|ù_                   fu        fu_                    token identici in testa: 0
```

Domanda: quale delle quattro coppie è la più «lontana» per il modello, e quale per un paleografo?

<details><summary>Risposta</summary>

Per il modello la più lontana è `fù`/`fu`: nessun token in comune. Per un paleografo è forse la più vicina: lo stesso segno con o senza accento. `colleggio`/`collegio` invece condividono cinque pezzi: qui il nostro tokenizzatore, che non conosce nessuna delle due forme, le taglia quasi lettera per lettera, e la differenza resta visibile. Con un tokenizzatore commerciale, che conosce `collegio` come parola frequente, la situazione potrebbe essere opposta.
</details>

### Passo 4. Le parole più care

Aggiungete ancora in fondo:

```python
print("\nle parole più care della diplomatica:")
care = sorted(set(parole(diplomatica)), key=lambda w: -len(tokenizza(w)))
for w in care[:6]:
    print(f"{w:16s} {len(tokenizza(w))} token  {'|'.join(tokenizza(w))}")
```

Le ultime righe devono essere:

```
le parole più care della diplomatica:
fanciullezza     9 token  f|an|ci|u|l|l|e|z|za_
trattenimenti    8 token  t|r|at|t|en|im|en|ti_
principali       7 token  p|r|in|ci|p|al|i_
protettore       7 token  p|ro|t|e|t|t|ore_
dottrina         7 token  d|o|t|t|r|in|a_
concettione      7 token  con|c|e|t|ti|on|e_
```

Domanda: queste parole sono care perché sono antiche?

<details><summary>Risposta</summary>

In gran parte no: `fanciullezza`, `trattenimenti`, `principali` sono identiche nelle due grafie, e sono care perché lunghe e rare nel corpus di addestramento. Solo `concettione` è cara anche per la grafia. È un'avvertenza di metodo: il costo in token dipende da molte cose insieme (lunghezza, rarità, grafia), e per isolare l'effetto della grafia serve il confronto su testo parallelo del passo 1.
</details>

### Passo 5. Con un tokenizzatore vero (facoltativo)

Se avete accesso a uno strumento di conteggio dei token di un fornitore (alcuni lo offrono come pagina web, altri come funzione della loro API), contate i token di c. 1v nella diplomatica e nella interpretativa, così come le trovate nei file del repository. Calcolate la fertilità di ciascuna, dividendo i token per il numero di parole, e annotate nome del modello e data.

<details><summary>Che cosa aspettarsi</summary>

Ci si aspetta che la diplomatica costi più token per parola dell'interpretativa, per la `u` consonantica, la *h* etimologica, i nessi latinizzanti, gli accenti e le abbreviazioni fra tonde. Di quanto, dipende dal tokenizzatore: non c'è un numero «giusto» da trovare. Conservate il dato con il nome del modello: è il primo mattone di una stima di costo per l'edizione intera, e varrà solo per quel tokenizzatore.
</details>
