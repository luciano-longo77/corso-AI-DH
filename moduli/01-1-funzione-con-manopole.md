# Lezione 1.1 · Il modello è una funzione con delle manopole

**Parte**: Modulo 1 · Imparare dai dati · lezione 1 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, un'ora · laboratorio, un'ora
**Percorsi**: P5, P2

## Dove eravamo rimasti

Da nessuna parte: questa è la prima lezione del corso. Ma non partite da zero. Avete passato mesi a confrontare le passate di Claude e di Gemini su A 31, avete visto `segne` diventare `segno` e `fu` diventare `fù`, avete scritto regole come R9 per impedirlo. Sapete già molto di *che cosa* fanno questi modelli. Questo modulo comincia a spiegare *perché* lo fanno.

La domanda di oggi è la più semplice e la più importante di tutto il corso: quando diciamo che una macchina «impara», che cosa cambia, esattamente, dentro il programma? La risposta è sorprendentemente modesta. Cambiano dei numeri. Oggi vediamo quali.

## Livello 1 · Essenziale

### Partiamo da una domanda vostra

Immaginate di dover prevedere quanto tempo vi costerà validare la prossima carta di A 31. Non l'avete ancora aperta. Sapete solo quante righe ha.

Che cosa fate? Probabilmente qualcosa del genere: «Ogni riga mi prende un paio di minuti, fra immagine, trascrizione e confronto. In più c'è il tempo fisso di ogni carta: aprire il file, controllare il confine con la carta precedente, guardare il richiamo. Diciamo cinque minuti». E quindi, per una carta di 30 righe: 2 × 30 + 5, cioè 65 minuti.

Fermiamoci su quello che avete appena fatto. Avete costruito un **modello**. Non un modello linguistico, certo, ma un modello nel senso preciso che useremo per tutto il corso: una regola che riceve qualcosa in ingresso (le righe) e restituisce qualcosa in uscita (i minuti). E dentro la regola ci sono due numeri, il 2 e il 5, che esprimono la vostra *teoria* del lavoro.

### Le due manopole

Scriviamolo in forma generale:

minuti = w × righe + b

La lettera `w` è il costo di ogni riga, la `b` il costo fisso della carta. Nel linguaggio dell'apprendimento automatico questi due numeri si chiamano **parametri** (in inglese *parameters*), e spesso anche **pesi** (*weights*), da cui la `w`. La `b` viene da *bias*, che qui non vuol dire pregiudizio: vuol dire semplicemente «spostamento», la quantità che si aggiunge comunque.

Pensate ai parametri come a delle manopole su un pannello. La forma della regola è fissa: moltiplica, poi aggiungi. Ma girando le manopole ottenete teorie diverse. Con `w` = 2 e `b` = 5 avete la teoria di prima. Con `w` = 1,5 e `b` = 15 avete un collega che lavora più in fretta sulle righe ma perde un quarto d'ora a ogni carta per orientarsi. Stessa forma, stessa macchina, comportamento diverso.

Ecco la prima idea chiave della lezione: **un modello di apprendimento automatico è una funzione con dei parametri regolabili.** Tutto il resto, anche il più grande dei modelli linguistici, è una variazione su questo tema.

### Che cosa vuol dire «imparare»

Ora supponete di avere un registro: otto carte già validate, ciascuna con le sue righe e i minuti che vi è costata davvero. Nel laboratorio di oggi c'è un registro di questo tipo, con numeri costruiti per l'esercizio:

| righe | 18 | 20 | 22 | 25 | 28 | 30 | 33 | 36 |
|---|---|---|---|---|---|---|---|---|
| minuti | 44 | 45 | 51 | 55 | 63 | 64 | 73 | 77 |

Provate la teoria del collega veloce, `w` = 1,5 e `b` = 15. Per la carta di 18 righe prevede 42 minuti: veri 44, sbaglia di 2. Per quella di 36 righe prevede 69 minuti: veri 77, sbaglia di 8. In media, su tutte e otto le carte, sbaglia di 4,25 minuti. Provate la vostra teoria, 2 e 5: sbaglia in media di 1,25 minuti. È migliore.

Adesso immaginate di non partire da nessuna teoria. Di provare tante combinazioni di manopole, controllando ogni volta quanto si sbaglia sul registro, e di tenere quella che sbaglia meno. Il programma del laboratorio lo fa: prova 1.681 combinazioni e trova che la migliore, sulla griglia di valori che gli diamo, è `w` = 1,9 e `b` = 9, con un errore medio di 1,12 minuti. Meglio della vostra teoria, che pure era buona.

Questo è **imparare**, nel senso dell'apprendimento automatico (*machine learning*): scegliere i valori dei parametri guardando degli esempi, in modo che il modello sbagli il meno possibile su quegli esempi. Nessuno ha scritto «1,9 minuti a riga». Quel numero è *emerso* dai dati.

### Regole scritte e regole apprese

Fermiamoci, perché qui c'è una differenza che per voi, da filologi, è fondamentale.

La *Nota al testo* del vostro protocollo è un sistema a regole. Le nove classi, da N1 a N9, sono scritte prima dei casi e li governano. Se domani un caso nuovo non rientra in nessuna regola, lo vedete: c'è un buco nella norma, e lo potete chiudere scrivendo una regola nuova. Lo avete fatto davvero: il Prompt B v2.3 aggiunge la regola su quale delle due occorrenze resti testo quando il richiamo ripete una parola intera.

Un modello appreso funziona al contrario. Non c'è nessun testo da cui si possa leggere la regola. C'è solo una lista di numeri, i parametri, che sono stati regolati per spiegare gli esempi. La «regola», se così vogliamo chiamarla, sta nei valori delle manopole. Con due manopole potete ancora leggerla: «1,9 minuti a riga, 9 fissi». Con miliardi di manopole no.

Tenete a mente questa differenza, perché spiega moltissimo di quello che vedete su A 31. Quando Claude scrive `Collegio` per `Colleggio`, non sta applicando una regola «riduci le geminate». Non c'è nessuna regola del genere scritta da nessuna parte. Ci sono numeri che rendono `Collegio` più probabile, perché così andavano le cose negli esempi su cui quei numeri sono stati regolati. Ci torniamo nella lezione 1.6.

### La forma e i valori

C'è un'ultima distinzione, e poi abbiamo il quadro completo.

Nel laboratorio proverete anche un modello più povero: uno che ignora le righe e prevede sempre lo stesso numero di minuti. È come bloccare la manopola `w` a zero. Il migliore di questi modelli prevede 55 minuti per qualunque carta e sbaglia in media di 10,25 minuti. Per quanto lo regoliate, non farà mai meglio, perché la sua *forma* non gli permette di vedere che le carte lunghe costano di più.

La forma della funzione, cioè quali manopole ci sono e come si combinano, si chiama **architettura** (*architecture*). I valori delle manopole sono i **parametri**. L'architettura la sceglie chi progetta il modello, prima di vedere i dati. I parametri li sceglie l'addestramento, guardando i dati. L'architettura decide che cosa il modello *può* imparare; i dati decidono che cosa *impara*.

Un modello linguistico come quelli che usate è esattamente questo, in scala enorme. L'ingresso è una sequenza di pezzi di testo, che chiameremo token nel modulo 3. L'uscita è, per ogni pezzo possibile, la probabilità che venga dopo. L'architettura è il transformer, che vedrete nel modulo 4. E i parametri sono tanti: GPT-3, descritto pubblicamente nel 2020, ne aveva 175 miliardi. Quando si dice che un modello «sa» l'italiano, si intende solo questo: che quei miliardi di manopole sono girate in modo tale che escano continuazioni plausibili dell'italiano.

### Verifica

<details><summary>Nel modello «minuti = w × righe + b», che cosa sono w e b, e che cosa rappresentano?</summary>

Sono i due parametri del modello. `w` è il costo di ogni riga, `b` il costo fisso di ogni carta. Insieme esprimono una teoria del lavoro di validazione.
</details>

<details><summary>Che cosa vuol dire, concretamente, che il modello «ha imparato» w = 1,9?</summary>

Che fra tutte le combinazioni provate, quella con w = 1,9 (e b = 9) è la combinazione che sbaglia meno sugli esempi del registro. Nessuno ha scritto quel valore: è stato scelto guardando i dati.
</details>

<details><summary>Perché il modello che prevede sempre 55 minuti non può migliorare, comunque lo si regoli?</summary>

Perché la sua architettura non contiene le righe: ha una sola manopola, la costante. Il limite non è nei valori dei parametri ma nella forma della funzione.
</details>

### Riepilogo in cinque righe

1. Un modello è una funzione che va da un ingresso a un'uscita e contiene dei numeri regolabili, i parametri.
2. Imparare significa scegliere i valori dei parametri che fanno sbagliare meno il modello su degli esempi.
3. La regola appresa non è scritta da nessuna parte: sta nei valori dei parametri.
4. L'architettura è la forma della funzione e decide che cosa si può imparare; i dati decidono che cosa si impara.
5. Un LLM è la stessa cosa in scala enorme: centinaia di miliardi di manopole regolate su testi.

## Livello 2 · Approfondito

### Riprendiamo il calcolo, scarto per scarto

Al livello 1 vi ho dato i risultati. Guardiamo adesso da dove vengono, per la teoria del collega veloce, `w` = 1,5 e `b` = 15.

| righe | previsti | veri | scarto |
|---|---|---|---|
| 18 | 42,0 | 44 | −2,0 |
| 20 | 45,0 | 45 | 0,0 |
| 22 | 48,0 | 51 | −3,0 |
| 25 | 52,5 | 55 | −2,5 |
| 28 | 57,0 | 63 | −6,0 |
| 30 | 60,0 | 64 | −4,0 |
| 33 | 64,5 | 73 | −8,5 |
| 36 | 69,0 | 77 | −8,0 |

Due cose saltano all'occhio. La prima: gli scarti sono tutti negativi o nulli. Questa teoria sottostima sempre. La seconda: gli scarti crescono con le righe. Sbaglia di poco sulle carte corte, di molto su quelle lunghe. Che cosa vi dice questo? Che il costo per riga, 1,5, è troppo basso. Gli scarti non sono solo un voto: contengono un'indicazione sulla *direzione* in cui girare le manopole. Tenete da parte questa osservazione, perché è il seme della lezione 1.3.

La media dei valori assoluti degli scarti è 34/8 = 4,25 minuti. Ecco il numero del livello 1.

### Imparare per tentativi, e il suo limite

Il programma del laboratorio trova la combinazione migliore nel modo più ingenuo possibile: la **ricerca a griglia** (*grid search*). Prova 41 valori di `w`, da 0 a 4 a passi di 0,1, e per ciascuno 41 valori di `b`, da 0 a 20 a passi di 0,5. In tutto 41 × 41 = 1.681 tentativi. Su un portatile è istantaneo.

Ma guardate che cosa succede aggiungendo manopole. Con tre parametri, per esempio aggiungendo il numero di abbreviazioni della carta, i tentativi diventano 41³, cioè 68.921. Con dieci parametri, 41 alla decima, circa 1,3 × 10¹⁶. Anche a un miliardo di tentativi al secondo servirebbero circa 155 giorni. Con cento parametri il numero ha 162 cifre. E un LLM non ne ha cento: ne ha centinaia di miliardi.

La ricerca a tentativi è corretta ma inservibile. Serve un modo per sapere *da che parte* girare ogni manopola senza provarle tutte. Quel modo esiste, si chiama discesa del gradiente, e sfrutta proprio l'osservazione di prima: gli scarti indicano una direzione. È l'argomento della lezione 1.3. Prima, nella lezione 1.2, dobbiamo chiarire che cosa vuol dire esattamente «sbagliare di meno».

### Architetture più ricche

Il modello con le sole righe non può sapere nulla delle abbreviazioni, dei richiami, delle righe danneggiate. Potreste allargarlo:

minuti = w₁ × righe + w₂ × abbreviazioni + b

Ora `w₂` è il costo aggiuntivo di ogni abbreviazione da verificare. È ancora un modello **lineare**: ogni ingresso contribuisce con un costo fisso per unità, e i contributi si sommano. Che cosa non può catturare? Le interazioni: un'abbreviazione su una riga sbiadita costa più della somma dei due costi presi separatamente. Le soglie: un richiamo che non si capisce può far raddoppiare il tempo di una carta indipendentemente dalle righe. Per catturare cose del genere serve un'architettura non lineare, ed è il tema del modulo 2.

Notate una cosa importante. Arricchire l'architettura non è gratis. Ogni manopola in più è una manopola in più da regolare, e, come vedremo nella lezione 1.5, un modello con molte manopole e pochi esempi rischia di imparare il rumore invece della regola.

### Nel vostro lavoro: tre cose che ora potete dire meglio

Primo. Quando un collega vi chiede se Claude «conosce» l'italiano del Cinquecento, la risposta precisa è: i suoi parametri hanno valori regolati su certi testi, e quei valori rendono certe forme più o meno probabili. Non c'è un archivio di forme cinquecentesche da consultare.

Secondo. I modelli «a pesi aperti», di cui parleremo nel modulo 11, sono modelli di cui si possono scaricare proprio questi numeri, i parametri. Due modelli con la stessa architettura e parametri diversi sono, a tutti gli effetti, due modelli diversi.

Terzo, e più sottile. Il vostro protocollo usa entrambe le logiche, ed è un bene saperle distinguere. Il [Prompt B](REPO:prompts/prompt-B-interpretativa.md) è il lato a regole: una norma scritta, ispezionabile, correggibile. Il modello che lo esegue è il lato appreso. Quando il prompt e i parametri tirano in direzioni diverse, per esempio quando la regola dice di conservare `perficione` e i parametri spingono verso *perfezione*, vedete lo scontro fra le due logiche. Le note editoriali registrano che, all'unità cc. 4v-5r, tre passate su quattro del livello B hanno prodotto la forma normalizzata seguendo un esempio della tabella N4, e il difetto stava nel prompt. Ma il fatto che la forma attesa vinca così facilmente quando la norma esita è un tratto dei parametri, e lo ritroveremo.

### Verifica

<details><summary>Che cosa vi dice il fatto che gli scarti della teoria w = 1,5, b = 15 siano tutti negativi e crescenti con le righe?</summary>

Che il modello sottostima, e sottostima di più le carte lunghe: il costo per riga è troppo basso. Gli scarti indicano la direzione in cui correggere i parametri.
</details>

<details><summary>Perché la ricerca a griglia non si può usare per un LLM?</summary>

Perché il numero di tentativi cresce esponenzialmente con il numero di parametri: con 41 valori per parametro, già dieci parametri richiedono circa 10¹⁶ tentativi.
</details>

<details><summary>Che cosa non può catturare un modello lineare con righe e abbreviazioni?</summary>

Le interazioni fra gli ingressi (un'abbreviazione su una riga danneggiata), le soglie, gli effetti non proporzionali. Servono architetture non lineari.
</details>

## Livello 3 · Esperto

### Una definizione da manuale

La definizione più citata di apprendimento automatico è quella di Tom Mitchell, nel suo manuale del 1997: un programma impara dall'esperienza E rispetto a un compito T e a una misura di prestazione P se la sua prestazione su T, misurata da P, migliora con l'esperienza E. Nel nostro caso T è prevedere i minuti, E è il registro delle carte, P è l'errore medio. Notate che la definizione non dice nulla di come il programma sia fatto dentro. Dice solo che si misura qualcosa e che quel qualcosa migliora. È una definizione operativa, e vi tornerà utile nel modulo 10, quando parleremo di valutazione: senza una misura P dichiarata, «il modello ha imparato» non vuol dire niente.

### Modelli parametrici e non parametrici

Il nostro modello è **parametrico**: ha un numero fisso di parametri, due, qualunque sia il numero di esempi. Esistono anche modelli **non parametrici**, che si portano dietro gli esempi stessi. Il più semplice è «per una carta nuova, restituisci i minuti della carta del registro con il numero di righe più vicino». Non ha manopole da regolare: il modello *è* il registro. Lo incontreremo nella lezione 1.5 come caso estremo di memorizzazione.

Un LLM è parametrico: dopo l'addestramento i testi non ci sono più, ci sono solo i parametri. È una distinzione con conseguenze pratiche. Un modello parametrico deve comprimere i suoi esempi nei suoi numeri, e la compressione perde informazione: tiene ciò che è frequente, perde ciò che è raro. Una forma come `segne`, attestata in A 31 una sola volta nel tratto validato, è esattamente il tipo di cosa che una compressione del genere tende a perdere.

### La funzione in forma generale

In generale un modello si scrive

ŷ = f(x; θ)

dove x è l'ingresso, θ (theta) è il vettore di tutti i parametri, f è l'architettura e ŷ (y con il cappello) è la previsione, distinta dal valore vero y. Nel nostro caso θ = (w, b) e f(x; θ) = w·x + b. In un LLM x è la sequenza dei token precedenti, ŷ è un vettore di probabilità, uno per ogni token del vocabolario, e θ ha centinaia di miliardi di componenti. Attenzione a non confondere questa θ con la soglia θ del vostro [PARAMETRI](REPO:docs/PARAMETRI.md): è solo una coincidenza di notazione, anche se, come vedremo nella lezione 1.4, la vostra soglia ha uno statuto preciso nel linguaggio dell'apprendimento automatico.

### Regole contro dati: la «lezione amara»

C'è una discussione lunga, nella storia dell'intelligenza artificiale, fra chi costruisce sistemi scrivendo conoscenza in forma di regole e chi lascia che la conoscenza emerga dai dati. Nel 2019 Richard Sutton, uno dei fondatori dell'apprendimento per rinforzo, ha scritto un breve saggio intitolato *The Bitter Lesson*, la lezione amara. La tesi: nella storia della disciplina, i metodi generali che sfruttano molto calcolo e molti dati hanno finito per superare quelli che incorporavano la conoscenza degli esperti. È amara, scrive, perché gli esperti preferirebbero che la loro conoscenza contasse di più.

Per voi la lezione ha un risvolto preciso. Un modello costruito sulla tesi di Sutton è fortissimo su ciò che è frequente nei dati e debole su ciò che è raro. La filologia vive di ciò che è raro: la lezione singolare, l'idioletto, la forma del testimone. È per questo che il vostro protocollo affianca a un sistema appreso un apparato di regole scritte e una validazione umana. Non è nostalgia: è la risposta a un limite strutturale.

### Letture del livello 3

- Tom M. Mitchell, *Machine Learning*, McGraw-Hill, 1997, capitolo 1: la definizione e gli esempi di compiti.
- Ian Goodfellow, Yoshua Bengio, Aaron Courville, *Deep Learning*, MIT Press, 2016, sezione 5.1 («Learning Algorithms»), liberamente leggibile su deeplearningbook.org.
- Richard Sutton, *The Bitter Lesson*, 2019, saggio breve leggibile in rete sul sito dell'autore.

## Percorso di studio guidato

Seguite quest'ordine. Il tempo è indicativo.

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | 3Blue1Brown, *But what is a neural network?* (serie *Neural networks*, capitolo 1, su YouTube e su [3blue1brown.com](https://www.3blue1brown.com/topics/neural-networks)) | 20 min | il conteggio dei pesi e dei bias della rete d'esempio | quanti parametri ha la rete del video, e che cosa fa ciascuno? |
| 2 | Google, *Machine Learning Crash Course*, modulo «Linear regression», prima parte ([developers.google.com/machine-learning/crash-course](https://developers.google.com/machine-learning/crash-course)) | 30 min | l'esempio della retta, il ruolo di peso e bias | il loro esempio ha la stessa forma del nostro? che cosa sono x e y? |
| 3 | Goodfellow, Bengio, Courville, *Deep Learning*, sezione 5.1 | 40 min | la definizione di compito, esperienza, misura | qual è la T, la E, la P di un LLM? |
| 4 | Sutton, *The Bitter Lesson* | 15 min | gli esempi storici (scacchi, visione, parola) | in quale punto del vostro protocollo una regola scritta corregge un comportamento appreso? |
| 5 | Nel repository: [Prompt A](REPO:prompts/prompt-A-diplomatica.md), regole R4 e R9 | 20 min | le regole che si oppongono a una tendenza dei modelli | quale tendenza appresa sta correggendo R9? |

## Percorsi trasversali che passano da qui

- **La matematica minima** (moduli 1 → 2 → 3 → 4 → 5): qui compare la prima funzione con parametri, la retta, che è il mattone di tutto ciò che segue: il neurone del modulo 2 è una retta seguita da una curva.
- **Dal manoscritto al modello** (moduli 1 → 3 → 4 → 6): prima di vedere come un testo diventa numeri, serve sapere che cosa fa un modello con dei numeri: li trasforma con una funzione i cui parametri sono stati appresi.

## Laboratorio 1.1 · Girare le manopole a mano, poi lasciarle girare al computer

**Che cosa vi serve**: Python 3, nient'altro. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Copiate il programma qui sotto in un file `manopole.py` ed eseguitelo con `python3 manopole.py`.

```python
# Un modello con due manopole: minuti = w * righe + b
# Dati COSTRUITI per l'esercizio: otto carte, righe e minuti di validazione.
carte = [(18, 44), (20, 45), (22, 51), (25, 55),
         (28, 63), (30, 64), (33, 73), (36, 77)]

def modello(righe, w, b):
    return w * righe + b

def errore_medio(w, b):
    # media degli scarti in valore assoluto: "di quanti minuti sbaglio, in media"
    return sum(abs(modello(x, w, b) - y) for x, y in carte) / len(carte)

w, b = 1.5, 15.0         # una teoria a priori: un minuto e mezzo a riga, un quarto d'ora fisso
print(f"teoria w={w}, b={b}")
for x, y in carte:
    p = modello(x, w, b)
    print(f"  {x:2d} righe: previsti {p:5.1f}, veri {y:3d}, scarto {p - y:+5.1f}")
print(f"errore medio: {errore_medio(w, b):.2f} minuti")
```

Dovete ottenere esattamente questo:

```
teoria w=1.5, b=15.0
  18 righe: previsti  42.0, veri  44, scarto  -2.0
  20 righe: previsti  45.0, veri  45, scarto  +0.0
  22 righe: previsti  48.0, veri  51, scarto  -3.0
  25 righe: previsti  52.5, veri  55, scarto  -2.5
  28 righe: previsti  57.0, veri  63, scarto  -6.0
  30 righe: previsti  60.0, veri  64, scarto  -4.0
  33 righe: previsti  64.5, veri  73, scarto  -8.5
  36 righe: previsti  69.0, veri  77, scarto  -8.0
errore medio: 4.25 minuti
```

Domanda: guardando solo la colonna degli scarti, quale manopola girereste, e in che verso?

<details><summary>Risposta</summary>

Gli scarti sono negativi e crescono con le righe: il modello sottostima, e di più sulle carte lunghe. Va aumentata `w`, il costo per riga. Questa lettura degli scarti è, in piccolo, l'idea del gradiente della lezione 1.3.
</details>

### Passo 2. Provate la vostra teoria

Sostituite la riga `w, b = 1.5, 15.0 ...` con `w, b = 2.0, 5.0` ed eseguite di nuovo. L'ultima riga deve diventare `errore medio: 1.25 minuti`. Poi provate due o tre combinazioni vostre e annotate l'errore. Riuscite a scendere sotto 1,25?

<details><summary>Risposta</summary>

Sì, per esempio con w = 1,9 e b = 9 si ottiene 1,12. Ma trovarlo a mano richiede pazienza, e vi accorgerete che ogni volta che girate una manopola dovete ritoccare anche l'altra: i due parametri non sono indipendenti. Aumentando il costo per riga bisogna abbassare il costo fisso, e viceversa.
</details>

### Passo 3. Lasciate cercare il computer

Rimettete `w, b = 1.5, 15.0` e aggiungete in fondo al file queste righe:

```python

# Passo 3: imparare per tentativi. Proviamo tutte le combinazioni di una griglia.
migliore = None
tentativi = 0
for i in range(41):                 # w da 0,0 a 4,0 a passi di 0,1
    for j in range(41):             # b da 0,0 a 20,0 a passi di 0,5
        w_prova, b_prova = i * 0.1, j * 0.5
        e = errore_medio(w_prova, b_prova)
        tentativi += 1
        if migliore is None or e < migliore[0]:
            migliore = (e, w_prova, b_prova)
print(f"\n{tentativi} tentativi; migliore: w={migliore[1]:.1f}, b={migliore[2]:.1f}, errore medio {migliore[0]:.2f}")
```

L'ultima riga stampata deve essere:

```
1681 tentativi; migliore: w=1.9, b=9.0, errore medio 1.12
```

Domanda: il computer ha «imparato» qualcosa che voi non sapevate?

<details><summary>Risposta</summary>

Ha trovato una combinazione migliore della vostra teoria, senza conoscere nulla di manoscritti. Ma attenzione: «migliore» vuol dire solo «sbaglia meno su queste otto carte», e solo fra i valori della griglia. Se la griglia fosse più fine troverebbe valori leggermente diversi. Che 1,9 e 9 valgano anche per le carte future è un'altra questione: è il tema della lezione 1.5.
</details>

### Passo 4. Un'architettura troppo povera

Nel blocco del passo 3 sostituite le due righe dei cicli con queste (la prima blocca `w` a zero, la seconda allarga la ricerca di `b`):

```python
for i in range(1):                  # w bloccato a 0: il modello è una costante
    for j in range(201):            # b da 0 a 100 a passi di 0,5
```

Eseguite. L'ultima riga deve diventare `201 tentativi; migliore: w=0.0, b=55.0, errore medio 10.25`. Domanda: c'è un modo di far scendere questo errore senza cambiare l'architettura?

<details><summary>Risposta</summary>

No. Con w bloccato il modello prevede lo stesso numero per ogni carta, e il miglior numero possibile è 55, che sbaglia in media di oltre dieci minuti. Nessun valore del parametro rimedia a una forma che non vede le righe. Il limite è nell'architettura, non nei dati e non nella ricerca.
</details>

### Passo 5. Fate il conto per un modello vero

Aprite l'interprete con `python3` e calcolate quanti tentativi servirebbero, con 41 valori per manopola, per 2, 3, 10 manopole:

```python
for n in (2, 3, 10):
    print(n, 41 ** n)
```

Dovete ottenere `1681`, `68921` e `13422659310152401`. Domanda: a un miliardo di tentativi al secondo, quanto tempo per dieci manopole? E che cosa ne concludete per un modello con miliardi di parametri?

<details><summary>Risposta</summary>

Circa 1,34 × 10⁷ secondi, cioè circa 155 giorni, per sole dieci manopole. Per un LLM la ricerca a tentativi è impensabile: serve un metodo che, da un punto qualsiasi, dica in quale verso girare ogni manopola. È la discesa del gradiente, lezione 1.3. Prima però serve stabilire con precisione che cosa vuol dire «sbagliare di meno»: lezione 1.2.
</details>
