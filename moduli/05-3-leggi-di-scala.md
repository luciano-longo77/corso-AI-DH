# Lezione 5.3 · Le leggi di scala: parametri, dati, calcolo

**Parte**: Modulo 5 · Addestrare un LLM · lezione 3 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, 45 minuti · laboratorio, 45 minuti
**Percorsi**: P6, P5

## Dove eravamo rimasti

Nelle prime due lezioni abbiamo guardato il pre-addestramento al microscopio: un contesto, una previsione, una perdita, un passo di gradiente. Abbiamo visto che il modello impara le frequenze dei suoi dati, e che queste frequenze diventano il suo prior, il bagaglio di attese con cui arriva davanti alla pagina.

Oggi allontaniamo il microscopio e prendiamo il cannocchiale. Le domande cambiano: quanto deve essere grande un modello? Su quanti dati va addestrato? Quanto costa? E soprattutto: se lo facciamo più grande, migliora? Di quanto? Ci sono risposte sorprendentemente precise a queste domande, e si chiamano **leggi di scala** (*scaling laws*). Sono la ragione per cui, negli ultimi anni, si sono spesi miliardi per costruire modelli sempre più grandi. E sono anche, come vedremo, la ragione per cui questo non basta a risolvere i vostri problemi con A 31.

## Livello 1 · Essenziale

### Tre manopole

Chi addestra un modello ha in mano tre manopole.

La prima è il **numero di parametri**, che indichiamo con N. Sono i numeri dentro il modello, le tabelle delle query, delle chiavi, dei valori, degli strati che abbiamo visto nel modulo 4. Un modello «da 8 miliardi» ha 8 miliardi di questi numeri.

La seconda è il **numero di token di addestramento**, D, come dati. Quanto testo il modello legge durante il pre-addestramento. Oggi si parla di migliaia di miliardi.

La terza è il **calcolo**, C. Quante operazioni aritmetiche servono in tutto. Il calcolo è ciò che si paga: ore di processori specializzati, elettricità, mesi di lavoro di grandi centri di calcolo.

Le tre manopole non sono indipendenti. C'è una regola pratica, che vi chiedo di ricordare perché è utilissima:

**C ≈ 6 · N · D**

Per ogni token di addestramento, e per ogni parametro, servono circa sei operazioni: due per calcolare la previsione, quattro per la retropropagazione. Un modello da 8 miliardi di parametri addestrato su 15.000 miliardi di token richiede dunque circa 6 × 8·10⁹ × 1,5·10¹³ ≈ 7·10²³ operazioni. È un numero che da solo non dice nulla. Dice qualcosa se lo confrontate: lo stesso modello addestrato su «soli» 160 miliardi di token avrebbe richiesto quasi cento volte meno calcolo. A parità di modello, il costo cresce in proporzione ai dati.

### La scoperta: la perdita scende in modo regolare

Nel 2020 Jared Kaplan e i suoi colleghi di OpenAI hanno addestrato molti modelli di dimensioni diverse, con quantità di dati diverse, e hanno misurato la perdita finale di ciascuno. Hanno scoperto una cosa che nessuno si aspettava così netta: la perdita scende **in modo regolare e prevedibile** al crescere di ognuna delle tre manopole. Non a salti, non a caso: lungo una curva liscia, che si può disegnare prima di addestrare il modello.

La curva ha una forma precisa, che si chiama **legge di potenza**. Che cosa vuol dire, senza formule? Vuol dire che ogni volta che raddoppiate le risorse, la perdita scende di una quota fissa della distanza che le resta dal minimo. Non di una quantità fissa: di una *frazione* fissa. Il primo raddoppio porta un grande miglioramento. Il secondo, un po' meno. Il decimo, poco. Ma la curva non si appiattisce mai del tutto: continua a scendere.

Nel laboratorio lo vedrete con i numeri. Partendo da un modello da un miliardo di parametri e raddoppiando sei volte insieme parametri e dati, la distanza dal minimo passa da 0,89 a 0,72, poi 0,59, 0,47, 0,39, 0,31. Ogni raddoppio toglie circa un quinto di quello che restava.

### Ricordate il minimo?

Ho detto «distanza dal minimo». Quale minimo? Quello della lezione 5.1: l'**entropia irriducibile** della lingua. Anche un modello perfetto non può prevedere con certezza la parola dopo «nacque nel», perché la data dipende da chi è nato. Una parte dell'incertezza è nella lingua stessa, non nel modello. Le leggi di scala dicono che la perdita si avvicina a questo minimo senza mai raggiungerlo.

### Il correttivo di Chinchilla

Le leggi di Kaplan furono lette, all'inizio, in un modo preciso: conviene fare modelli grandissimi, anche se li addestrate su relativamente pochi dati. GPT-3, nel 2020, aveva 175 miliardi di parametri ed era addestrato su circa 300 miliardi di token: meno di due token per parametro.

Due anni dopo Jordan Hoffmann e i suoi colleghi di DeepMind rifecero i conti con più attenzione, e arrivarono a una conclusione diversa. A parità di calcolo, conviene far crescere parametri e dati **insieme**, in proporzione. La loro regola pratica è diventata famosa: **circa 20 token per parametro**. Per dimostrarlo addestrarono un modello, Chinchilla, con 70 miliardi di parametri e 1.400 miliardi di token. Con lo stesso calcolo di un modello precedente quattro volte più grande, ma addestrato su meno dati, Chinchilla era migliore. Molti modelli dell'epoca, conclusero, erano «troppo grandi e troppo poco addestrati».

### Perché oggi si va oltre

Se siete stati attenti, avrete notato una cosa strana. Ho fatto l'esempio di un modello da 8 miliardi di parametri addestrato su 15.000 miliardi di token. Sono quasi duemila token per parametro, cento volte la regola di Chinchilla. È un esempio realistico: Meta ha dichiarato di aver addestrato in questo modo, su oltre 15.000 miliardi di token, il modello Llama 3 da 8 miliardi di parametri, pubblicato nell'aprile 2024. Perché?

Perché Chinchilla risponde a una domanda precisa: come ottenere il modello migliore *spendendo il meno possibile in addestramento*. Ma un modello si addestra una volta e si usa milioni di volte. Ogni volta che lo usate, il costo dipende dalle sue dimensioni, non da quanti dati ha letto. Allora conviene spendere di più nell'addestramento per ottenere un modello piccolo e bravo, che costerà poco a ogni uso. È una scelta economica, non scientifica, e oggi è la norma.

### Che cosa le leggi di scala non dicono

Ed eccoci al punto che vi riguarda. Le leggi di scala parlano della **perdita media** su un enorme testo di prova. Dicono che il modello, in media, prevede meglio. Non dicono che migliori in modo uniforme su ogni cosa.

Ricordate la coda lunga della lezione 5.2. La perdita media è dominata da ciò che è frequente: l'italiano di oggi, l'inglese, il codice. Le forme rare di un testimone del Cinquecento stanno nella coda, e la loro voce nella media è quasi impercettibile. Un modello può migliorare molto in media e pochissimo su `segne`. Peggio: diventando più bravo a prevedere l'italiano standard, il suo prior verso *segno* può addirittura rafforzarsi.

### Verifica

<details><summary>Che cosa dice la formula C ≈ 6 · N · D?</summary>

Che il calcolo necessario per addestrare un modello è circa sei operazioni per ogni parametro e per ogni token di addestramento: due per la previsione e quattro per la retropropagazione.
</details>

<details><summary>Che cosa vuol dire che la perdita segue una legge di potenza?</summary>

Che ogni raddoppio delle risorse riduce di una frazione fissa la distanza dal minimo: i miglioramenti sono regolari e prevedibili, ma ogni raddoppio vale meno del precedente in termini assoluti.
</details>

<details><summary>Perché oggi molti modelli sono addestrati con molti più di 20 token per parametro?</summary>

Perché un modello più piccolo costa meno a ogni uso. Si spende di più una volta, nell'addestramento, per risparmiare su milioni di utilizzi.
</details>

### Riepilogo in cinque righe

1. Le tre manopole sono parametri N, dati D e calcolo C, legati da C ≈ 6ND.
2. La perdita scende al crescere delle risorse lungo una legge di potenza, regolare e prevedibile.
3. Esiste un minimo irriducibile, l'incertezza propria della lingua.
4. A parità di calcolo conviene crescere insieme in parametri e dati; oggi si va oltre per risparmiare sull'uso.
5. Le leggi di scala parlano della media: le forme rare possono restare difficili anche quando il modello migliora.

## Livello 2 · Approfondito

### Lo stesso calcolo, speso in modi diversi

Il laboratorio usa la formula pubblicata da Hoffmann e colleghi per stimare la perdita di un modello in funzione di N e D. Fissiamo un budget di calcolo, 10²³ operazioni, e lo ripartiamo in sei modi diversi, dal modello piccolo con moltissimi dati al modello grande con pochi.

| parametri | token | token per parametro | perdita |
|---|---|---|---|
| 1 miliardo | 17.000 miliardi | 16.667 | 2,126 |
| 3 miliardi | 5.600 miliardi | 1.852 | 2,045 |
| 10 miliardi | 1.700 miliardi | 167 | **2,007** |
| 30 miliardi | 560 miliardi | 18,5 | 2,013 |
| 100 miliardi | 170 miliardi | 1,7 | 2,060 |
| 300 miliardi | 56 miliardi | 0,2 | 2,144 |

La perdita disegna una conca. Agli estremi, troppo piccolo o troppo affamato di dati, si spreca il calcolo. Il fondo della conca è largo e piatto: fra 10 e 30 miliardi di parametri la differenza è minima. È questa larghezza che permette di spostarsi verso modelli più piccoli pagando poco in qualità.

### Un dettaglio onesto sulla regola dei 20

Nel laboratorio cercherete il fondo esatto della conca con una ricerca più fine, e scoprirete che con questa formula cade intorno a 80 token per parametro, non a 20. Come mai? L'articolo di Hoffmann stimava il rapporto ottimale con tre metodi diversi; la regola dei 20 viene soprattutto dai primi due, mentre la formula che usiamo viene dal terzo. Una replica pubblicata nel 2024 da Tamay Besiroglu e colleghi ha poi messo in dubbio le costanti di quella formula. Non c'è nulla di scandaloso: è normale che una regola empirica sia un'approssimazione. Ma è una buona abitudine ricordare che «20 token per parametro» è un ordine di grandezza, non una costante di natura.

### Il prezzo dei dati

C'è una manopola che non si può girare all'infinito: i dati. Il testo scritto da esseri umani e disponibile pubblicamente non è illimitato, e diverse stime, come quelle del gruppo di ricerca Epoch AI, indicano che i modelli più grandi si stanno avvicinando al limite di ciò che esiste. Da qui tre strade, tutte in corso: ripetere i dati per più epoche, cosa che funziona fino a un certo punto; filtrare meglio per estrarre più valore da ogni token; generare dati sintetici con altri modelli. Per un filologo l'ultima strada merita attenzione: dati generati da modelli portano con sé il prior dei modelli che li hanno prodotti, e possono rafforzare le regolarizzazioni invece di correggerle.

### Nel vostro lavoro: quanto pesa un testimone

Facciamo un conto. La [Nota al testo](REPO:docs/Nota_al_testo.md) dichiara un segmento edito di circa 6.500 parole. Con circa 1,5 token per parola, sono intorno ai 10.000 token. In un addestramento da 15.000 miliardi di token, A 31 occuperebbe, se ci fosse, una frazione di 6,5 · 10⁻¹⁰: un token su un miliardo e mezzo. E anche se nei dati ci fossero cento testimoni affini, tutti nella loro grafia originale, il loro peso nella perdita media resterebbe invisibile.

Questa sproporzione è la ragione quantitativa del prior moderno. Ed è anche la ragione per cui non dovete aspettarvi che il prossimo modello, più grande, risolva da solo la regolarizzazione. Le [note editoriali](REPO:data/trascrizioni/A31_note-editoriali.md) lo mostrano nel piccolo: fra le unità 1-4 e le unità 5-6 i modelli sono cambiati, con una versione più recente di Claude, eppure all'unità cc. 3v-4r tutte e quattro le passate scrivono ancora `fù` per `fu`. E le stesse note avvertono che «nessuna graduatoria di stabilità regge da un'unità all'altra». La scala migliora la media; la vostra pagina va misurata pagina per pagina.

### Verifica

<details><summary>Perché il fondo della conca, nella tabella, è largo?</summary>

Perché vicino all'ottimo i due termini di errore, quello dovuto a pochi parametri e quello dovuto a pochi dati, si compensano: spostare il calcolo dall'uno all'altro cambia poco la perdita. Si può quindi scegliere un modello più piccolo, e più economico da usare, perdendo pochissimo.
</details>

<details><summary>Perché i dati sintetici possono essere un rischio per la trascrizione di testi antichi?</summary>

Perché sono prodotti da modelli che hanno già un prior verso le forme moderne e frequenti. Addestrare su quei dati rinforza le stesse attese, e quindi le stesse regolarizzazioni.
</details>

<details><summary>Se A 31 fosse nei dati di addestramento, il modello lo trascriverebbe bene?</summary>

Non necessariamente. Occuperebbe una frazione minuscola dei dati, probabilmente vista poche volte, e il suo peso sulla perdita sarebbe trascurabile rispetto all'italiano standard. Inoltre la trascrizione deve venire dall'immagine, non dal ricordo.
</details>

## Livello 3 · Esperto

### La formula di Hoffmann

Nella forma proposta per Chinchilla la perdita attesa è

L(N, D) = E + A / N^α + B / D^β

con le costanti stimate E = 1,69, A = 406,4, B = 410,7, α = 0,34, β = 0,28. E è l'entropia irriducibile, nelle unità della loro misura; il secondo termine è l'errore dovuto alla capacità finita del modello, il terzo quello dovuto ai dati finiti. Minimizzando L con il vincolo 6ND = C (moltiplicatori di Lagrange, o semplicemente sostituendo D = C / 6N e derivando) si trova che l'ottimo scala come N* ∝ C^a, D* ∝ C^b con a = β / (α + β) e b = α / (α + β). Con questi valori a ≈ 0,45 e b ≈ 0,55: al crescere del calcolo i dati ottimali crescono un po' più in fretta dei parametri. È per questo che nel laboratorio il rapporto ottimale sale da circa 50 a circa 130 token per parametro passando da 10²¹ a 10²⁵ operazioni. I primi due metodi dell'articolo davano invece a ≈ b ≈ 0,5, cioè un rapporto quasi costante, da cui la regola dei 20.

### Inferenza nel conto

Sardana e Frankle (2023) hanno esteso il conto includendo il costo d'uso: se un modello deve generare un numero T_inf di token nella sua vita, il costo totale è circa 6ND + 2N·T_inf. Quando T_inf è grande, l'ottimo si sposta verso N più piccolo e D più grande, cioè verso l'«addestramento oltre Chinchilla» che oggi è la norma.

### Media liscia, capacità a salti?

Se la perdita scende in modo liscio, come mai si legge spesso di capacità che «emergono» all'improvviso oltre una certa dimensione? Wei e colleghi (2022) hanno documentato molti di questi salti. Schaeffer, Miranda e Koyejo (2023) hanno mostrato che molti salti dipendono dalla metrica: se si misura con un criterio tutto o niente, come «la risposta è esattamente giusta», un miglioramento continuo della probabilità appare come un salto; con una metrica continua il salto spesso scompare. La lezione per la valutazione è importante, e la ritroveremo nel modulo 10: il modo in cui misurate decide che cosa vedete.

### Letture del livello 3

- Jared Kaplan e altri, *Scaling Laws for Neural Language Models*, 2020.
- Jordan Hoffmann e altri, *Training Compute-Optimal Large Language Models*, 2022, sezione 3.
- Tamay Besiroglu e altri, *Chinchilla Scaling: A replication attempt*, 2024.
- Nikhil Sardana, Jonathan Frankle, *Beyond Chinchilla-Optimal: Accounting for Inference in Language Model Scaling Laws*, 2023.
- Rylan Schaeffer, Brando Miranda, Sanmi Koyejo, *Are Emergent Abilities of Large Language Models a Mirage?*, NeurIPS 2023.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Andrej Karpathy, *Intro to Large Language Models* (YouTube, 2023), la parte sulle leggi di scala | 20 min | il grafico della perdita contro parametri e dati | perché, secondo lui, le aziende sono disposte a spendere tanto? |
| 2 | Kaplan e altri, 2020, figura 1 e sezione 1.1 | 40 min | le tre rette in scala logaritmica | che cosa significa che sono rette in quella scala? |
| 3 | Hoffmann e altri, 2022, figura 1 e tabella 3 | 40 min | il confronto fra Chinchilla e Gopher; le stime dei token ottimali | quanti token servirebbero, secondo la tabella, per un modello da 175 miliardi di parametri? |
| 4 | Epoch AI, pagine sulle tendenze del calcolo di addestramento e sulla disponibilità di dati (epoch.ai) | 40 min | come cresce il calcolo dei modelli di frontiera | che cosa limiterà prima la crescita: calcolo, dati, energia? |
| 5 | Schaeffer e altri, 2023, figure 2 e 3 | 30 min | lo stesso dato misurato con due metriche | quale metrica usereste per valutare la conservazione di `segne`, `mesa`, `Colleggio`? |

## Percorsi trasversali che passano da qui

- **L'AI in un progetto di ricerca** (moduli 3 → 5 → 11 → 12): le leggi di scala spiegano l'economia dell'ecosistema, chi può permettersi di addestrare un modello, perché i modelli piccoli addestrati a lungo sono diventati la norma, e perché un progetto di edizione non può aspettarsi che il problema della coda si risolva da sé.
- **La matematica minima** (moduli 1 → 2 → 4 → 5): leggi di potenza, logaritmi e scala logaritmica sono gli strumenti per leggere ogni grafico di questo campo; il laboratorio vi fa trovare un minimo vincolato con un semplice ciclo.

## Laboratorio 5.3 · Il bilancio di un addestramento

**Che cosa vi serve**: Python 3, nient'altro. **Tempo**: 45 minuti.

### Passo 1. Eseguite il programma

Copiate il programma in un file `scala.py` ed eseguitelo con `python3 scala.py`.

```python
# Leggi di scala: il costo di un addestramento e la ripartizione fra parametri e dati.
# L(N, D) = E + A / N^alfa + B / D^beta, con le costanti pubblicate da Hoffmann e altri (2022).
E, A, B, alfa, beta = 1.69, 406.4, 410.7, 0.34, 0.28

def perdita(N, D):
    return E + A / N**alfa + B / D**beta

def calcolo(N, D):
    return 6 * N * D                      # operazioni in virgola mobile, stima classica

print("1. Stesso calcolo (1e23 operazioni), ripartito in modi diversi")
C = 1e23
for N in [1e9, 3e9, 1e10, 3e10, 1e11, 3e11]:
    D = C / (6 * N)
    print(f"   parametri {N:7.0e}  token {D:7.1e}  token/parametro {D/N:8.1f}  perdita {perdita(N, D):.3f}")

print("\n2. Lo stesso modello, sempre più dati")
N = 8e9
for D in [1.6e11, 1e12, 4e12, 1.5e13]:
    print(f"   token {D:7.1e}  ({D/N:5.0f} per parametro)  perdita {perdita(N, D):.3f}  calcolo {calcolo(N, D):.1e}")

print("\n3. Quanto pesa un testimone")
token_A31 = 6500 * 1.5                    # circa 6.500 parole edite, circa 1,5 token per parola
D = 1.5e13
print(f"   A 31 edito: circa {token_A31:.0f} token; in {D:.1e} token di addestramento")
print(f"   ne occupa una frazione di {token_A31 / D:.1e}, cioè uno su {D / token_A31:.1e}")
```

Dovete ottenere esattamente questo:

```
1. Stesso calcolo (1e23 operazioni), ripartito in modi diversi
   parametri   1e+09  token 1.7e+13  token/parametro  16666.7  perdita 2.126
   parametri   3e+09  token 5.6e+12  token/parametro   1851.9  perdita 2.045
   parametri   1e+10  token 1.7e+12  token/parametro    166.7  perdita 2.007
   parametri   3e+10  token 5.6e+11  token/parametro     18.5  perdita 2.013
   parametri   1e+11  token 1.7e+11  token/parametro      1.7  perdita 2.060
   parametri   3e+11  token 5.6e+10  token/parametro      0.2  perdita 2.144

2. Lo stesso modello, sempre più dati
   token 1.6e+11  (   20 per parametro)  perdita 2.164  calcolo 7.7e+21
   token 1.0e+12  (  125 per parametro)  perdita 2.044  calcolo 4.8e+22
   token 4.0e+12  (  500 per parametro)  perdita 1.986  calcolo 1.9e+23
   token 1.5e+13  ( 1875 per parametro)  perdita 1.949  calcolo 7.2e+23

3. Quanto pesa un testimone
   A 31 edito: circa 9750 token; in 1.5e+13 token di addestramento
   ne occupa una frazione di 6.5e-10, cioè uno su 1.5e+09
```

Domanda: nella sezione 2, passare da 20 a 1.875 token per parametro moltiplica il calcolo per quasi cento. Di quanto scende la perdita? Vale la pena?

<details><summary>Risposta</summary>

Scende da 2,164 a 1,949, cioè di circa il 10%. Dal punto di vista del solo addestramento è uno spreco: con lo stesso calcolo si otterrebbe un modello migliore più grande. Ma il modello resta da 8 miliardi di parametri, quindi economico da usare. Se verrà usato moltissimo, il calcolo in più si ripaga.
</details>

### Passo 2. Cambiate il budget

Cambiate `C = 1e23` in `C = 1e21`, e per coerenza il titolo in `(1e21 operazioni)`. Eseguite. Poi provate con `1e25`. Nel primo caso il minimo della sezione 1 cade a 3 miliardi di parametri (perdita 2,336); nel secondo a 100 miliardi (perdita 1,845). Domanda: che cosa succede alla perdita minima ogni volta che moltiplicate il budget per cento?

<details><summary>Risposta</summary>

Scende: da circa 2,34 a circa 2,01 a circa 1,85. Ma ogni centuplicazione del calcolo guadagna meno della precedente: 0,33, poi 0,16. È la legge di potenza: il miglioramento è garantito, ma sempre più costoso.
</details>

### Passo 3. Trovate il fondo della conca

Rimettete `C = 1e23`. In fondo al programma aggiungete questo blocco, che prova 120 dimensioni diverse fra 10⁷ e 10¹³ parametri e tiene la migliore per tre budget:

```python

print("\n4. Dove cade l'ottimo, per budget diversi")
for C in [1e21, 1e23, 1e25]:
    migliore = min((perdita(N, C / (6 * N)), N) for N in [10 ** (k / 20) for k in range(140, 260)])
    L, N = migliore
    D = C / (6 * N)
    print(f"   calcolo {C:.0e}: parametri {N:.1e}, token {D:.1e}, {D/N:.0f} token per parametro, perdita {L:.3f}")
```

Dovete ottenere:

```
4. Dove cade l'ottimo, per budget diversi
   calcolo 1e+21: parametri 1.8e+09, token 9.4e+10, 53 token per parametro, perdita 2.329
   calcolo 1e+23: parametri 1.4e+10, token 1.2e+12, 84 token per parametro, perdita 2.005
   calcolo 1e+25: parametri 1.1e+11, token 1.5e+13, 132 token per parametro, perdita 1.845
```

Domanda: questi rapporti non sono 20. Vuol dire che la regola di Chinchilla è sbagliata?

<details><summary>Risposta</summary>

Vuol dire che regole diverse escono da metodi di stima diversi. Questa formula, il terzo metodo dell'articolo, dà un ottimo che si sposta verso più dati al crescere del calcolo; gli altri due metodi davano un rapporto circa costante, intorno a 20. Una replica successiva ha messo in dubbio proprio le costanti di questa formula. «Venti token per parametro» resta un buon ordine di grandezza, non un numero esatto.
</details>

### Passo 4. Ogni raddoppio vale meno

Aggiungete ancora questo blocco in fondo:

```python

print("\n5. Ogni raddoppio vale meno del precedente")
N, D = 1e9, 2e10
for _ in range(6):
    print(f"   parametri {N:.1e}, token {D:.1e}: perdita {perdita(N, D):.3f}, sopra il minimo E di {perdita(N, D) - E:.3f}")
    N, D = 2 * N, 2 * D
```

Dovete ottenere:

```
5. Ogni raddoppio vale meno del precedente
   parametri 1.0e+09, token 2.0e+10: perdita 2.580, sopra il minimo E di 0.890
   parametri 2.0e+09, token 4.0e+10: perdita 2.411, sopra il minimo E di 0.721
   parametri 4.0e+09, token 8.0e+10: perdita 2.275, sopra il minimo E di 0.585
   parametri 8.0e+09, token 1.6e+11: perdita 2.164, sopra il minimo E di 0.474
   parametri 1.6e+10, token 3.2e+11: perdita 2.075, sopra il minimo E di 0.385
   parametri 3.2e+10, token 6.4e+11: perdita 2.002, sopra il minimo E di 0.312
```

Domanda: dividete ogni valore della colonna «sopra il minimo» per il precedente. Che cosa trovate, e da dove viene quel numero?

<details><summary>Risposta</summary>

Un rapporto quasi costante, circa 0,81. Raddoppiando N e D insieme, i due termini A / N^α e B / D^β si moltiplicano per 2^−0,34 ≈ 0,79 e 2^−0,28 ≈ 0,82: ogni raddoppio toglie circa un quinto dell'eccesso rimasto. È la firma della legge di potenza.
</details>

### Passo 5. Il vostro testimone

Nella sezione 3 sostituite `6500` con una stima delle parole dell'intero manoscritto A 31, se la conoscete, o di un vostro corpus di lavoro. Provate anche a cambiare `D = 1.5e13` con valori dieci volte più piccoli o più grandi. Annotate la frazione ottenuta.

<details><summary>Che cosa osservare</summary>

Qualunque stima ragionevole dia, la frazione resta nell'ordine dei miliardesimi o meno. Nessun testimone singolo, e nemmeno un corpus specialistico di qualche milione di parole, sposta la perdita media di un modello generalista. Se si vuole che un modello conosca una grafia, bisogna o adattarlo con un addestramento mirato, come vedremo nella prossima lezione, o dargli la grafia nel contesto, con esempi e regole, come fa il Prompt A.
</details>
