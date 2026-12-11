# Lezione 1.3 · La discesa del gradiente: scendere nella nebbia

**Parte**: Modulo 1 · Imparare dai dati · lezione 3 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, un'ora · laboratorio, un'ora
**Percorsi**: P5

## Dove eravamo rimasti

Abbiamo due pezzi. Dalla lezione 1.1: un modello è una funzione con delle manopole, e imparare vuol dire regolarle. Dalla lezione 1.2: per regolarle serve un numero che dica quanto si sbaglia, la perdita, e la scelta di quel numero decide che cosa il modello imparerà.

Ci manca il pezzo centrale: *come* si regolano le manopole. Nella lezione 1.1 abbiamo provato tutte le combinazioni di una griglia, e abbiamo visto che con dieci manopole servirebbero mesi, con miliardi l'eternità. Oggi vediamo il metodo con cui si addestrano davvero tutti i modelli di cui parliamo in questo corso, dal più piccolo al più grande. Si chiama **discesa del gradiente**. L'idea si spiega in una frase, e questa lezione serve a capirla fino in fondo.

## Livello 1 · Essenziale

### Un paesaggio fatto di errori

Cominciamo con un'immagine. Prendete le due manopole del nostro modello, `w` e `b`. Ogni combinazione di valori è un punto su una carta geografica: `w` è la longitudine, `b` la latitudine. Ora, in ogni punto, misurate la perdita, cioè quanto sbaglia il modello con quelle manopole, e usatela come **altitudine**.

Ottenete un paesaggio. Dove le manopole sono regolate male, la perdita è alta: montagne. Dove sono regolate bene, la perdita è bassa: valli. Il punto più basso di tutti è il modello migliore.

Con due manopole il paesaggio si può disegnare, come una carta con le curve di livello. Addestrare il modello vuol dire trovare il fondo della valle.

### La nebbia

Ora il problema vero. Con miliardi di manopole il paesaggio ha miliardi di dimensioni. Nessuno può disegnarlo, nessuno può vederlo. È come trovarsi in montagna in mezzo a una nebbia fittissima: non vedete il fondo valle, non vedete neppure a due metri.

Che cosa fate? Una cosa sola potete fare: sentire con i piedi da che parte il terreno scende. Lì dove siete, la pendenza la percepite. Allora fate un piccolo passo in discesa. Poi vi fermate, sentite di nuovo la pendenza, fate un altro piccolo passo. E così via.

Non sapete dove sia il fondo. Ma ogni passo vi porta un po' più in basso. E se il paesaggio non è troppo traditore, a forza di passi ci arrivate.

Questa è la discesa del gradiente (in inglese *gradient descent*). È tutto qui.

### La pendenza sotto i piedi

Che cosa vuol dire, per un modello, «sentire la pendenza»? Vuol dire chiedersi, per ogni manopola: **se la giro di pochissimo, la perdita sale o scende, e di quanto?**

Questo numero, per una singola manopola, si chiama **derivata**. La lista delle derivate, una per ogni manopola, si chiama **gradiente** (*gradient*). Il gradiente è la pendenza sotto i piedi, in tutte le direzioni insieme.

Ricordate la lezione 1.1? Guardando gli scarti della teoria `w` = 1,5 e `b` = 15, che erano tutti negativi e crescevano con le righe, avevamo capito a occhio che `w` andava aumentato. Il gradiente fa la stessa cosa, ma con un numero preciso e per tutte le manopole insieme.

Facciamolo davvero. Nel punto `w` = 1,5, `b` = 15, con la perdita quadratica della lezione 1.2, il gradiente vale circa (−255; −8,5). Come si legge?

- Il primo numero, −255, dice: se aumentate `w` di un pochino, la perdita *scende*, e scende in fretta. La pendenza in quella direzione è ripida.
- Il secondo, −8,5, dice: se aumentate `b`, anche la perdita scende, ma molto più piano.

Il segno meno vuol dire «aumentando, si scende». Un segno più vorrebbe dire «aumentando, si sale».

### Il passo

Adesso la regola per muoversi. È una riga sola, ed è la riga più importante di tutto il corso:

nuovo valore = vecchio valore − passo × derivata

Perché il meno? Perché la derivata indica la direzione in cui la perdita *sale*, e noi vogliamo andare dall'altra parte. Se la derivata è negativa, come le nostre, togliere un numero negativo vuol dire aggiungere: la manopola aumenta. Esattamente quello che volevamo.

E il «passo»? È un numero piccolo, scelto da voi, che decide quanto lungo è ogni passo nella nebbia. Si chiama **passo di apprendimento** (*learning rate*). Nel laboratorio usiamo 0,0005. Quindi la nuova `w` è 1,5 − 0,0005 × (−255) ≈ 1,628. La nuova `b` è 15 − 0,0005 × (−8,5) ≈ 15,004.

Che cosa è successo alla perdita? Prima del passo valeva 25,9. Dopo un solo passo vale 5,37. È scesa di quasi cinque volte, con un calcolo che costa pochissimo.

### E poi si ripete

Si ricalcola il gradiente nel nuovo punto, si fa un altro passo, e così via. Nel laboratorio, dopo duecentomila passi, il modello arriva a `w` = 1,923 e `b` = 8,053, con perdita 1,537. È il fondo della valle: ripetendo ancora, i numeri non cambiano più.

Duecentomila passi vi sembreranno tanti. Lo sono, per due manopole: nella lezione 1.4 vedremo perché e come si fa molto meglio. Ma notate la differenza di fondo con la ricerca a griglia. La griglia doveva provare *tutte* le combinazioni. La discesa ne visita solo una per passo, sempre quella giusta per andare in basso. E il costo di ogni passo cresce in proporzione al numero di manopole, non in modo esplosivo come la griglia. È questo che rende possibile addestrare un modello con miliardi di parametri.

### Verifica

<details><summary>Che cos'è il gradiente, detto con l'immagine della montagna nella nebbia?</summary>

È la pendenza del terreno sotto i piedi, in tutte le direzioni: per ogni manopola, dice se girandola un pochino la perdita sale o scende, e quanto rapidamente.
</details>

<details><summary>Perché nella regola di aggiornamento c'è un meno davanti al gradiente?</summary>

Perché il gradiente indica la direzione in cui la perdita sale, e noi vogliamo scendere: ci si muove nella direzione opposta.
</details>

<details><summary>Perché la discesa del gradiente funziona dove la ricerca a griglia fallisce?</summary>

Perché non prova tutte le combinazioni: a ogni passo calcola in quale verso girare ogni manopola e si muove solo in quella direzione. Il costo di un passo cresce con il numero di manopole in modo proporzionale, non esponenziale.
</details>

### Riepilogo in cinque righe

1. La perdita, calcolata per ogni combinazione di parametri, forma un paesaggio: addestrare vuol dire trovarne il punto più basso.
2. Il paesaggio non si vede, ma in ogni punto si può calcolare la pendenza: il gradiente.
3. Il gradiente dice, per ogni parametro, se aumentandolo la perdita sale o scende.
4. Si aggiorna ogni parametro sottraendo il passo di apprendimento per la sua derivata, e si ripete.
5. È il metodo con cui si addestrano tutti i modelli del corso, dalla retta all'LLM.

## Livello 2 · Approfondito

### Un passo fatto a mano, dall'inizio alla fine

Al livello 1 vi ho dato il gradiente già calcolato. Facciamo adesso un caso così piccolo da poterlo fare con carta e matita. Due soli esempi: (1, 3) e (2, 5). La retta giusta, a occhio, è `w` = 2, `b` = 1: per x = 1 dà 3, per x = 2 dà 5. Vediamo se la discesa la trova, partendo da `w` = 0, `b` = 0, con passo 0,1.

Primo: le previsioni. Con le manopole a zero, la retta prevede 0 e 0. Gli scarti sono 0 − 3 = −3 e 0 − 5 = −5. La perdita quadratica è (9 + 25) / 2 = 17.

Secondo: il gradiente. Lo ricaviamo al livello 3; qui basta la regola pratica. La derivata rispetto a `b` è la media di due volte gli scarti: (2 × (−3) + 2 × (−5)) / 2 = −8. La derivata rispetto a `w` è la stessa cosa, ma ogni scarto moltiplicato per il suo x: (2 × (−3) × 1 + 2 × (−5) × 2) / 2 = (−6 − 20) / 2 = −13.

Fermiamoci su questa seconda regola, perché ha un senso intuitivo. Perché ogni scarto si moltiplica per il suo x? Perché `w` conta di più negli esempi con x grande. Se il modello sbaglia su una carta di 36 righe, `w` ne è responsabile 36 volte; se sbaglia su una carta di 18, solo 18 volte. Il gradiente distribuisce la colpa in proporzione alla responsabilità. Tenete a mente questa idea: nel modulo 2 diventerà la retropropagazione, che è lo stesso ragionamento applicato a una rete di milioni di manopole collegate fra loro.

Terzo: il passo. `w` = 0 − 0,1 × (−13) = 1,3. `b` = 0 − 0,1 × (−8) = 0,8.

Quarto: il controllo. Le nuove previsioni sono 1,3 + 0,8 = 2,1 e 2,6 + 0,8 = 3,4. Gli scarti −0,9 e −1,6. La perdita (0,81 + 2,56) / 2 ≈ 1,69. Da 17 a 1,69 in un passo. Il laboratorio vi fa continuare: dopo dieci passi la perdita è 0,002, dopo mille il modello è a `w` = 2,000 e `b` = 1,000.

### Il gradiente «a tentoni»

C'è un modo più rozzo di calcolare la pendenza, e conviene conoscerlo perché rende tutto tangibile. Girate la manopola `w` di un milionesimo in su, misurate la perdita; giratela di un milionesimo in giù, misuratela di nuovo; la differenza divisa per due milionesimi è la pendenza. Si chiama **differenza finita**. Nel laboratorio il programma calcola il gradiente nei due modi, con la formula e a tentoni, e i numeri coincidono fino alla terza cifra decimale: (−255,25; −8,5) in entrambi i casi.

Perché allora non si usa sempre il metodo a tentoni? Perché costa due misure della perdita *per ogni manopola*. Con due manopole sono quattro misure, niente. Con un miliardo di manopole sono due miliardi di misure per un solo passo. La formula invece dà tutte le derivate insieme, con un costo paragonabile a quello di una sola misura. Trovare la formula per una rete complicata è il problema che risolve la retropropagazione, nel modulo 2. Ma il metodo a tentoni resta prezioso: è il modo standard di *controllare* che la formula sia giusta.

### Primi passi lunghi, ultimi passi lenti

Guardate di nuovo i numeri del laboratorio sulle otto carte. Al primo passo la perdita crolla da 25,9 a 5,37. Al decimo è 3,86. Al centesimo 3,84. Al millesimo 3,65. Poi, molto lentamente, scende fino a 1,537.

Che cosa sta succedendo? Il primo passo ha sistemato `w`, che aveva una pendenza ripida: −255. Poi resta da sistemare `b`, che aveva una pendenza dolce: −8,5. E con un passo di apprendimento piccolo, adatto alla direzione ripida, nella direzione dolce ci si muove a passi di formica. Il paesaggio non è una scodella rotonda: è una valle lunga e stretta, con le pareti ripide in una direzione e il fondo quasi piatto nell'altra. È il tema della lezione 1.4, ed è uno dei problemi pratici più importanti dell'addestramento.

### Nel vostro lavoro: correggere un prompt somiglia a una discesa, ma senza gradiente

Pensate a come sono nate le versioni del Prompt B. Dalla v2.1 alla v2.2 e alla v2.3 avete guardato gli errori delle passate, cioè gli scarti, e avete cambiato il prompt nella direzione che li riduceva: una regola sul richiamo, una sulla gerarchia prima dell'arresto. È un procedimento iterativo, passo per passo, guidato dagli errori. Somiglia molto a una discesa.

Ma c'è una differenza che conviene vedere bene. Per un prompt non esiste un gradiente: non c'è una formula che dica di quanto cambia la densità di intervento se si cambia una parola della regola N8. Voi procedete a tentoni, come la differenza finita, e ogni tentativo costa passate vere e ore di validazione. Per questo ogni passo va scelto con cura, ed è per questo che il protocollo registra la versione con cui ciascun tratto è stato prodotto. Non potete permettervi duecentomila passi.

### Verifica

<details><summary>Nel passo a mano, perché la derivata rispetto a w è −13 e quella rispetto a b solo −8?</summary>

Perché nella derivata rispetto a w ogni scarto è moltiplicato per il suo x: lo scarto −5 dell'esempio con x = 2 conta doppio. w pesa di più negli esempi con x grande, e il gradiente gli attribuisce più responsabilità.
</details>

<details><summary>A che cosa serve, in pratica, il gradiente calcolato «a tentoni»?</summary>

A controllare che il gradiente calcolato con la formula sia corretto: costa troppo per addestrare un modello grande, ma è il riscontro standard.
</details>

<details><summary>Perché, sulle otto carte, la perdita crolla al primo passo e poi scende lentissima?</summary>

Perché la valle è stretta e lunga: la direzione di w è ripida e si sistema subito, quella di b è quasi piatta e con un passo piccolo ci si muove pochissimo.
</details>

## Livello 3 · Esperto

### Le derivate, ricavate

La perdita quadratica con n esempi è

L(w, b) = (1/n) · Σᵢ (w·xᵢ + b − yᵢ)²

Chiamiamo eᵢ = w·xᵢ + b − yᵢ lo scarto dell'esempio i. La derivata di u² rispetto a una variabile è 2u per la derivata di u (regola della catena, *chain rule*). La derivata di eᵢ rispetto a w è xᵢ, rispetto a b è 1. Quindi:

∂L/∂w = (1/n) · Σᵢ 2·eᵢ·xᵢ    ∂L/∂b = (1/n) · Σᵢ 2·eᵢ

Il simbolo ∂ si legge «derivata parziale»: la derivata rispetto a una variabile tenendo ferme le altre. Il vettore ∇L = (∂L/∂w, ∂L/∂b) è il gradiente, e l'aggiornamento si scrive

θ ← θ − η · ∇L(θ)

con θ il vettore dei parametri ed η (eta) il passo. La regola della catena che avete appena usato per un solo scarto è, applicata a molti strati in sequenza, esattamente la retropropagazione del modulo 2.

### Perché proprio quella direzione

Fra tutte le direzioni in cui potete fare un piccolo passo, quella opposta al gradiente è quella in cui la perdita scende più rapidamente. È un risultato elementare del calcolo differenziale: la variazione della perdita per un piccolo spostamento d è circa ∇L · d, un prodotto scalare, e il prodotto scalare con un vettore di lunghezza fissata è minimo quando d punta in verso opposto a ∇L. Ritroverete il prodotto scalare nel modulo 3 come misura di somiglianza fra vettori: qui misura quanto uno spostamento «va d'accordo» con la pendenza.

Il metodo è antico. È di solito attribuito ad Augustin-Louis Cauchy, che lo propose nel 1847 per risolvere sistemi di equazioni in astronomia. Più di un secolo e mezzo dopo, è ancora il cuore dell'addestramento dei modelli linguistici, nelle varianti che vedrete nel modulo 2.

### Perché non risolvere direttamente

Per la retta, in realtà, la discesa non serve. Esiste una formula chiusa che dà i parametri ottimali in un colpo: è il metodo dei **minimi quadrati**, pubblicato da Legendre nel 1805 e sviluppato da Gauss. Il laboratorio della lezione 1.5 la usa. Sulle otto carte dà `w` ≈ 1,9225 e `b` ≈ 8,0528, gli stessi valori a cui arriva la discesa.

Perché allora la discesa? Perché la formula chiusa esiste solo per modelli lineari con perdita quadratica. Basta una curva nel modello, come quella del neurone del modulo 2, e la formula non c'è più. La discesa del gradiente invece funziona per qualunque modello di cui si possa calcolare la derivata.

C'è anche una differenza di paesaggio. Per la retta con perdita quadratica il paesaggio è una scodella (in termini tecnici, la perdita è **convessa**): una sola valle, e da qualunque punto si parta si arriva allo stesso fondo. Il laboratorio ve lo fa verificare partendo da `w` = 4, `b` = −20. Per le reti neurali il paesaggio non è convesso: ci sono molte valli, selle, altipiani, e il punto di arrivo dipende da dove si parte. Che questo, nella pratica, crei meno problemi di quanto si temesse è una delle sorprese della ricerca recente, e ne parliamo nella lezione 1.4.

### Letture del livello 3

- Goodfellow, Bengio, Courville, *Deep Learning*, 2016, sezione 4.3 («Gradient-Based Optimization»).
- Augustin-Louis Cauchy, *Méthode générale pour la résolution des systèmes d'équations simultanées*, «Comptes rendus de l'Académie des sciences», 1847: due pagine, di interesse storico.
- Andrej Karpathy, *The spelled-out intro to neural networks and backpropagation: building micrograd* (YouTube, 2022): la regola della catena costruita a mano, passo per passo.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | 3Blue1Brown, *Gradient descent, how neural networks learn* (serie *Neural networks*, capitolo 2, [3blue1brown.com](https://www.3blue1brown.com/topics/neural-networks)) | 25 min | l'immagine della pallina che rotola nel paesaggio | che cosa rappresenta, nel video, ciascuna coordinata del gradiente? |
| 2 | Google, *Machine Learning Crash Course*, modulo «Linear regression», sezione sulla discesa del gradiente | 30 min | la curva della perdita che scende con le iterazioni | la loro curva ha la stessa forma della nostra (crollo iniziale, poi lentezza)? |
| 3 | Karpathy, *building micrograd*, prima ora | 60 min | il calcolo della derivata «a tentoni» con un h piccolo | dove Karpathy usa la differenza finita per controllare il suo gradiente? |
| 4 | Goodfellow, Bengio, Courville, sezione 4.3 | 40 min | la figura con la parabola e la discesa | perché il gradiente nullo non garantisce di essere nel minimo? |
| 5 | Nel repository: [CHANGELOG](REPO:CHANGELOG.md) | 20 min | la sequenza delle versioni dei prompt e i loro motivi | quali passi della sequenza sono stati «lunghi» e quali «corti»? |

## Percorsi trasversali che passano da qui

- **La matematica minima** (moduli 1 → 2 → 3 → 4 → 5): qui compaiono la derivata, il gradiente e la regola della catena; nel modulo 2 la regola della catena applicata strato per strato diventa la retropropagazione, e il prodotto scalare usato qui per spiegare la direzione di discesa torna nel modulo 3 come misura di somiglianza.

## Laboratorio 1.3 · La discesa, un passo alla volta

**Che cosa vi serve**: Python 3, nient'altro. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Copiate in `discesa.py` ed eseguite.

```python
# Discesa del gradiente sulle otto carte (dati COSTRUITI, lezione 1.1).
carte = [(18, 44), (20, 45), (22, 51), (25, 55),
         (28, 63), (30, 64), (33, 73), (36, 77)]

def perdita(w, b):                       # errore quadratico medio
    return sum((w * x + b - y) ** 2 for x, y in carte) / len(carte)

def gradiente(w, b):                     # le due derivate, dalla formula
    n = len(carte)
    gw = sum(2 * (w * x + b - y) * x for x, y in carte) / n
    gb = sum(2 * (w * x + b - y) for x, y in carte) / n
    return gw, gb

def gradiente_a_tentoni(w, b, h=1e-6):   # le stesse derivate, "tastando" il terreno
    gw = (perdita(w + h, b) - perdita(w - h, b)) / (2 * h)
    gb = (perdita(w, b + h) - perdita(w, b - h)) / (2 * h)
    return gw, gb

w, b = 1.5, 15.0                         # la teoria iniziale della lezione 1.1
print("perdita iniziale:", round(perdita(w, b), 3))
print("gradiente dalla formula:  ", [round(g, 3) for g in gradiente(w, b)])
print("gradiente a tentoni:      ", [round(g, 3) for g in gradiente_a_tentoni(w, b)])

passo = 0.0005
for t in range(1, 200001):
    gw, gb = gradiente(w, b)
    w = w - passo * gw                   # un passo contro la pendenza
    b = b - passo * gb
    if t in (1, 2, 10, 100, 1000, 10000, 100000, 200000):
        print(f"passo {t:6d}: w={w:6.3f}  b={b:6.3f}  perdita={perdita(w, b):7.3f}")
```

Dovete ottenere (l'esecuzione richiede qualche secondo):

```
perdita iniziale: 25.938
gradiente dalla formula:   [-255.25, -8.5]
gradiente a tentoni:       [-255.25, -8.5]
passo      1: w= 1.628  b=15.004  perdita=  5.370
passo      2: w= 1.661  b=15.005  perdita=  3.966
passo     10: w= 1.673  b=15.003  perdita=  3.861
passo    100: w= 1.674  b=14.973  perdita=  3.841
passo   1000: w= 1.684  b=14.680  perdita=  3.650
passo  10000: w= 1.768  b=12.353  perdita=  2.427
passo 100000: w= 1.920  b= 8.110  perdita=  1.537
passo 200000: w= 1.923  b= 8.053  perdita=  1.537
```

Domanda: fra il passo 10 e il passo 1000, `b` scende da 15,003 a 14,680. Che cosa vi dice questo sulla forma della valle?

<details><summary>Risposta</summary>

Che nella direzione di b il fondo è quasi piatto: la pendenza è piccola e con questo passo ci si muove di pochi millesimi per volta. Nella direzione di w, invece, la valle è ripida e si sistema in due passi. Una valle lunga e stretta: lezione 1.4.
</details>

### Passo 2. Il passo a mano, verificato

Sostituite le prime righe in modo da avere i due esempi del livello 2, la partenza da zero e il passo 0,1:

```python
carte = [(1, 3), (2, 5)]
```

(cancellate la seconda riga della lista originale), poi `w, b = 0.0, 0.0` e `passo = 0.1`. Eseguite. Le prime righe devono essere:

```
perdita iniziale: 17.0
gradiente dalla formula:   [-13.0, -8.0]
gradiente a tentoni:       [-13.0, -8.0]
passo      1: w= 1.300  b= 0.800  perdita=  1.685
passo      2: w= 1.710  b= 1.050  perdita=  0.169
passo     10: w= 1.909  b= 1.147  perdita=  0.002
```

e dal passo 1000 in poi `w= 2.000  b= 1.000  perdita=  0.000`. Domanda: confrontate con il calcolo a mano del livello 2. Che cosa notate su `b` fra il passo 2 e il passo 10?

<details><summary>Risposta</summary>

I numeri del primo passo coincidono con quelli fatti a mano (1,3; 0,8; perdita 1,685). Poi b sale oltre il valore giusto (al passo 10 vale 1,147) e torna indietro solo più tardi verso 1,000. La discesa non va in linea retta verso il minimo: corregge le due manopole insieme, e una può superare il suo valore mentre l'altra si sistema.
</details>

### Passo 3. Contate quanto costa il gradiente a tentoni

Rimettete il programma originale. Senza eseguire nulla, rispondete: per calcolare il gradiente a tentoni nel punto iniziale, quante volte il programma calcola la perdita? E quante ne servirebbero per un modello con 175 miliardi di parametri?

<details><summary>Risposta</summary>

Quattro: due per w (più h e meno h), due per b. In generale due per parametro: 350 miliardi di calcoli della perdita per un solo passo, ciascuno su tutti i dati. Per questo serve una formula per il gradiente, e per le reti la fornisce la retropropagazione (modulo 2).
</details>

### Passo 4. Partite da un altro punto

Nel programma originale sostituite `w, b = 1.5, 15.0` con `w, b = 4.0, -20.0`. Eseguite. Le prime e le ultime righe devono essere:

```
perdita iniziale: 883.75
gradiente dalla formula:   [1578.5, 54.0]
...
passo 200000: w= 1.923  b= 8.051  perdita=  1.537
```

Domanda: perché ora il gradiente è positivo, e che cosa vi dice il punto d'arrivo?

<details><summary>Risposta</summary>

Partendo con w = 4 il modello sovrastima: aumentare ancora w farebbe salire la perdita, e la derivata è positiva. La regola col meno fa scendere w. Il punto d'arrivo è (quasi) lo stesso di prima: per una retta con perdita quadratica il paesaggio ha una sola valle, e da ovunque si parta si arriva al suo fondo.
</details>

### Passo 5. Sbagliate il segno

Tornate al programma originale. Nelle due righe di aggiornamento sostituite i meno con dei più (`w = w + passo * gw` e `b = b + passo * gb`), e riducete il ciclo a dieci passi: `for t in range(1, 11):`. Eseguite. Dovete ottenere:

```
passo      1: w= 1.372  b=14.996  perdita= 70.595
passo      2: w= 1.150  b=14.988  perdita=205.599
passo     10: w=-41.947  b=13.443  perdita=1407293.266
```

Domanda: che cosa avete costruito?

<details><summary>Risposta</summary>

Una salita del gradiente: ogni passo va nella direzione in cui la perdita cresce più in fretta, e in dieci passi la perdita supera il milione. Un singolo segno separa l'apprendimento dal suo contrario. È anche il controllo più semplice da fare quando un addestramento si comporta in modo strano: la perdita deve scendere.
</details>
