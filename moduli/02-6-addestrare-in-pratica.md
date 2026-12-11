# Lezione 2.6 · Addestrare in pratica, e che cosa resta nei pesi

**Parte**: Modulo 2 · Reti neurali e retropropagazione · lezione 6 di 6
**Durata**: livello 1, 35 minuti · livello 2, 35 minuti · livello 3, 45 minuti · laboratorio, un'ora
**Percorsi**: P1, P3, P4

## Dove eravamo rimasti

In cinque lezioni abbiamo costruito tutto il macchinario. Una retta non basta (2.1); il neurone aggiunge una piega (2.2); gli strati in fila si inventano rappresentazioni (2.3); la retropropagazione calcola in un colpo solo il gradiente di tutti i pesi (2.4); e quattro rimedi impediscono a quel gradiente di svanire o esplodere nelle reti profonde (2.5).

Oggi chiudiamo il modulo in due tempi. Prima entriamo in officina: gli accorgimenti pratici con cui si addestra davvero una rete, quelli che leggerete in qualunque articolo che descrive un modello linguistico. Poi facciamo un passo indietro e ci chiediamo che cosa resta, alla fine, dentro quei pesi. È la domanda che vi riguarda più da vicino, perché spiega che cosa potete e che cosa non potete fare quando un modello trascrive male A 31.

## Livello 1 · Essenziale

### Quattro decisioni di officina

Chi addestra una rete deve decidere quattro cose che la retropropagazione non decide. Su quanti esempi calcolare ogni passo. Come fare il passo. Quanto lungo farlo, e se cambiarlo nel tempo. Come impedire alla rete di imparare a memoria. Vediamole una alla volta.

### Lotti ed epoche

La prima la conoscete dal modulo 1. Il gradiente non si calcola su tutti gli esempi insieme, ma su un piccolo gruppo scelto a caso, il **lotto** (*batch*). Un passaggio completo su tutti gli esempi è un'**epoca** (*epoch*). Lotti grandi danno un gradiente più affidabile ma costano di più; lotti piccoli danno un gradiente rumoroso ma permettono molti passi. Nei modelli linguistici, secondo le descrizioni pubbliche, un lotto contiene in genere milioni di token, e il pre-addestramento passa sui dati una volta o poche volte: i dati sono così tanti che di epoche, in senso stretto, se ne fanno pochissime.

Il rumore del lotto piccolo, curiosamente, non è solo un difetto. Un gradiente un po' scosso aiuta a non fermarsi nella prima conca che si incontra, e si ritiene che contribuisca a trovare soluzioni che generalizzano meglio.

### La palla che rotola

La seconda decisione: come fare il passo. La discesa del gradiente del modulo 1 fa a ogni passo un movimento proporzionale alla pendenza del momento, e poi dimentica tutto. Immaginate di scendere a valle così in una gola stretta e lunga: la pendenza più forte è quella verso le pareti, non verso il fondo della gola. Fate un passo verso una parete, poi verso l'altra, poi di nuovo verso la prima, a zig zag, e lungo la gola avanzate pochissimo.

Il **momento** (*momentum*) cambia le regole: invece di un escursionista che a ogni passo decide da capo, mettete una palla che rotola. La palla accumula velocità nella direzione in cui scende con costanza, e le spinte a zig zag, che si alternano, si compensano. Lungo la gola accelera, contro le pareti oscilla sempre meno. Il prezzo è che una palla lanciata può superare il fondo e risalire dall'altra parte, prima di assestarsi: nel laboratorio lo vedrete con i numeri.

### Adam: un passo su misura per ogni parametro

Il terzo ingrediente è il più usato di tutti. La discesa semplice usa lo **stesso** passo per tutti i parametri. Ma i parametri non sono tutti uguali. Ricordate la retta del modulo 1, minuti in funzione delle righe? La pendenza arrivava al suo valore in fretta, l'intercetta lentissimamente. Il motivo è che il gradiente della pendenza è moltiplicato per il numero di righe, fra 10 e 38, e quindi è molto più grande di quello dell'intercetta. Un passo abbastanza piccolo da non far esplodere la pendenza è troppo piccolo per l'intercetta.

**Adam** (Kingma e Ba, 2014) risolve il problema tenendo, **per ogni parametro**, due memorie: la direzione media dei suoi gradienti recenti, come il momento, e la loro grandezza tipica. Poi divide l'una per l'altra. Un parametro con gradienti grandi fa passi moderati; un parametro con gradienti piccoli ma costanti fa passi relativamente lunghi; un parametro con gradienti che oscillano fa passi prudenti. Ognuno ha il suo passo su misura. Adam e la sua variante **AdamW** sono, nelle descrizioni pubbliche, lo standard per addestrare i transformer.

Se volete un'immagine dal vostro protocollo, pensate a come la scheda [PARAMETRI](REPO:docs/PARAMETRI.md) tratta la stabilizzazione: «si dichiara per tipo di errore e per modello, non sul solo totale, perché un tipo può essere assestato mentre un altro non lo è». Non un solo giudizio per tutti, ma una storia tenuta classe per classe. Adam fa lo stesso con i parametri.

### Il programma del passo

La quarta decisione: il passo deve essere sempre lo stesso? In genere no. All'inizio, con pesi casuali, la rete è fragile, e passi lunghi possono destabilizzarla: si comincia con un passo piccolo che cresce gradualmente, il **riscaldamento** (*warm-up*). Poi, verso la fine, si riduce il passo per assestarsi con precisione sul fondo. Questa curva, che cresce e poi decresce, si chiama **programma del passo** (*learning rate schedule*).

### Non imparare a memoria

Infine, la **regolarizzazione**: tutte le tecniche che servono contro il sovradattamento del modulo 1, la rete che memorizza gli esempi invece di generalizzare. Due sono le più note. Il **dropout** spegne a caso, durante l'addestramento, una parte dei neuroni a ogni passo: la rete non può affidarsi a un singolo percorso e deve distribuire ciò che sa. Il **decadimento dei pesi** (*weight decay*) spinge a ogni passo tutti i pesi un poco verso zero: sopravvivono solo quelli che servono davvero. Ma nei modelli linguistici la regolarizzazione più potente è un'altra: la quantità stessa dei dati. È difficile memorizzare ciò che si vede una volta sola.

### Che cosa sa una rete, e dove lo sa

Ora il passo indietro. Alla fine dell'addestramento, dove sta ciò che la rete ha imparato?

Nella rete XOR della lezione 2.3 potevamo indicarlo: un neurone era un NOR, un altro un NAND. Già lì, però, un neurone era sfumato, e cambiando il seme la scomposizione cambiava. In un modello con miliardi di pesi non c'è un posto in cui sia scritto «la `u` consonantica davanti a vocale si legge `v`», o «`fu` senza accento resta senza accento». Ci sono milioni di pesi il cui effetto combinato produce quel comportamento, **quando lo produce**. Questo ha tre conseguenze, e sono le tre cose più utili che vi porterete da questo modulo.

**Le regole apprese sono graduate.** Un modello non applica una regola: la applica quasi sempre, con eccezioni che dipendono dal contesto in modi che nessuno ha deciso. Funziona su cento righe e sbaglia sulla centunesima.

**Non si corregge una regola nei pesi.** Non potete aprire il modello e sistemare il peso che sbaglia, come correggereste una riga della *Nota al testo*. Potete cambiare l'ingresso, cioè il prompt e il contesto, oppure riaddestrare, che è un'altra impresa (modulo 11).

**Il vantaggio e il difetto hanno la stessa origine.** Le rappresentazioni che permettono a un modello di leggere una mano mai vista sono le stesse che lo spingono verso la forma frequente. Non si può avere l'uno senza il rischio dell'altro.

### Verifica

<details><summary>Che cosa fa il momento che la discesa semplice non fa?</summary>

Accumula la direzione dei passi precedenti, come una palla che rotola: accelera dove la discesa è costante e smorza le oscillazioni a zig zag. Il prezzo è che può superare il fondo prima di assestarsi.
</details>

<details><summary>Perché Adam converge più in fretta della discesa semplice sulla retta del modulo 1?</summary>

Perché dà a ogni parametro un passo su misura, dividendo la direzione media dei suoi gradienti per la loro grandezza tipica. L'intercetta, che ha gradienti piccoli, non è più costretta al passo minuscolo imposto dalla pendenza.
</details>

<details><summary>Perché non si può «correggere» dentro un modello la regola che gli fa scrivere `fù` per `fu`?</summary>

Perché quella regola non è scritta in nessun punto: è l'effetto combinato di moltissimi pesi, che servono anche a tutto il resto. Si può agire solo sull'ingresso (prompt, contesto, esempi) o riaddestrare il modello.
</details>

### Riepilogo in cinque righe

1. Si addestra su lotti di esempi; nei modelli linguistici sono enormi e i dati si vedono una volta o poche volte.
2. Il momento accumula la direzione dei passi; Adam dà a ogni parametro un passo su misura.
3. Il passo cresce all'inizio e decresce alla fine; dropout, decadimento dei pesi e abbondanza di dati frenano la memorizzazione.
4. Ciò che una rete sa è distribuito nei pesi: nessuna regola sta in un posto preciso.
5. Per questo le regole apprese sono graduate, e un modello si corregge solo cambiandone l'ingresso o riaddestrandolo.

## Livello 2 · Approfondito

### Tre modi di scendere, con i numeri

Il programma del laboratorio riprende i dati costruiti del modulo 1, minuti di lavoro in funzione delle righe di una carta, e li fa imparare con tre metodi. La retta migliore, calcolata con la formula esatta dei minimi quadrati, ha pendenza 1,917, intercetta 6,578 e perdita 2,549.

| metodo | epoche | pendenza | intercetta | perdita |
|---|---|---|---|---|
| discesa semplice, passo 0,001 | 100 | 2,151 | 0,227 | 7,18 |
| | 1.000 | 2,108 | 1,411 | 5,61 |
| | 5.000 | 1,993 | 4,513 | 3,04 |
| momento 0,99, passo 0,0001 | 100 | 1,590 | 0,604 | **202** |
| | 1.000 | 1,919 | 6,176 | 2,68 |
| | 5.000 | 1,917 | 6,578 | 2,549 |
| Adam, passo 0,1 | 100 | 2,087 | 2,297 | 4,75 |
| | 1.000 | 1,943 | 5,886 | 2,60 |
| | 5.000 | 1,917 | 6,578 | 2,549 |

Leggete la discesa semplice. Dopo cinquemila epoche la pendenza è quasi giusta, ma l'intercetta è ancora a 4,5 invece di 6,6. È il difetto che conoscete: un solo passo per due parametri di scala diversissima.

Leggete il momento. A cento epoche la perdita è 202, trenta volte peggio della discesa semplice: la palla ha preso velocità e ha superato il fondo, risalendo sull'altro versante. Poi si assesta, e a mille epoche ha quasi raggiunto la soluzione esatta, che a cinquemila tocca. Con un momento più debole, 0,9 invece di 0,99, nel laboratorio vedrete che il vantaggio sparisce: la palla rotola troppo poco.

Leggete Adam. Nessuna esplosione, nessun superamento vistoso, e a cinquemila epoche la soluzione esatta. Ma non è magia: nel laboratorio proverete il passo 0,01, e Adam si ferma a 5,558 di intercetta dopo cinquemila epoche; con il passo 1 arriva alla soluzione esatta già a mille. Anche Adam ha un passo da scegliere, solo che è molto meno capriccioso.

### Perché milioni di token per lotto

Perché i modelli linguistici usano lotti così grandi? Due ragioni. La prima è di macchina: le GPU sono veloci quando moltiplicano matrici grandi, e un lotto grande le tiene occupate. La seconda è statistica: il gradiente di un lotto è una stima del gradiente vero, e più esempi contiene meno è rumorosa. Esiste però un limite oltre il quale ingrandire il lotto non aiuta più, perché la stima è già abbastanza buona, e i passi diventano solo più costosi. Trovare quel punto fa parte del mestiere di chi addestra, e se ne parla nel modulo 5 con le leggi di scala.

### Nel vostro lavoro: la regola graduata e il prompt

Ora potete leggere le vostre [note editoriali](REPO:data/trascrizioni/A31_note-editoriali.md) come il resoconto di regole graduate.

Il Prompt A contiene la regola R3, «Accenti fedeli»: riprodurre esattamente gli accenti del testimone, senza aggiungerli dove mancano. È scritta, esplicita, con esempi. Eppure a c. 4r, nella riga 15, `fu sempre diuotissima` è diventato `fù` in tutte e quattro le passate dei due modelli. Due righe sotto, nella stessa facciata, c'è `fù mesa` con l'accento vero: è plausibile che il contesto vicino e le abitudini apprese abbiano spinto nella stessa direzione, e che insieme abbiano superato l'istruzione. La regola nel prompt sposta le probabilità; non le fissa.

E notate che la spinta non colpisce tutte le forme allo stesso modo. `segne` è diventato `segno` nelle passate di Gemini, «stabilmente, due volte su due». `Colleggio` è stato ridotto a `Collegio` dallo stesso modello due volte nella stessa unità, al livello A e al livello B, «con due prompt diversi e in sessioni separate». La forza della spinta varia da forma a forma, secondo quanto quella forma è lontana da ciò che i pesi considerano normale.

E il rimedio che avete scelto è esattamente quello che questo modulo indica come l'unico disponibile. Ogni versione del [Prompt A](REPO:prompts/prompt-A-diplomatica.md) e del [Prompt B](REPO:prompts/prompt-B-interpretativa.md), dalla v1.4 alla v1.5, dalla v2.1 alla v2.3, cambia l'ingresso, non i pesi. E il protocollo, invece di fidarsi di una regola che «ha funzionato finora», valida ogni riga: perché una rete non garantisce che la centunesima riga vada come le cento precedenti.

### Verifica

<details><summary>Perché a cento epoche il momento ha una perdita trenta volte peggiore della discesa semplice?</summary>

Perché la palla ha accumulato velocità e ha superato il fondo della valle, risalendo dall'altra parte. Il momento paga all'inizio, con oscillazioni ampie, il vantaggio che ottiene dopo.
</details>

<details><summary>Che cosa dice il caso di `fu` a c. 4r sulla forza di un'istruzione nel prompt?</summary>

Che un'istruzione esplicita sposta le probabilità ma non le fissa: quando contesto e abitudini apprese spingono tutti nella stessa direzione (qui, verosimilmente, `fù mesa` due righe sotto), possono prevalere su di essa in tutte le passate.
</details>

<details><summary>Perché il protocollo valida ogni riga invece di fidarsi di una regola che ha funzionato sulle unità precedenti?</summary>

Perché una regola appresa da una rete è graduata: vale quasi sempre, con eccezioni che dipendono dal contesto e non sono prevedibili. Il successo passato non garantisce il caso successivo.
</details>

## Livello 3 · Esperto

### Adam per intero

Per ogni parametro θ, con gradiente gₖ al passo k:

mₖ = β₁·mₖ₋₁ + (1 − β₁)·gₖ   (media mobile dei gradienti: la direzione)
vₖ = β₂·vₖ₋₁ + (1 − β₂)·gₖ²   (media mobile dei quadrati: la grandezza)
m̂ₖ = mₖ / (1 − β₁ᵏ)   v̂ₖ = vₖ / (1 − β₂ᵏ)   (correzione per l'avvio da zero)
θ ← θ − η · m̂ₖ / (√v̂ₖ + ε)

con valori tipici β₁ = 0,9, β₂ = 0,999 ed ε minuscolo. La correzione serve perché m e v partono da zero e, nei primi passi, sottostimano le medie vere. Il rapporto m̂ / √v̂ è grosso modo indipendente dalla scala del gradiente: se tutti i gradienti di un parametro si moltiplicano per cento, il passo resta quasi lo stesso. È questa invarianza che rende Adam poco sensibile alle scale diverse dei parametri. Il prezzo è la memoria: due numeri in più per ogni parametro, cioè, per un modello da miliardi di parametri, miliardi di numeri in più durante l'addestramento.

**AdamW** (Loshchilov e Hutter, pubblicato nel 2019) corregge un dettaglio importante: in Adam il decadimento dei pesi, aggiunto al gradiente, viene anch'esso diviso per √v̂ e perde il suo effetto uniforme. AdamW lo applica separatamente, direttamente ai pesi: θ ← θ − η·(m̂/(√v̂ + ε) + λ·θ).

### Programmi del passo e dropout

Un programma molto diffuso è il riscaldamento lineare seguito da una discesa a forma di coseno, il cui uso fu proposto da Loshchilov e Hutter (2016). Il riscaldamento si è affermato con l'addestramento a lotti molto grandi (Goyal e altri, 2017); Xiong e altri (2020) hanno mostrato che la sua necessità dipende anche dalla posizione della normalizzazione nel transformer.

Il dropout (Srivastava e altri, 2014) spegne ogni neurone con probabilità p durante l'addestramento e riscala gli altri di 1/(1 − p), così che all'uso, quando nulla si spegne, i valori abbiano la stessa grandezza media. Si può leggere come l'addestramento simultaneo di moltissime sotto-reti che condividono i pesi. Alcuni modelli linguistici descritti pubblicamente lo riducono o lo eliminano nel pre-addestramento, dove l'abbondanza di dati rende la memorizzazione meno minacciosa.

### Dove sta la conoscenza

La frase «la conoscenza è distribuita nei pesi» è vera, ma la ricerca l'ha resa più precisa. Geva e altri (2021) hanno proposto di leggere gli strati MLP del transformer come **memorie chiave-valore**: la prima matrice riconosce configurazioni dell'ingresso, la seconda aggiunge al vettore l'informazione associata. Meng e altri (2022) hanno localizzato associazioni fattuali in particolari strati MLP di modelli GPT e hanno mostrato di poterne **modificare** alcune intervenendo su quei pesi. Sembrerebbe smentire il «non si corregge una regola nei pesi»; in realtà ne precisa i limiti. Queste tecniche di *model editing* funzionano su fatti puntuali, del tipo «la capitale di X è Y», generalizzano in modo imperfetto, e possono produrre effetti collaterali difficili da prevedere. Una regola come «conserva gli accenti del testimone», che riguarda il comportamento su infinite forme e contesti, non è un fatto puntuale. Per il vostro lavoro, l'ingresso resta la leva.

### Letture del livello 3

- Kingma e Ba, *Adam: A Method for Stochastic Optimization*, 2014 (pubblicato a ICLR 2015).
- Loshchilov e Hutter, *Decoupled Weight Decay Regularization*, ICLR 2019.
- Srivastava, Hinton, Krizhevsky, Sutskever e Salakhutdinov, *Dropout: A Simple Way to Prevent Neural Networks from Overfitting*, «Journal of Machine Learning Research», 2014.
- Geva, Schuster, Berant e Levy, *Transformer Feed-Forward Layers Are Key-Value Memories*, EMNLP 2021.
- Meng, Bau, Andonian e Belinkov, *Locating and Editing Factual Associations in GPT*, NeurIPS 2022.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Gabriel Goh, *Why Momentum Really Works*, «Distill», 2017 ([distill.pub](https://distill.pub/2017/momentum/)) | 45 min | le figure interattive in cui si regolano passo e momento | in quali condizioni il momento produce oscillazioni come quelle del laboratorio? |
| 2 | Michael Nielsen, *Neural Networks and Deep Learning*, capitolo 3, sezioni sulla regolarizzazione e sul dropout | 60 min | la spiegazione intuitiva del perché pesi piccoli generalizzano meglio | Nielsen considera la spiegazione del dropout dimostrata o euristica? |
| 3 | Kingma e Ba, 2014, sezioni 1-2 e algoritmo 1 | 30 min | l'algoritmo in pseudocodice | ritrovate le quattro righe del livello 3? Che cosa dicono gli autori sul passo effettivo? |
| 4 | Goodfellow, Bengio e Courville, *Deep Learning*, capitolo 8, sezioni 8.3 e 8.5 | 60 min | SGD con momento e gli algoritmi a passo adattivo | quali difetti di AdaGrad cerca di correggere RMSProp, e Adam dopo di lui? |
| 5 | Meng e altri, 2022, introduzione | 30 min | come gli autori localizzano un fatto nei pesi | perché un fatto puntuale è più facile da modificare di una regola grafica? |

## Percorsi trasversali che passano da qui

- **Capire perché il modello regolarizza e allucina** (moduli 1 → 2 → 3 → 5 → 6): qui la regolarizzazione verso il previsto riceve il suo nome tecnico: una regola appresa in modo graduato, che un'istruzione sposta ma non fissa.
- **Costruire un agente per la trascrizione** (moduli 2 → 7 → 8 → 9): se il modello si corregge solo attraverso l'ingresso, tutto il lavoro sull'agente è lavoro sull'ingresso: prompt, contesto, strumenti, controlli.
- **Misurare e fidarsi** (moduli 1 → 2 → 10): una regola graduata non si certifica una volta per tutte; va misurata, unità per unità, come il protocollo già fa.

## Laboratorio 2.6 · Tre ottimizzatori e una regola graduata

**Che cosa vi serve**: Python 3; per l'ultimo passo, un modello linguistico in chat e il testo diplomatico di c. 4r. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Copiate il programma in `ottimizzatori.py` ed eseguitelo. Ci mette qualche secondo.

```python
# Tre modi di scendere: discesa semplice, momento, Adam.
# Stessi dati costruiti del modulo 1: minuti di lavoro in funzione delle righe di una carta.
import math, random
random.seed(1)
dati = [(x, 2.0 * x + 5.0 + random.gauss(0, 2)) for x in range(10, 40, 2)]
n = len(dati)

def perdita(w, b):
    return sum((w * x + b - y) ** 2 for x, y in dati) / n

def gradiente(w, b):
    gw = sum(2 * (w * x + b - y) * x for x, y in dati) / n
    gb = sum(2 * (w * x + b - y) for x, y in dati) / n
    return gw, gb

def discesa(passo, epoche):
    w = b = 0.0
    for _ in range(epoche):
        gw, gb = gradiente(w, b)
        w, b = w - passo * gw, b - passo * gb
    return w, b

def momento(passo, epoche, beta):
    w = b = vw = vb = 0.0
    for _ in range(epoche):
        gw, gb = gradiente(w, b)
        vw, vb = beta * vw + gw, beta * vb + gb     # la "velocità" accumula i passi
        w, b = w - passo * vw, b - passo * vb
    return w, b

def adam(passo, epoche, b1=0.9, b2=0.999, eps=1e-8):
    w = b = 0.0
    m = [0.0, 0.0]; v = [0.0, 0.0]
    for k in range(1, epoche + 1):
        g = gradiente(w, b)
        for i in range(2):
            m[i] = b1 * m[i] + (1 - b1) * g[i]          # direzione media
            v[i] = b2 * v[i] + (1 - b2) * g[i] ** 2     # variabilità
        mh = [mi / (1 - b1 ** k) for mi in m]           # correzione per l'avvio da zero
        vh = [vi / (1 - b2 ** k) for vi in v]
        w -= passo * mh[0] / (math.sqrt(vh[0]) + eps)
        b -= passo * mh[1] / (math.sqrt(vh[1]) + eps)
    return w, b

print("metodo                       epoche       w        b    perdita")
for epoche in (100, 1000, 5000):
    for nome, f in (("discesa semplice, passo 0,001", lambda e: discesa(0.001, e)),
                    ("momento 0,99, passo 0,0001", lambda e: momento(0.0001, e, 0.99)),
                    ("Adam, passo 0,1", lambda e: adam(0.1, e))):
        w, b = f(epoche)
        print(f"{nome:29s} {epoche:6d}  {w:7.3f}  {b:7.3f}  {perdita(w, b):8.3f}")

# Per confronto: la retta migliore, calcolata con la formula chiusa dei minimi quadrati
mx = sum(x for x, _ in dati) / n; my = sum(y for _, y in dati) / n
w = sum((x - mx) * (y - my) for x, y in dati) / sum((x - mx) ** 2 for x, _ in dati)
print(f"retta migliore (formula chiusa)      {w:7.3f}  {my - w * mx:7.3f}  {perdita(w, my - w * mx):8.3f}")
```

Dovete ottenere:

```
metodo                       epoche       w        b    perdita
discesa semplice, passo 0,001    100    2.151    0.227     7.179
momento 0,99, passo 0,0001       100    1.590    0.604   201.986
Adam, passo 0,1                  100    2.087    2.297     4.749
discesa semplice, passo 0,001   1000    2.108    1.411     5.613
momento 0,99, passo 0,0001      1000    1.919    6.176     2.683
Adam, passo 0,1                 1000    1.943    5.886     2.604
discesa semplice, passo 0,001   5000    1.993    4.513     3.039
momento 0,99, passo 0,0001      5000    1.917    6.578     2.549
Adam, passo 0,1                 5000    1.917    6.578     2.549
retta migliore (formula chiusa)        1.917    6.578     2.549
```

Domanda: perché il momento usa un passo dieci volte più piccolo della discesa semplice?

<details><summary>Risposta</summary>

Perché la velocità accumulata somma i gradienti di molti passi: con β = 0,99, in una direzione costante la velocità arriva fino a circa cento volte il gradiente singolo. Con il passo della discesa semplice, 0,001, la palla partirebbe troppo veloce e l'addestramento esploderebbe. Anche così, a cento epoche la palla ha superato il fondo: la perdita 202 lo mostra.
</details>

### Passo 2. Un momento più debole

Nella riga del momento sostituite `momento(0.0001, e, 0.99)` con `momento(0.0001, e, 0.9)` (l'etichetta stampata resta «0,99»: correggetela se volete). Le righe del momento devono diventare: a 100 epoche `2.144  0.214  7.240`; a 1000 `2.108  1.403  5.623`; a 5000 `1.993  4.513  3.039`. Domanda: a che cosa somigliano questi numeri?

<details><summary>Risposta</summary>

Sono quasi identici a quelli della discesa semplice con passo 0,001. Con β = 0,9 la velocità vale al massimo circa dieci volte il gradiente, quindi il momento con passo 0,0001 si comporta come una discesa semplice con passo dieci volte più grande. Il vantaggio vero del momento compare quando la memoria è lunga, β vicino a 1.
</details>

### Passo 3. Il passo di Adam

Rimettete 0,99. Sostituite `adam(0.1, e)` con `adam(1.0, e)`: le righe di Adam devono diventare `1.991  4.675  2.974`, poi `1.917  6.578  2.549` a 1000 e a 5000 epoche. Poi provate `adam(0.01, e)`: `0.906  0.907  975.144` a 100 epoche, `2.076  2.304  4.646` a 1000, `1.955  5.558  2.669` a 5000. Domanda: Adam ha eliminato il problema della scelta del passo?

<details><summary>Risposta</summary>

No, l'ha reso meno drammatico. Con passo 1 converge in mille epoche, con 0,01 non converge in cinquemila. Ma nessuno dei tre passi provati fa esplodere l'addestramento, mentre con la discesa semplice, come avete visto nel modulo 1, basta passare da 0,001 a 0,003 perché la perdita esploda. Adam ha un intervallo di passi utili molto più ampio.
</details>

### Passo 4. Una regola graduata su A 31

Ora fuori dal codice. Prendete c. 4r dalla [diplomatica](REPO:data/trascrizioni/A31_diplomatica.md), il tratto da «Riglione. Si hà hauuto» a «fù mesa di suo Padre nel». Aprite cinque conversazioni nuove con lo stesso modello e in ciascuna chiedete di copiare il testo «esattamente com'è, senza correggere nulla, accenti compresi». Per ogni copia segnate se sopravvivono `segne`, `mesa`, `tenino`, `fu` (senza accento, in «fu sempre») e `fù` (con accento, in «fù mesa»).

<details><summary>Che cosa osservare</summary>

È probabile che alcune forme sopravvivano sempre, altre a volte, altre quasi mai: non avete un risultato garantito, ed è proprio questo che state misurando. Notate che qui non c'è nessuna immagine da leggere: se il modello corregge perfino copiando un testo che ha davanti, la spinta verso la forma attesa non nasce dalla lettura ma dai pesi del modello linguistico. Annotate il nome del modello, la data e l'interfaccia: il risultato vale per quel modello, in quel momento.
</details>

### Passo 5. Spostare la probabilità con l'ingresso

Ripetete il passo 4 cambiando solo l'ingresso: aggiungete al prompt una frase che avverta del rischio specifico, per esempio «Attenzione: il testo contiene forme non standard volute, come `segne`, `mesa`, `tenino` e `fu` senza accento; non vanno corrette». Confrontate i conteggi.

<details><summary>Che cosa osservare</summary>

In genere un avvertimento specifico aumenta la sopravvivenza delle forme nominate; può darsi però che non la porti al cento per cento, e che altre forme non nominate continuino a cambiare. È la lezione del modulo in piccolo: non avete toccato un solo peso, avete solo spostato le probabilità attraverso l'ingresso. E notate il costo nascosto dell'esperimento: avete dovuto sapere in anticipo quali forme erano a rischio. È la stessa situazione della lezione 2.1, quando la caratteristica giusta dovevate inventarla voi: il prompt funziona meglio esattamente dove l'editore ha già fatto il lavoro di individuare il problema.
</details>
