# Lezione 2.1 · Il limite della retta: quando i fattori non si sommano

**Parte**: Modulo 2 · Reti neurali e retropropagazione · lezione 1 di 6
**Durata**: livello 1, 30 minuti · livello 2, 35 minuti · livello 3, 45 minuti · laboratorio, 45 minuti
**Percorsi**: P5, P2

## Dove eravamo rimasti

Nel modulo 1 abbiamo costruito il nostro primo modello, e lo abbiamo fatto con lo strumento più semplice che esista: una retta. «Ogni riga costa due minuti, più cinque minuti fissi per la carta». Abbiamo visto che quella retta ha due manopole, la pendenza e l'intercetta, che si chiamano parametri; che si misura quanto sbaglia con una funzione di perdita; e che le manopole si regolano da sole, un piccolo passo alla volta, con la discesa del gradiente.

Era un buon inizio, ma c'era un trucco. Avevo scelto io dei dati che stavano bene su una retta. Oggi facciamo il contrario: cerchiamo i casi in cui una retta, per quanto bene la regoliate, non può funzionare. Non è un esercizio di pignoleria. Questo limite è il motivo per cui esistono le reti neurali, cioè il motivo per cui esiste tutto il resto del corso.

## Livello 1 · Essenziale

### Una domanda alla Nota al testo

Partiamo da un caso che conoscete meglio di qualunque macchina. Aprite la [*Nota al testo*](REPO:docs/Nota_al_testo.md) alla classe N6, la tabella delle «alternanze del testimone». Ci trovate fra l'altro queste soluzioni fisse: `à`, `hà` e `a` con valore di preposizione diventano **a**; `hò`, `ho` e `ò` con valore di verbo diventano **ho**; `ò` e `o` congiunzione diventano **o**. E la classe N3 aggiunge che `ho`, `hai`, `ha`, `hanno` restano intatte.

Ora fatevi una domanda molto precisa, la domanda che l'editore si pone davanti a ogni occorrenza: **devo intervenire sulla *h*?** Aggiungerla o toglierla, non importa: devo toccarla?

Guardate quattro casi.

| forma nel testimone | c'è la *h*? | è il verbo avere? | devo toccare la *h*? |
|---|---|---|---|
| `o` (congiunzione) | no | no | **no** |
| `ò` (verbo) | no | sì | **sì**, la aggiungo: *ho* |
| `hà` (preposizione) | sì | no | **sì**, la tolgo: *a* |
| `ho` (verbo) | sì | sì | **no** |

Leggete l'ultima colonna. La risposta è sì quando **esattamente una** delle due condizioni è vera, e no quando sono vere entrambe o nessuna. Né la presenza della *h* né il valore di verbo, da soli, vi dicono che cosa fare. Conta la loro combinazione.

Voi lo fate senza pensarci. Il modello del modulo 1, vedremo fra poco, non ci riesce: non per pigrizia, per costruzione.

### Che cosa sa fare una retta

Ricordate la forma della retta: `uscita = peso × ingresso + distorsione`. Quando gli ingressi sono più di uno, la formula si allunga ma non cambia natura:

`uscita = peso₁ × ingresso₁ + peso₂ × ingresso₂ + distorsione`

Che cosa dice questa formula, a parole? Dice che ogni ingresso porta **un contributo fisso**, sempre lo stesso, qualunque cosa facciano gli altri. È come una commissione in cui ogni membro dà il suo voto e i voti si sommano: il voto del primo non dipende da quello del secondo.

Facciamo un esempio di lavoro, costruito per l'occasione. Volete stimare quanti minuti vi servono per validare una riga, e guardate due caratteristiche: se la riga ha abbreviazioni, e se è danneggiata. Una retta vi direbbe qualcosa come «le abbreviazioni costano un minuto in più, il danno costa un minuto in più, e una riga pulita costa due minuti». Allora una riga con abbreviazioni *e* danno costa quattro minuti: due più uno più uno.

E qui sta il punto. Per la retta, il costo dell'abbreviazione è sempre lo stesso minuto, che la riga sia danneggiata o no.

### Quando i fattori non si sommano

Ma voi sapete che non è così. Un'abbreviazione su una riga pulita si scioglie in un attimo. Un danno su una riga senza abbreviazioni si aggira, perché il contesto vi aiuta. Ma un'abbreviazione sopra un danno è un'altra storia: dovete indovinare il segno *e* la parola, ciascuna cosa toglie appiglio all'altra, e finite per consultare tre carte e un repertorio. Diciamo, sempre per esempio, dieci minuti.

| | riga senza danno | riga danneggiata |
|---|---|---|
| **senza abbreviazioni** | 2 minuti | 3 minuti |
| **con abbreviazioni** | 3 minuti | **10 minuti** |

Questo si chiama un'**interazione** (*interaction*): l'effetto di un fattore dipende dal valore dell'altro. Il danno costa un minuto se non ci sono abbreviazioni, e sette se ci sono.

Che cosa fa una retta davanti a questi dati? Nel laboratorio lo vedrete con i numeri: la discesa del gradiente trova la retta migliore possibile, e questa sbaglia di un minuto e mezzo in *tutti e quattro* i casi. Sovrastima le righe con un solo problema, sottostima la riga pulita e quella con entrambi i problemi. Non ha sbagliato la discesa del gradiente, che ha fatto benissimo il suo lavoro. Ha sbagliato la forma del modello. Nessuna regolazione delle manopole può far dire a una somma di contributi fissi che due problemi insieme costano più della somma dei due presi da soli.

### Il caso estremo: lo XOR

Torniamo alla nostra *h*. Lì la situazione è ancora più netta, perché non si tratta di stimare un numero ma di dire sì o no.

Facciamo così. Scriviamo 1 per «sì» e 0 per «no», e disegniamo i quattro casi come i quattro angoli di un quadrato: in orizzontale «c'è la *h*», in verticale «è il verbo». Gli angoli in cui bisogna intervenire sono due angoli opposti, quello in basso a destra e quello in alto a sinistra. Gli angoli in cui non bisogna intervenire sono gli altri due, anch'essi opposti.

Un modello lineare che deve rispondere sì o no fa una cosa semplice: calcola la sua somma pesata e risponde sì se supera una soglia. Geometricamente, significa tracciare una **retta** nel quadrato e dire «di qua sì, di là no». Provateci con una matita. Qualunque retta che lasci da una parte i due angoli del «sì» lascia dalla stessa parte almeno uno degli angoli del «no». Non c'è niente da fare: le due diagonali si incrociano.

Questo problema si chiama **o esclusivo**, in inglese *exclusive or*, abbreviato **XOR**: vero quando esattamente uno dei due ingressi è vero. È il più piccolo problema che nessuna retta sa risolvere, e per questo è il caso di scuola di tutta la storia delle reti neurali.

### Un po' di storia, perché ha contato

Alla fine degli anni Cinquanta Frank Rosenblatt costruì il **percettrone** (*perceptron*), una macchina che imparava proprio questo: una somma pesata con una soglia, i cui pesi si regolavano guardando gli esempi. Suscitò grandi entusiasmi. Nel 1969 Marvin Minsky e Seymour Papert pubblicarono un libro, *Perceptrons*, in cui dimostravano con rigore che cosa un percettrone a uno strato *non* può calcolare, e lo XOR è il primo gradino di quei limiti.

Secondo la ricostruzione più diffusa, il libro contribuì a raffreddare per anni l'interesse per le reti neurali; gli storici discutono quanto questa versione sia semplificata. Il nocciolo tecnico, invece, l'avete appena verificato con una matita.

### Due vie d'uscita

Se una retta non basta, che cosa si può fare? Le strade sono due, e conviene distinguerle bene, perché sono due filosofie diverse.

La prima: **inventare a mano una caratteristica nuova** che contenga l'interazione. Oltre a «c'è la *h*» e «è il verbo», date al modello un terzo ingresso, «c'è la *h* ed è il verbo». Con questo aiuto una somma pesata ce la fa, come verificherete nel laboratorio. Ma chi ha fatto il lavoro? Voi: avete capito dove stava l'interazione e l'avete consegnata al modello già confezionata. È il modo di lavorare di chi scrive regole, come la *Nota al testo*.

La seconda: **lasciare che il modello si costruisca da solo le caratteristiche che gli servono**, guardando gli esempi. Per farlo serve un modello fatto di più pezzi in fila, in cui i primi pezzi trasformano gli ingressi e gli ultimi decidono. È esattamente una rete neurale, ed è il programma di questo modulo: nella lezione 2.2 vedremo il pezzo elementare, il neurone; nella 2.3 come i pezzi in fila costruiscono rappresentazioni nuove; nella 2.4 come si regolano tutti insieme.

### Verifica

<details><summary>Che cosa significa che due fattori «interagiscono»?</summary>

Che l'effetto di uno dipende dal valore dell'altro. Nell'esempio, il danno costa un minuto su una riga senza abbreviazioni e sette minuti su una riga con abbreviazioni.
</details>

<details><summary>Perché la retta migliore sbaglia sui dati con l'interazione, anche dopo un addestramento perfetto?</summary>

Perché la retta somma contributi fissi: ogni fattore aggiunge sempre la stessa quantità, qualunque sia l'altro. Nessuna scelta dei parametri le permette di far valere un fattore più quando è presente anche l'altro. L'errore sta nella forma del modello, non nella regolazione.
</details>

<details><summary>Perché la domanda «devo toccare la *h*?» è uno XOR?</summary>

Perché la risposta è sì quando esattamente una delle due condizioni è vera (c'è la *h* ma non è il verbo, oppure è il verbo ma la *h* manca) e no quando lo sono entrambe o nessuna. Nel quadrato dei quattro casi, i «sì» stanno su due angoli opposti, e nessuna retta li separa dai «no».
</details>

### Riepilogo in cinque righe

1. Un modello lineare somma contributi fissi: ogni ingresso pesa sempre allo stesso modo, qualunque cosa facciano gli altri.
2. Molti fenomeni reali sono interazioni: l'effetto di un fattore dipende dagli altri.
3. Lo XOR, vero quando esattamente uno dei due ingressi è vero, è il caso più piccolo che nessuna retta può separare.
4. Si può aggirare il limite inventando a mano caratteristiche che contengano l'interazione, ma allora il sapere lo mette chi progetta.
5. Le reti neurali sono la via in cui il modello costruisce da solo le caratteristiche che gli servono.

## Livello 2 · Approfondito

### I numeri della retta sconfitta

Guardiamo da vicino che cosa fa la discesa del gradiente con i dati dei minuti. Il programma del laboratorio parte da tutti i parametri a zero e fa cinquemila passi. Il risultato è:

`minuti = 4,00 × abbreviazioni + 4,00 × danno + 0,50`

E gli errori, caso per caso:

| abbreviazioni | danno | minuti veri | previsti | errore |
|---|---|---|---|---|
| 0 | 0 | 2 | 0,50 | −1,50 |
| 1 | 0 | 3 | 4,50 | +1,50 |
| 0 | 1 | 3 | 4,50 | +1,50 |
| 1 | 1 | 10 | 8,50 | −1,50 |

La retta non ha ignorato la riga da dieci minuti: per avvicinarsi ha gonfiato i pesi delle due caratteristiche, da uno a quattro minuti ciascuna, e ha compensato abbassando l'intercetta. Il risultato è un compromesso in cui **l'errore è distribuito ovunque, in parti uguali**.

Tenete presente questo comportamento: un modello che non ha la forma giusta per rappresentare un fenomeno non lo ignora, lo **spalma**. E un errore spalmato è più insidioso di uno concentrato, perché nessun caso sembra grave.

Ora fate la controprova, che nel laboratorio è il passo 2. Se la riga con entrambi i problemi costasse quattro minuti invece di dieci, cioè esattamente la somma dei due effetti, la retta troverebbe pesi 1, 1 e 2 e sbaglierebbe di zero. La retta è perfetta per i mondi additivi, e solo per quelli.

### Dire sì o no con una retta

Per lo XOR la domanda non è un numero ma un sì o no. Il modello lineare che risponde sì o no si chiama, appunto, percettrone: calcola `w₁ × x₁ + w₂ × x₂ + b`, e risponde sì se il risultato è maggiore di zero.

Il secondo programma del laboratorio fa una cosa brutale ma convincente. Prova tutte le combinazioni di w₁, w₂ e b fra −5 e 5 a passi di un quarto: 41 valori per ciascuno, cioè 68.921 rette. Per ciascuna conta quanti dei quattro casi dello XOR classifica bene. Il massimo che trova è **3 su 4**. Non è un caso sfortunato: il livello 3 vi darà la dimostrazione che 4 su 4 è impossibile per qualunque scelta dei pesi, anche fuori dalla griglia.

### Il trucco della caratteristica in più, e il suo prezzo

Ora aggiungete il terzo ingresso, il prodotto x₁ × x₂, che vale 1 solo quando entrambi sono 1. Il programma prova di nuovo tutte le combinazioni, che adesso sono quasi tre milioni, e trova subito pesi che fanno 4 su 4: per esempio 0,25 sul primo ingresso, 0,25 sul secondo e −5 sul prodotto. Leggetela così: «ogni condizione vera vale un quarto di punto, ma se sono vere entrambe togli cinque punti».

Geometricamente è successa una cosa elegante. Con tre ingressi i quattro casi non stanno più sugli angoli di un quadrato, ma su quattro angoli di un cubo: il caso (1, 1) si è sollevato in una terza dimensione, perché il suo prodotto vale 1. E in tre dimensioni un piano li separa. **Aggiungere la caratteristica giusta ha cambiato lo spazio in cui stanno i dati, fino a rendere il problema lineare.** Questa frase è il cuore di tutta la lezione 2.3.

Il prezzo, però, è alto. Con cento ingressi le coppie sono 4.950, e le terne più di centosessantamila. E nessuno garantisce che l'interazione che conta sia un prodotto: potrebbe essere una soglia, una differenza, una combinazione di cinque fattori. Chi progetta le caratteristiche a mano deve sapere in anticipo dove sta il problema, e per il linguaggio, dove le interazioni sono ovunque, questa strada si è rivelata impraticabile.

### Nel vostro lavoro: la Nota è piena di interazioni

Rileggete la *Nota al testo* con questi occhi, e vi accorgerete che è un catalogo di interazioni.

Il caso più chiaro sta in testa alle classi: **il latino non si normalizza**. `oratione` diventa *orazione*, ma `oratio` resta `oratio`. L'effetto del nesso `-tio-` dipende dalla lingua del contesto: se il testo è italiano produce un intervento, se è latino nessuno. Lo stesso vale per le geminate: la `tt` di `-ttione` cade con il nesso, ma «fuori da questo contesto le geminate del testimone si conservano», e `Doppo` resta *doppo*. La regola «togli la doppia» vale solo dentro un certo nesso.

Attenzione a non esagerare, però. Non tutte le eccezioni sono uno XOR. «Normalizza il nesso, salvo che sia latino» è una congiunzione con una negazione, e un percettrone la sa fare: nel passo 5 del laboratorio lo verificherete, trovando 4 su 4. Lo XOR è il caso in cui l'effetto di un fattore non solo cambia, ma **si rovescia** secondo l'altro, come la *h* che si aggiunge in un caso e si toglie nell'altro.

E qui c'è un dato delle vostre [note editoriali](REPO:data/trascrizioni/A31_note-editoriali.md) che ora si legge in modo nuovo. Al livello B dell'unità cc. 3v-4r, «il controllo che più contava è passato quattro volte su quattro»: `etiam`, `infancia`, `doppo`, `avea` sono arrivati intatti al testo di lettura, accanto a forme che invece andavano normalizzate. Qualunque cosa facciano quei modelli, non è una somma di contributi fissi del tipo «più `-ti-` vuol dire più *z*». Sono sistemi che rappresentano interazioni. Questo modulo spiega come.

### Verifica

<details><summary>Perché, nei dati dei minuti, la retta migliore ha pesi di 4 minuti e non di 1?</summary>

Perché deve avvicinarsi anche alla riga da dieci minuti, e l'unico modo che ha è gonfiare i contributi di ciascun fattore. Poi compensa abbassando l'intercetta. Il risultato è un errore di 1,5 minuti distribuito su tutti i casi.
</details>

<details><summary>Che cosa cambia, geometricamente, quando si aggiunge l'ingresso x₁ × x₂?</summary>

I quattro casi passano dagli angoli di un quadrato a quattro angoli di un cubo: il caso (1, 1) si solleva nella terza dimensione. In tre dimensioni un piano separa i «sì» dai «no». La caratteristica nuova ha cambiato lo spazio dei dati, rendendo il problema lineare.
</details>

<details><summary>«Normalizza il nesso `-tio-`, salvo che il testo sia latino» è uno XOR?</summary>

No. È una congiunzione con negazione (nesso presente E testo non latino), e una retta con soglia la separa. Lo XOR è il caso in cui l'effetto di un fattore si rovescia secondo il valore dell'altro.
</details>

## Livello 3 · Esperto

### La dimostrazione in quattro righe

Un classificatore lineare risponde 1 quando w₁·x₁ + w₂·x₂ + b > 0 e 0 altrimenti. Supponiamo che esista una scelta di w₁, w₂, b che risolve lo XOR. I quattro casi impongono:

- (0, 0) → 0: b ≤ 0
- (0, 1) → 1: w₂ + b > 0
- (1, 0) → 1: w₁ + b > 0
- (1, 1) → 0: w₁ + w₂ + b ≤ 0

Sommate la seconda e la terza: w₁ + w₂ + 2b > 0, cioè w₁ + w₂ + b > −b. Ma dalla prima −b ≥ 0, quindi w₁ + w₂ + b > 0, che contraddice la quarta. Nessuna scelta dei pesi funziona, non solo nella griglia del laboratorio ma fra tutti i numeri reali.

In generale, un insieme di punti etichettati si dice **linearmente separabile** se esiste un iperpiano, cioè l'equivalente di una retta in più dimensioni, che lascia tutti gli 1 da una parte e tutti gli 0 dall'altra. Delle sedici funzioni booleane di due variabili, quattordici sono linearmente separabili; le due che non lo sono sono lo XOR e la sua negazione.

### Il percettrone e il suo teorema

Rosenblatt (1958) non propose solo una forma di modello, ma una regola per imparare i pesi: a ogni esempio classificato male, si sposta il vettore dei pesi nella direzione dell'esempio (se doveva essere 1) o nella direzione opposta (se doveva essere 0). Il **teorema di convergenza del percettrone**, dimostrato nei primi anni Sessanta, garantisce che se i dati sono linearmente separabili la regola trova una soluzione in un numero finito di passi. Il rovescio è altrettanto netto: se i dati non sono separabili, la regola non si ferma mai, e continua a oscillare.

Minsky e Papert generalizzarono il problema. Il loro esempio più famoso è la **parità**, cioè dire se gli ingressi accesi sono in numero pari o dispari: uno XOR su molti ingressi, che percettroni con unità limitate a porzioni dell'ingresso non calcolano senza una crescita enorme delle risorse. Le reti a più strati potevano farlo, ma allora nessuno sapeva addestrarle: il problema vero, come vedremo nella lezione 2.4, era l'apprendimento, non la rappresentazione.

### L'altra strada: aumentare le dimensioni

La via della caratteristica in più ha una giustificazione teorica. Il **teorema di Cover** (1965) dice, in sostanza, che proiettando i dati con trasformazioni non lineari in uno spazio con molte più dimensioni, la probabilità che diventino linearmente separabili cresce. È l'idea dei **metodi a nucleo** (*kernel methods*), come le macchine a vettori di supporto, che per molti compiti furono a lungo più efficaci delle reti neurali.

Le reti neurali fanno la stessa cosa, ma invece di fissare in anticipo la trasformazione la **apprendono**: ogni strato nascosto porta i dati in un nuovo spazio, scelto dalla discesa del gradiente perché renda più facile il compito dello strato successivo. Lo ritroverete nel transformer, dove lo strato chiamato MLP proietta ogni vettore in uno spazio molto più largo, applica una non linearità e lo riporta indietro.

### Letture del livello 3

- Minsky e Papert, *Perceptrons. An Introduction to Computational Geometry*, MIT Press, 1969; l'edizione ampliata del 1988 contiene un epilogo in cui gli autori discutono la ripresa delle reti a più strati.
- Rosenblatt, *The Perceptron: A Probabilistic Model for Information Storage and Organization in the Brain*, «Psychological Review», 1958.
- Goodfellow, Bengio e Courville, *Deep Learning*, MIT Press, 2016, sezione 6.1, «Example: Learning XOR» (testo libero su deeplearningbook.org).
- Olazaran, *A Sociological Study of the Official History of the Perceptrons Controversy*, «Social Studies of Science», 1996: come si è formata la «storia ufficiale» del libro di Minsky e Papert.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | [TensorFlow Playground](https://playground.tensorflow.org/), dataset «Exclusive or», con zero strati nascosti | 20 min | che cosa succede alla perdita quando premete «play» senza strati nascosti | riuscite, scegliendo fra gli ingressi proposti, a trovarne uno che risolva il problema senza strati? Quale, e perché? |
| 2 | 3Blue1Brown, *But what is a neural network?* (YouTube, serie *Neural networks*, capitolo 1) | 20 min | la somma pesata più distorsione, presentata come un neurone | quale parte del video corrisponde alla «retta» di questa lezione? |
| 3 | Michael Nielsen, *Neural Networks and Deep Learning*, capitolo 1, sezione «Perceptrons» ([neuralnetworksanddeeplearning.com](http://neuralnetworksanddeeplearning.com/)) | 30 min | il percettrone come porta logica (l'esempio del NAND) | perché Nielsen dice che i percettroni sono universali per il calcolo, se non sanno fare lo XOR? |
| 4 | Goodfellow, Bengio e Courville, sezione 6.1 | 40 min | la figura con i punti dello XOR prima e dopo lo strato nascosto | che cosa fa lo strato nascosto ai quattro punti? |

## Percorsi trasversali che passano da qui

- **La matematica minima** (moduli 1 → 2 → 3 → 4 → 5 → 6): qui la somma pesata, che è un prodotto scalare fra pesi e ingressi, mostra il suo limite; nel modulo 3 lo stesso prodotto scalare diventerà la misura della somiglianza fra parole.
- **Dal manoscritto al modello** (moduli 2 → 3 → 4 → 6): prima di vedere come un manoscritto diventa vettori, serve capire perché un modello deve trasformare i suoi ingressi invece di pesarli e basta.

## Laboratorio 2.1 · Mettere una retta in difficoltà

**Che cosa vi serve**: Python 3, nient'altro. **Tempo**: 45 minuti.

### Passo 1. La retta e l'interazione

Copiate il programma in un file `retta.py` ed eseguitelo con `python3 retta.py`. Sono i dati costruiti dei minuti per riga, con l'interazione fra abbreviazioni e danno.

```python
# Il limite della retta: un modello lineare non sa rappresentare un'interazione.
# Dati costruiti: minuti per validare una riga, secondo due caratteristiche.
#   abbr = 1 se la riga ha abbreviazioni, danno = 1 se la riga è danneggiata.
dati = [((0, 0), 2.0),   # riga pulita
        ((1, 0), 3.0),   # solo abbreviazioni
        ((0, 1), 3.0),   # solo danno
        ((1, 1), 10.0)]  # abbreviazioni su riga danneggiata

def addestra(dati, passo=0.1, epoche=5000):
    # modello lineare: minuti = w1*abbr + w2*danno + b
    w1 = w2 = b = 0.0
    n = len(dati)
    for _ in range(epoche):
        g1 = sum(2 * (w1*x1 + w2*x2 + b - y) * x1 for (x1, x2), y in dati) / n
        g2 = sum(2 * (w1*x1 + w2*x2 + b - y) * x2 for (x1, x2), y in dati) / n
        gb = sum(2 * (w1*x1 + w2*x2 + b - y) for (x1, x2), y in dati) / n
        w1 -= passo * g1; w2 -= passo * g2; b -= passo * gb
    return w1, w2, b

w1, w2, b = addestra(dati)
print(f"retta migliore: minuti = {w1:.2f}*abbr + {w2:.2f}*danno + {b:.2f}")
for (x1, x2), y in dati:
    p = w1*x1 + w2*x2 + b
    print(f"  abbr={x1} danno={x2}  veri {y:5.1f}  previsti {p:5.2f}  errore {p-y:+5.2f}")
```

Dovete ottenere:

```
retta migliore: minuti = 4.00*abbr + 4.00*danno + 0.50
  abbr=0 danno=0  veri   2.0  previsti  0.50  errore -1.50
  abbr=1 danno=0  veri   3.0  previsti  4.50  errore +1.50
  abbr=0 danno=1  veri   3.0  previsti  4.50  errore +1.50
  abbr=1 danno=1  veri  10.0  previsti  8.50  errore -1.50
```

Domanda: se aumentaste le epoche a cinquantamila, gli errori diminuirebbero?

<details><summary>Risposta</summary>

No. La discesa del gradiente ha già trovato la retta migliore possibile: gli errori di ±1,50 sono il minimo raggiungibile da un modello di questa forma. Più passi non cambiano la forma del modello.
</details>

### Passo 2. Rendete il mondo additivo

Nell'ultima riga dei dati sostituite `10.0` con `4.0`, cioè la somma esatta dei due effetti (due minuti di base, più uno, più uno). Eseguite di nuovo. Dovete ottenere pesi `1.00`, `1.00`, `2.00` ed errori nulli su tutte le righe (Python può stampare qualche `-0.00`: è zero, con il segno di un minuscolo arrotondamento). Domanda: che cosa vi dice questo sulla differenza fra «dati difficili» e «dati che non hanno la forma del modello»?

<details><summary>Risposta</summary>

Il numero di esempi e la discesa del gradiente sono identici nei due casi. Cambia solo il fatto che il fenomeno sia additivo. Un modello fallisce non perché i dati siano pochi o rumorosi, ma perché la sua forma non può rappresentare il fenomeno. È un errore strutturale, e nessun addestramento lo ripara.
</details>

### Passo 3. Tutte le rette contro lo XOR

Ora un secondo programma, `xor.py`. Prova sessantottomila rette e cerca quella che classifica meglio i quattro casi dello XOR, gli stessi della domanda sulla *h*.

```python
# Lo XOR: nessuna retta separa i casi "1" dai casi "0".
# Proviamo moltissime rette: w1*x1 + w2*x2 + b > 0  significa "risposta 1".
xor = [((0, 0), 0), ((0, 1), 1), ((1, 0), 1), ((1, 1), 0)]
PRODOTTO = False   # se True, aggiungiamo un terzo ingresso: x1*x2

valori = [i / 4 for i in range(-20, 21)]          # da -5 a 5, passo 0,25
migliore, esempio, provate = 0, None, 0
for w1 in valori:
    for w2 in valori:
        for w3 in (valori if PRODOTTO else [0.0]):
            for b in valori:
                provate += 1
                giusti = sum((w1*x1 + w2*x2 + w3*x1*x2 + b > 0) == (t == 1)
                             for (x1, x2), t in xor)
                if giusti > migliore:
                    migliore, esempio = giusti, (w1, w2, w3, b)
print(f"rette provate: {provate}")
print(f"massimo di casi giusti: {migliore} su 4, per esempio con (w1, w2, w3, b) = {esempio}")
```

Dovete ottenere:

```
rette provate: 68921
massimo di casi giusti: 3 su 4, per esempio con (w1, w2, w3, b) = (-5.0, 0.25, 0.0, 0.0)
```

Domanda: quale dei quattro casi sbaglia la retta trovata?

<details><summary>Risposta</summary>

Con w₁ = −5, w₂ = 0,25 e b = 0: (0, 0) dà 0, non supera zero, risposta 0, giusto; (0, 1) dà 0,25, risposta 1, giusto; (1, 0) dà −5, risposta 0, **sbagliato**; (1, 1) dà −4,75, risposta 0, giusto. Sacrifica uno dei due «sì». Ogni retta deve sacrificare almeno un caso.
</details>

### Passo 4. Aggiungete il prodotto

Cambiate `PRODOTTO = False` in `PRODOTTO = True` ed eseguite. Ci vorrà qualche secondo in più. Dovete ottenere:

```
rette provate: 2825761
massimo di casi giusti: 4 su 4, per esempio con (w1, w2, w3, b) = (0.25, 0.25, -5.0, 0.0)
```

Domanda: traducete in parole la soluzione trovata, usando la domanda sulla *h*.

<details><summary>Risposta</summary>

«Se c'è la *h*, un quarto di punto a favore dell'intervento; se è il verbo, un altro quarto; ma se sono vere entrambe le cose, togli cinque punti». Il terzo ingresso contiene già l'interazione: il modello lineare si limita a pesarla. Il lavoro di scoprire che la combinazione conta l'avete fatto voi, scrivendo `x1*x2`.
</details>

### Passo 5. Un'eccezione che non è uno XOR

Rimettete `PRODOTTO = False`. Sostituite la riga dei dati con il caso del latino nella *Nota al testo*: il primo ingresso è «c'è un nesso `-tio-`», il secondo è «il testo è latino», l'uscita è «si normalizza».

```python
xor = [((0, 0), 0), ((0, 1), 0), ((1, 0), 1), ((1, 1), 0)]   # nesso, latino -> normalizza
```

Dovete ottenere:

```
rette provate: 68921
massimo di casi giusti: 4 su 4, per esempio con (w1, w2, w3, b) = (0.25, -5.0, 0.0, 0.0)
```

Domanda: perché qui una retta basta, mentre per la *h* no?

<details><summary>Risposta</summary>

Perché l'unico «sì» sta in un angolo del quadrato, (1, 0), e una retta può isolare un angolo. La soluzione dice: «il nesso vale un quarto a favore, il latino vale cinque contro». L'effetto del latino è un veto, non un rovesciamento. Nello XOR invece i «sì» stanno su due angoli opposti, e l'effetto di ciascun fattore cambia di segno secondo l'altro.
</details>
