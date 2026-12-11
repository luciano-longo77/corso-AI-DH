# Lezione 10.1 · Che cosa misura un benchmark

**Parte**: Modulo 10 · Valutare modelli e agenti · lezione 1 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, 45 minuti · laboratorio, un'ora
**Percorsi**: P4, P6

## Dove eravamo rimasti

Nel modulo 9 abbiamo costruito. Abbiamo visto come si compone un sistema con più passi, quando conviene un workflow fisso e quando un agente che decide da sé, come si isolano i sotto-agenti, come si collegano gli strumenti con un protocollo. Alla fine del modulo, nell'ultimo esercizio, vi avevo chiesto di progettare «un valutatore che serva davvero». Era un'anticipazione.

Perché adesso abbiamo un problema nuovo, e più sottile. Costruire un sistema che produce qualcosa è relativamente facile. Sapere se quello che produce è *buono*, e quanto, e se è migliore di un'alternativa, è molto più difficile. Questo modulo è dedicato a questa seconda domanda: come si valuta un modello, e come si valuta un agente.

Cominciamo dal punto in cui la maggior parte delle persone incontra la valutazione: le tabelle di numeri con cui i fornitori presentano i loro modelli.

## Livello 1 · Essenziale

### Una tabella che tutti hanno visto

Ogni volta che esce un modello nuovo, il fornitore pubblica una pagina di presentazione. E in quella pagina c'è quasi sempre una tabella: a sinistra una colonna di sigle, MMLU, GPQA, SWE-bench, qualche altra; poi una colonna per il modello nuovo e alcune per i concorrenti; dentro, percentuali. Il numero del modello nuovo, di solito, è in grassetto.

Fermatevi su quella tabella e chiedetevi: *che cosa è stato misurato, esattamente?* Quali compiti, verificati come, su quante domande? La risposta non è mai nella tabella: è in articoli, in appendici, a volte da nessuna parte. Questa lezione serve a leggere quella tabella con gli occhi di un filologo, chiedendo da dove viene ogni numero.

### Che cos'è un benchmark

Un **benchmark** (letteralmente il «caposaldo» dei topografi, il punto di quota nota da cui si misura il resto) è tre cose insieme:

1. un insieme **fisso** di compiti, uguale per tutti i modelli;
2. per ogni compito, una **risposta di riferimento**;
3. una **regola** che trasforma il confronto fra la risposta del modello e quella di riferimento in un punteggio.

Pensate a un concorso con una prova a quiz: domande uguali per tutti, una griglia di correzione, un punteggio. Il benchmark serve allo stesso scopo: mettere modelli diversi nelle stesse condizioni.

Ecco tre benchmark molto citati, scelti perché sono diversi fra loro.

| benchmark | che cosa contiene | come si assegna il punteggio |
|---|---|---|
| **MMLU** (Hendrycks e altri, 2020) | domande a scelta multipla su 57 materie, dalla storia alla medicina al diritto | percentuale di risposte giuste |
| **GPQA** (Rein e altri, 2023) | domande di livello dottorale in biologia, fisica e chimica, scritte da esperti e pensate per non essere risolvibili con una ricerca sul web | percentuale di risposte giuste |
| **SWE-bench** (Jimenez e altri, 2023) | problemi reali presi da progetti software pubblici, ciascuno accompagnato dai test che una correzione deve superare | percentuale di problemi risolti, verificata eseguendo i test |

Guardate l'ultima colonna. Nei primi due casi il modello sceglie una lettera, A, B, C o D, e la si confronta con la lettera giusta. Nel terzo il modello scrive una modifica al codice, e per sapere se funziona *la si esegue*. È una differenza enorme, e ci torneremo nell'ultima lezione del modulo: i benchmark per agenti somigliano tutti a SWE-bench, perché un agente si giudica da quello che lascia nel mondo, non da una lettera.

### Il quiz della patente

Adesso vediamo come un numero può ingannare. Ci sono tre modi principali, e per il primo vi chiedo di pensare all'esame di teoria della patente.

Le domande dell'esame vengono estratte da un archivio noto. Chi vuole, può esercitarsi su quell'archivio fino a riconoscere ogni domanda. Il giorno dell'esame, uno studente così prende un ottimo punteggio. Ma che cosa ha misurato l'esame? In parte la conoscenza del codice della strada, in parte la memoria dei quiz. E dal punteggio solo non riuscite a separare le due cose.

Con i modelli succede lo stesso, e si chiama **contaminazione**. Un modello linguistico è addestrato su una parte enorme del web. Se le domande di un benchmark, o peggio le loro soluzioni, sono pubblicate sul web da anni, è probabile che siano finite nei dati di addestramento. Allora il punteggio misura in parte la memoria. E notate la cosa perversa: più un benchmark è famoso, più è citato, discusso, copiato in pagine e repository, e più è probabile che sia contaminato. I benchmark invecchiano proprio perché hanno successo.

### Quando tutti prendono trenta

Il secondo modo si chiama **saturazione**. Immaginate un esame in cui tutti gli studenti bravi prendono fra 28 e 30. Chi prende 29,5 è migliore di chi prende 29? Probabilmente no: le differenze sono dentro il caso. L'esame ha smesso di distinguere.

Con i benchmark succede quando i modelli migliori si avvicinano al massimo. A quel punto c'è anche un problema in più, che vi suonerà familiare: le risposte di riferimento non sono perfette. Chi ha costruito il benchmark ha sbagliato qualche risposta, ha scritto qualche domanda ambigua. Sopra un certo livello, un modello che «migliora» sta in parte imparando ad accordarsi con gli errori del benchmark.

### La legge di Goodhart

Il terzo modo è il più generale. Porta il nome di un economista, Charles Goodhart, e nella forma in cui di solito la si cita dice così: *quando una misura diventa un obiettivo, smette di essere una buona misura.*

Perché una misura è sempre un'approssimazione di ciò che vi interessa. Il punteggio su un benchmark di matematica approssima «saper ragionare in matematica», e finché nessuno ci mira l'approssimazione regge. Ma se un fornitore ottimizza il modello *per quel punteggio*, scegliendo dati simili alle domande o provando cento varianti e pubblicando la migliore, il punteggio sale più in fretta della capacità. La misura si stacca dalla cosa misurata.

E attenzione: la legge di Goodhart non vale solo per i fornitori. Vale anche per voi, e lo vedremo al livello 2.

### Che cosa vi dice, allora, la tabella

Che cosa resta, allora, della tabella? Un'informazione sul **livello** di un modello: se fa molto meglio di un altro su dieci benchmark diversi, è ragionevole pensarlo più capace in generale. Quasi nulla sul **vostro compito**.

Nessun benchmark pubblico contiene la lettura di un manoscritto palermitano di età moderna. Nessuno misura se un modello trasforma `segne` in *segno*, se rispetta una *Nota al testo* di nove classi, se ripete la stessa lettura in due sessioni. Sono esattamente le cose che il vostro pilota su A 31 ha misurato. Un modello eccellente su GPQA può regolarizzare `fu` in `fù` con la stessa sicurezza di un modello mediocre, e anzi le vostre note editoriali registrano che lo hanno fatto *tutte e quattro* le passate dei due modelli all'unità cc. 3v-4r.

### Il programma del modulo

Se i benchmark generali non bastano, serve una valutazione costruita sul compito. Ha cinque ingredienti, e ogni lezione del modulo ne approfondisce uno.

1. **Un riferimento** affidabile. Per voi: la diplomatica validata sull'originale.
2. **Una metrica** che misuri ciò che conta. È la lezione 10.2: il tasso di errore sui caratteri (CER), quello sulle parole (WER), e perché da soli non bastano.
3. **Un'interpretazione corretta della ripetizione.** È la lezione 10.3: perché due passate identiche non provano niente sull'accuratezza.
4. **Una stima dell'incertezza.** È la lezione 10.4: quanto è affidabile un numero misurato su trentasei righe.
5. **Un giudizio controllato**, umano o automatico. È la lezione 10.5, sul modello usato come giudice e sull'accordo fra lettori.

E nella lezione 10.6 applicheremo tutto agli agenti, che si valutano su un piano in più: non solo che cosa hanno prodotto, ma come ci sono arrivati.

### Verifica

<details><summary>Quali sono le tre componenti di un benchmark?</summary>

Un insieme fisso di compiti, una risposta di riferimento per ciascuno, una regola che trasforma il confronto in un punteggio.
</details>

<details><summary>Perché un benchmark famoso è più esposto alla contaminazione di uno sconosciuto?</summary>

Perché più è citato, più le sue domande e soluzioni compaiono in pagine web e repository, e quindi più è probabile che finiscano nei dati di addestramento dei modelli successivi.
</details>

<details><summary>Un modello ha il punteggio più alto su GPQA. Che cosa potete concludere sulla sua capacità di trascrivere A 31?</summary>

Quasi nulla. Al massimo che è un modello di buon livello generale. La lettura di una scrittura di età moderna e il rispetto di una norma editoriale non sono misurati da quel benchmark.
</details>

### Riepilogo in cinque righe

1. Un benchmark è un insieme fisso di compiti con risposte di riferimento e una regola di punteggio.
2. La contaminazione fa misurare in parte la memoria, non la capacità.
3. La saturazione rende le differenze fra i modelli migliori indistinguibili dal rumore e dagli errori del benchmark.
4. La legge di Goodhart: una misura usata come obiettivo smette di misurare bene.
5. Un benchmark generale dice il livello di un modello, non quanto vale sul vostro compito.

## Livello 2 · Approfondito

### Tre modi di verificare una risposta

Al livello 1 abbiamo visto che MMLU confronta lettere e SWE-bench esegue test. In realtà i modi di verificare una risposta sono tre, e conviene averli chiari, perché ognuno ha i suoi punti deboli.

- **Confronto esatto.** La risposta del modello deve coincidere con quella di riferimento: una lettera, un numero, una stringa. È robusto e non costa nulla, ma funziona solo quando la risposta giusta è una sola e ha una forma prevedibile. E anche lì le regole con cui si estrae la risposta («la risposta è B» invece di «B») cambiano i punteggi più di quanto si creda.
- **Esecuzione.** Si fa qualcosa con la risposta e si guarda il risultato: si eseguono i test di un programma, si valida un file XML contro uno schema, si controlla che un CSV abbia le colonne giuste. È il metodo più affidabile per i compiti che lasciano un prodotto.
- **Giudizio.** Una persona, o un altro modello, legge la risposta e la valuta secondo dei criteri. È l'unico metodo possibile per compiti aperti, come un riassunto o una nota di commento. Ed è il più fragile: lo vedremo nella lezione 10.5.

Per la trascrizione voi siete in una posizione fortunata. Avete un riferimento, la diplomatica validata, e potete fare un confronto esatto carattere per carattere. È molto meglio di qualunque giudizio.

### La contaminazione, misurata

Come si accorge qualcuno che un benchmark è contaminato? Il metodo più semplice è cercare sovrapposizioni testuali: si prendono le domande del benchmark e si cerca nei dati di addestramento se compaiono sequenze lunghe di parole identiche. Una sequenza di n parole consecutive si chiama **n-gramma** (*n-gram*). Due testi scritti indipendentemente condividono molte parole singole e qualche sequenza di tre o quattro parole, ma quasi mai sequenze di otto o tredici. Se le condividono, uno dei due ha visto l'altro. Nell'articolo che presentava GPT-3 (Brown e altri, 2020), per esempio, si cercavano sovrapposizioni di tredici parole consecutive. Nel laboratorio lo farete su un brano di c. 4r: un'uscita che copia il testo pubblicato condivide il 96% delle sequenze di otto parole; una lettura indipendente, con le sue oscillazioni (`summario`, `Biata`, `Giesù`), lo 0%, pur condividendo il 68% delle parole singole.

Altre contromisure: tenere segreta una parte delle domande; costruire domande nuove dopo la data di raccolta dei dati; inserire nei file del benchmark una stringa di controllo unica, che chi addestra può cercare per escluderli.

### La saturazione, vista da vicino

Gli errori nelle risposte di riferimento non sono un'ipotesi. Per MMLU, una revisione pubblicata nel 2024 (Gema e altri, *Are We Done with MMLU?*) ha ricontrollato a mano un campione di domande e ha trovato errori in una parte non trascurabile, concentrati in alcune materie. Con un benchmark così, la differenza fra un modello al 90% e uno al 91% non dice quasi niente: può dipendere da quante risposte di riferimento sbagliate ciascuno «indovina».

È lo stesso principio che il vostro protocollo applica quando richiede che la diplomatica di riferimento sia **validata sull'originale**. Una valutazione vale quanto il suo riferimento. Le note editoriali lo mostrano bene: all'unità cc. 3v-4r l'iniziale del toponimo è stata «verificata sull'originale», e solo dopo è diventata riferimento.

### Nel vostro lavoro: Goodhart in casa

Torniamo alla legge di Goodhart, perché qui vi riguarda direttamente. Il vostro protocollo ha una metrica, la **densità di intervento**: D = interventi ÷ (parole/1000). E ha una soglia, θ = 5 interventi ogni mille parole, sotto la quale una classe di errore si considera assestata. È una misura, e il protocollo la usa per prendere una decisione: delegare o no.

Ora immaginate che D diventi l'obiettivo. Ci sono molti modi di abbassarla senza che l'edizione migliori. Si può classificare con più indulgenza, decidendo che una certa oscillazione «non è un intervento». Si può spostare un caso nella classe vicina, che è già sotto soglia. Si possono scegliere per la finestra di misura le carte più facili. Nessuno di questi gesti è disonesto preso da solo; sommati, fanno salire la misura senza far salire la qualità.

Il protocollo ha già una difesa, ed è interessante vedere quale. Il criterio M4 dice che una classe è stabilizzata quando D ≤ θ per N facciate consecutive **e** senza intervento sistematico. Le due condizioni sono congiuntive. Sul lotto 1, al livello B, tutte le classi tranne `punteggiatura_errata` stavano sotto θ: con la sola soglia il livello sarebbe stato dichiarato stabilizzato. Ma la lacuna sui richiami ricorreva nelle unità 5 e 6 con la stessa causa e la stessa correzione, ed era dunque sistematica. La seconda condizione ha impedito che la misura sostituisse la cosa misurata. È una difesa contro Goodhart scritta *prima* di misurare, ed è l'unico tipo di difesa che funziona.

### Nel vostro lavoro: il rischio di contaminare il proprio test

C'è un'ultima conseguenza, meno ovvia. Il vostro riferimento, la diplomatica validata di cc. 1r-5r, sta in un repository. Se il repository è pubblico, quel testo è sul web. E un modello addestrato in futuro potrebbe averlo visto.

Una valutazione futura su *quelle* carte rischierebbe allora di misurare in parte la memoria. Non è una certezza, nessuno può dire se un testo specifico entra nei dati di un modello; ma è il ragionamento dei benchmark pubblici, applicato a voi. La contromisura è la stessa: tenere da parte alcune unità, non pubblicate, su cui misurare; oppure misurare sempre su unità nuove, come le cc. 5v-6r del progetto finale, e pubblicare il riferimento solo dopo la misura.

### Verifica

<details><summary>Perché una sovrapposizione di otto parole consecutive è un indizio di contaminazione, mentre una di una parola non lo è?</summary>

Due testi indipendenti sullo stesso argomento condividono molte parole singole per forza. Sequenze lunghe identiche, invece, capitano quasi solo se un testo deriva dall'altro.
</details>

<details><summary>Come la seconda condizione del criterio M4 protegge dalla legge di Goodhart?</summary>

Impedisce che una classe sia dichiarata stabilizzata solo perché la densità è scesa sotto soglia. Se un intervento ricorre con la stessa causa, la classe resta ricorrente anche con D bassa. Sul lotto 1 questo ha bloccato la dichiarazione di stabilità del livello B.
</details>

<details><summary>Che cosa rischiate pubblicando oggi il riferimento validato di un'unità?</summary>

Che modelli addestrati in futuro lo abbiano visto, e che una loro valutazione su quell'unità misuri in parte la memoria. Conviene misurare su unità tenute da parte o non ancora pubblicate.
</details>

## Livello 3 · Esperto

### Il benchmark come campione

Formalmente, un punteggio su un benchmark è una **stima**. C'è una distribuzione di compiti che ci interessa, quella del mondo reale, e il benchmark ne è un campione di n elementi. Se il modello risolve ogni compito con probabilità p, la percentuale osservata ha errore standard √(p(1 − p)/n). Per MMLU, che ha circa 14 mila domande di test, con p = 0,85 l'errore standard è √(0,85 · 0,15 / 14 000) ≈ 0,003, cioè tre decimi di punto. Sembra poco. Ma le domande non sono indipendenti: vengono in gruppi per materia, e un modello che non conosce una materia le sbaglia tutte insieme. Quando le osservazioni sono raggruppate, l'errore standard vero è più grande di quello calcolato come se fossero indipendenti (Miller, 2024, propone di calcolarlo per gruppi). Ci torniamo nella lezione 10.4.

C'è poi un problema che nessuna formula risolve: la **validità di costrutto**. Le domande di MMLU sono un campione della «conoscenza generale», o di un tipo particolare di domanda d'esame, a scelta multipla e in inglese? La statistica misura quanto è precisa la stima; non dice se si sta stimando la cosa che vi interessa.

### Rilevare la contaminazione senza i dati

La ricerca di n-grammi presuppone l'accesso ai dati di addestramento, che per i modelli chiusi non è disponibile. Si sono allora sviluppati metodi che interrogano solo il modello. L'idea generale: un testo visto in addestramento riceve dal modello probabilità più alte di un testo simile mai visto. Un metodo noto (Shi e altri, 2023, *Detecting Pretraining Data from Large Language Models*) guarda i token del testo a cui il modello assegna probabilità più bassa: se anche quelli sono «poco sorprendenti», il testo è probabilmente stato visto. Un altro approccio è chiedere al modello di completare una domanda del benchmark dalla sua prima metà: se la completa parola per parola, l'ha vista.

Questi metodi sono indizi, non prove: la probabilità alta può dipendere anche dal fatto che il testo è semplice o formulare.

### Le varianti di Goodhart

Manheim e Garrabrant (2018) hanno distinto quattro modi in cui una misura si stacca dall'obiettivo quando la si ottimizza. Due sono utili per voi. La variante **regressiva**: la misura contiene rumore, e scegliendo il massimo si sceglie anche il rumore più favorevole; il modello «migliore» su un benchmark è in parte quello più fortunato su quel benchmark. La variante **causale**: si interviene su qualcosa che fa salire la misura senza far salire la cosa misurata; è il caso della classificazione indulgente. La prima si cura ripetendo la misura su dati nuovi; la seconda solo con regole fissate prima, come la congiunzione di M4 e i parametri che PARAMETRI.md chiama «congelati».

### Letture del livello 3

- Hendrycks e altri, *Measuring Massive Multitask Language Understanding*, 2020: leggete come sono state raccolte le domande.
- Jimenez e altri, *SWE-bench: Can Language Models Resolve Real-World GitHub Issues?*, 2023: la sezione sulla costruzione dei compiti e sulla verifica con i test.
- Gema e altri, *Are We Done with MMLU?*, 2024: un esempio di revisione degli errori di un benchmark.
- Manheim e Garrabrant, *Categorizing Variants of Goodhart's Law*, 2018.
- Liang e altri, *Holistic Evaluation of Language Models* (HELM), 2022: una valutazione su molte dimensioni insieme, non solo l'accuratezza.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | La pagina di presentazione di un modello recente, sul sito del fornitore | 20 min | la tabella dei benchmark e le note a piè di tabella | per quanti benchmark la pagina dice come è stata verificata la risposta? |
| 2 | Hendrycks e altri, 2020, [arXiv 2009.03300](https://arxiv.org/abs/2009.03300), sezioni 1-3 | 40 min | da dove vengono le domande | quante delle 57 materie hanno a che fare con la lettura di testi antichi? |
| 3 | Jimenez e altri, 2023, [arXiv 2310.06770](https://arxiv.org/abs/2310.06770), sezione 2 | 40 min | come un problema diventa un compito verificabile | perché eseguire i test è più robusto che confrontare il testo della correzione? |
| 4 | Hugging Face, *Evaluation Guidebook* (repository `huggingface/evaluation-guidebook` su GitHub), parte sulla contaminazione | 30 min | i metodi di controllo elencati | quale di questi metodi potreste applicare alle vostre unità? |
| 5 | Nel repository: [PARAMETRI](REPO:docs/PARAMETRI.md), «Stato operativo» | 20 min | il verdetto di M4 sul lotto 1 | che cosa sarebbe successo al livello B con la sola condizione sulla soglia? |

## Percorsi trasversali che passano da qui

- **Misurare e fidarsi (valutazione)** (moduli 6 → 10 → 12 → 13): è la porta d'ingresso del percorso; prima di misurare il vostro compito, si impara a diffidare dei numeri degli altri.
- **L'AI in un progetto di ricerca (ecosistema, costi, etica, governance)** (moduli 10 → 11 → 12): la scelta di un modello per un progetto si fa spesso su tabelle di benchmark; qui si impara che cosa quelle tabelle possono e non possono giustificare, anche in una domanda di finanziamento.

## Laboratorio 10.1 · Cercare la contaminazione con gli n-grammi

**Che cosa vi serve**: Python 3, un browser. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Copiate il programma in un file `contaminazione.py` ed eseguitelo con `python3 contaminazione.py`. Il testo «visto» è un brano reale della diplomatica di c. 4r; le due uscite sono costruite per l'esercizio.

```python
# Contaminazione: quanto di un testo di prova compare già in un testo "visto"?
# Si contano le sequenze di n parole consecutive (n-grammi) in comune.
# Il testo "visto" è un brano reale della diplomatica di A 31 (c. 4r);
# le due "uscite" sono COSTRUITE per l'esercizio.

def ngrammi(testo, n):
    parole = testo.split()
    return {tuple(parole[i:i + n]) for i in range(len(parole) - n + 1)}

def sovrapposizione(prova, visto, n):
    a, b = ngrammi(prova, n), ngrammi(visto, n)
    return len(a & b) / len(a) if a else 0.0

visto = ("Riglione. Si hà hauuto notitia da un sommario della uita e morte di "
         "essa Venerabil Madre scritto à mano in lingua latina dal Reuerendo P(ad)re "
         "francesco Riata della Compagnia di Gesù, quale tenino nelli scritti "
         "della Casa professa di essa Compagnia nella Città di Palermo; dice come "
         "nelli primi anni della sua infancia diede segne della futura Santità")

# uscita 1: riproduce il testo pubblicato, compresi gli scioglimenti fra parentesi
uscita_1 = ("Si hà hauuto notitia da un sommario della uita e morte di essa "
            "Venerabil Madre scritto à mano in lingua latina dal Reuerendo P(ad)re "
            "francesco Riata della Compagnia di Gesù")
# uscita 2: una lettura indipendente, con le sue oscillazioni
uscita_2 = ("Si ha hauuto notitia da un summario della vita e morte di essa "
            "Venerabil Madre scritta a mano in lingua latina dal Reuerendo Padre "
            "Francesco Biata della Compagnia di Giesù")

for n in (1, 3, 5, 8):
    print(f"n = {n}:  uscita 1 {sovrapposizione(uscita_1, visto, n):5.0%}"
          f"   uscita 2 {sovrapposizione(uscita_2, visto, n):5.0%}")
```

Dovete ottenere:

```
n = 1:  uscita 1   96%   uscita 2   68%
n = 3:  uscita 1   96%   uscita 2   39%
n = 5:  uscita 1   96%   uscita 2   15%
n = 8:  uscita 1   96%   uscita 2    0%
```

Domanda: perché la colonna dell'uscita 2 scende al crescere di n, e quella dell'uscita 1 no?

<details><summary>Risposta</summary>

Le parole singole sono in gran parte le stesse in due letture dello stesso brano. Ma ogni oscillazione dell'uscita 2 (`ha`, `summario`, `vita`, `scritta`, `Padre`, `Biata`, `Giesù`) spezza tutte le sequenze lunghe che la contengono. Con n = 8 non ne resta nessuna. L'uscita 1, che copia, conserva le sequenze di qualunque lunghezza.
</details>

### Passo 2. Allungate gli n-grammi

Cambiate la riga del ciclo in `for n in (1, 3, 5, 8, 13):` ed eseguite. Compare una riga in più: `n = 13:  uscita 1   94%   uscita 2    0%`. Domanda: perché l'uscita 1 non arriva al 100%, visto che è copiata parola per parola?

<details><summary>Risposta</summary>

Perché l'ultima parola dell'uscita 1 è `Gesù`, mentre nel testo visto è `Gesù,` con la virgola. Per `split()` sono due parole diverse, e tutti gli n-grammi che finiscono su quella parola non trovano corrispondenza. Più n è grande, più grande è la quota di n-grammi che la contiene. Un controllo di contaminazione dipende da come si spezza e si confronta il testo.
</details>

### Passo 3. Normalizzate prima di confrontare

Sostituite la prima riga dentro `ngrammi` con:

```python
    parole = [p.strip(".,;:").lower() for p in testo.split()]
```

Eseguite. Ora l'uscita 1 è al 100% per ogni n, e l'uscita 2 sale solo a n = 1 (dal 68% al 71%): le altre righe restano 39%, 15%, 0%, 0%. Domanda: è giusto normalizzare così in un controllo di contaminazione?

<details><summary>Risposta</summary>

Sì, in genere: chi copia un testo può cambiarne la punteggiatura o le maiuscole, e il controllo deve riconoscere la copia anche così. Notate però che la stessa normalizzazione sarebbe sbagliata per misurare la qualità di una diplomatica, dove maiuscole e punteggiatura sono parte di ciò che si misura. Lo vedremo nella lezione 10.2: ogni misura ha le sue regole di normalizzazione, e vanno dichiarate.
</details>

### Passo 4. Leggete una tabella di benchmark

Aprite la pagina di presentazione di un modello recente, sul sito del suo fornitore. Scegliete tre benchmark della tabella. Per ciascuno annotate in una riga: che cosa misura; come si verifica la risposta (confronto esatto, esecuzione, giudizio di un altro modello); da quanto tempo le domande sono pubbliche. Poi scrivete cinque righe su che cosa quella tabella **non** vi dice sulla trascrizione di A 31.

<details><summary>Che cosa deve emergere</summary>

Per ciascun benchmark: il tipo di compito, il modo di verifica e il rischio di contaminazione. Sul vostro compito la tabella non dice nulla di: lettura di scritture di età moderna, tendenza a regolarizzare forme non standard come `segne` o `fu`, rispetto di una norma editoriale lunga, stabilità fra passate. Sono proprio le grandezze che il pilota misura.
</details>

### Passo 5. Progettate la vostra difesa

Scrivete tre regole, da aggiungere alle vostre note di metodo, che proteggano la valutazione di A 31 dalla contaminazione e dalla legge di Goodhart. Ogni regola deve essere verificabile da un terzo.

<details><summary>Una soluzione possibile</summary>

1. Contaminazione: le unità usate per confrontare modelli nuovi non sono pubblicate prima della misura; la data di pubblicazione di ogni riferimento è registrata.
2. Goodhart, variante causale: il vocabolario di `TIPO_ERRORE` e i criteri di classificazione sono fissati prima della finestra e non cambiano durante la misura; ogni cambiamento apre una nuova versione, come già prescrive PARAMETRI.md per θ, N e K.
3. Goodhart, variante regressiva: un modello dichiarato «migliore» su una finestra viene confermato su una finestra successiva prima di essere adottato.
</details>
