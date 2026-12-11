# Lezione 4.3 · Più teste: guardare per ragioni diverse

**Parte**: Modulo 4 · Il transformer · lezione 3 di 6
**Durata**: livello 1, 30 minuti · livello 2, 35 minuti · livello 3, 45 minuti · laboratorio, un'ora
**Percorsi**: P1, P3, P5

## Dove eravamo rimasti

Nella lezione 4.2 abbiamo costruito l'attenzione: ogni token produce una domanda (query), un'intestazione (chiave) e un contenuto (valore); confronta la sua domanda con le chiavi dei token precedenti, trasforma i punteggi in pesi con la softmax, e si porta via una media pesata dei contenuti. Con le nostre tabelle, `cenzo` dava il 37% della sua attenzione a `Vin`.

Alla fine della lezione vi avevo lasciato un'avvertenza: quella tabella è *una* testa, e un modello vero ne ha decine per strato. Oggi vediamo perché. Il concetto della lezione è uno solo: **una sola media pesata può rispondere a una sola domanda alla volta**, e una parola ha bisogno di farne molte.

## Livello 1 · Essenziale

### Una parola, molte domande

Tornate alla vostra c. 2r. Leggete `cenzo`. Che cosa vi serve sapere, per capirlo?

Prima domanda: *di che cosa sono il seguito?* Risposta: di `Vin`, alla fine della carta precedente. Seconda domanda: *che cosa sono, in questa frase?* Risposta: un nome di persona, perché poco prima c'è «il 3(z)o», e in questo elenco ogni ordinale è seguito dal nome di un fratello. Terza domanda, se siete al livello diplomatico: *come scrive questo copista?* E per rispondere guardate altre parole ancora, magari molto lontane.

Sono domande diverse, e ciascuna vi manda a guardare un punto diverso del testo. Voi le fate quasi contemporaneamente, senza accorgervene.

### Il bilancio fisso della softmax

Ricordate: i pesi della softmax sommano sempre a 100%. L'attenzione di un token è un **bilancio fisso**: se dà di più a una parola, toglie a un'altra. Che cosa succede se chiediamo a una sola testa di rispondere a due domande? Nel laboratorio lo misuriamo con due teste:

- la **testa 1** è quella della lezione 4.2, che cerca «il pezzo di nome che mi manca»;
- la **testa 2** ha tabelle diverse, scelte da me, che mettono in evidenza l'ordinale: cerca «chi mi dice che cosa sono».

Ecco dove guarda `cenzo` in ciascuna:

| | il | 3(z)o | Vin | cenzo |
|---|---|---|---|---|
| testa 1 | 12% | 16% | **37%** | 35% |
| testa 2 | 3% | **85%** | 8% | 4% |
| una testa sola, con gli stessi numeri | 5% | **61%** | 22% | 12% |

L'ultima riga è il punto della lezione. Ho messo gli stessi numeri delle due teste in una testa sola, più grande. Il risultato non è la somma delle due risposte: la domanda più «forte», quella sull'ordinale, si mangia l'altra, e `Vin` scende dal 37% al 22%. Si perde proprio l'informazione che serviva per ricomporre *Vincenzo*.

### La soluzione: più lettori, ciascuno con la sua domanda

Il transformer usa molte teste, che lavorano **in parallelo e indipendentemente**: ognuna ha le sue tabelle, fa la sua softmax con il suo bilancio, e produce la sua miscela.

Pensate a un seminario di paleografia. Date la stessa carta a quattro persone, con quattro compiti: abbreviazioni, maiuscole, nomi propri, confini di carta. Ognuna legge tutta la pagina guardando cose diverse e consegna una scheda; poi qualcuno raccoglie le schede e ne fa una sintesi.

Nel transformer:

1. ogni testa consegna la sua scheda, un piccolo vettore;
2. le schede vengono **affiancate** una dopo l'altra in un vettore più lungo: si chiama **concatenazione**;
3. una matrice finale, chiamata W_O (la O sta per *output*, uscita), fa la sintesi: ricombina le schede e riporta il vettore alla misura di partenza.

Questo insieme si chiama **attenzione a più teste** (*multi-head attention*). Notate una cosa importante: le teste non si disturbano. La testa 1 può dare il 37% a `Vin` *e nello stesso momento* la testa 2 può dare l'85% a `3(z)o`. Nessuna deve rinunciare a niente.

### Più teste, stesso costo

Otto teste moltiplicano il lavoro per otto? No: il vettore di ogni token viene diviso fra le teste. Nel transformer originale del 2017 il vettore aveva 512 numeri e c'erano 8 teste: ogni testa lavorava con query, chiavi e valori di 64 numeri. Otto teste da 64 costano più o meno quanto una testa da 512. Si guadagna in varietà di sguardi senza pagare di più.

### Che cosa fanno le teste, quando si riesce a vederlo

Nessuno assegna i compiti alle teste. Come per le tabelle della lezione 4.2, è l'addestramento che li fa emergere. Ma gli studiosi di interpretabilità hanno aperto modelli addestrati e hanno trovato teste dal comportamento riconoscibile:

- teste che guardano quasi sempre **il token immediatamente precedente**;
- teste che sembrano seguire relazioni **grammaticali**: in un modello del 2018, BERT, si sono trovate teste in cui il complemento oggetto guarda il suo verbo, o l'articolo guarda il suo nome (Clark e altri, 2019);
- teste che collegano un pronome al suo **referente**;
- e le **teste di induzione**, che sono le più interessanti per voi.

Ma attenzione a non immaginare un organigramma ordinato. Molte teste non hanno un ruolo leggibile, i compiti sono spesso distribuiti su più teste, e si è visto che parecchie teste si possono togliere a modello addestrato perdendo poco (Michel e altri, 2019).

### La testa di induzione: il copista che ricopia

La lezione 4.2 vi ha accennato la regola: «se prima ho visto A seguito da B, e ora rivedo A, prevedi B». Per realizzarla servono due teste che collaborano, in due strati successivi.

- La prima, in uno strato basso, fa guardare a ogni token il token **precedente**, e gli fa annotare «prima di me c'era tale parola». Il vettore di `cenzo` porta ora scritto «prima di me c'era `Vin`».
- La seconda, in uno strato più alto, usa l'annotazione. Quando arriva un nuovo `Vin`, la sua query cerca nel passato i token che portano scritto «prima di me c'era `Vin`», trova il vecchio `cenzo` e ne copia il contenuto.

Nel laboratorio costruiamo il meccanismo a mano su «il 3(z)o Vin cenzo et il 4(t)o Stefano . il 3(z)o Vin»: arrivata all'ultimo `Vin`, la seconda testa guarda il vecchio `cenzo` con peso 1,00 e lo copia.

È il comportamento di un copista che, incontrata una sequenza già vista, prosegue come l'aveva vista prima. Utilissimo: è uno dei meccanismi con cui un modello impara dagli esempi che gli mettete nel prompt. Ma ha un rovescio, che vedremo al livello 2: il modello tende a ricopiare quello che il contesto gli ha già mostrato, anche quando non dovrebbe.

### Verifica

<details><summary>Perché una sola testa non può rispondere bene a due domande insieme?</summary>

Perché i suoi pesi sommano a 100%: le due domande si contendono lo stesso bilancio, e la più forte sottrae attenzione all'altra. Nel laboratorio, mettendo gli stessi numeri in una testa sola, `Vin` scende dal 37% al 22%.
</details>

<details><summary>Che cosa fa la matrice W_O?</summary>

Prende le uscite delle teste affiancate (concatenate) e le ricombina in un unico vettore della misura di partenza. È la «sintesi delle schede».
</details>

<details><summary>Perché una testa di induzione ha bisogno di un'altra testa prima di sé?</summary>

Perché deve cercare i token il cui *precedente* è uguale al token attuale. Quell'informazione, «prima di me c'era X», non sta nel vettore di partenza: la scrive una testa del token precedente in uno strato più basso.
</details>

### Riepilogo in cinque righe

1. Una parola deve guardare le altre per ragioni diverse, e ogni ragione porta a guardare punti diversi.
2. Una testa ha un bilancio fisso: due domande nella stessa testa si fanno concorrenza.
3. L'attenzione a più teste esegue molte attenzioni indipendenti, poi ne affianca le uscite e le ricombina con W_O.
4. Dividendo il vettore fra le teste, più teste costano quanto una.
5. Alcune teste hanno ruoli riconoscibili; le teste di induzione copiano dal contesto ciò che è seguito a una sequenza già vista.

## Livello 2 · Approfondito

### Dentro la testa 2

Apriamo la testa 2 per la riga di `cenzo`, come abbiamo fatto nella lezione 4.2 per la testa 1. Le sue tabelle sono costruite in modo che la query abbia un solo numero diverso da zero, e lo stesso per le chiavi. La query di `cenzo` vale (2,30; 0). Le chiavi:

| | il | 3(z)o | Vin | cenzo |
|---|---|---|---|---|
| chiave | (0; 0) | (2,02; 0) | (0,60; 0) | (0,12; 0) |
| punteggio (diviso per √2) | 0 | **3,29** | 0,98 | 0,20 |
| peso | 3% | **85%** | 8% | 4% |

Il punteggio di `3(z)o` è 2,30 × 2,02 / 1,414, circa 3,29: molto più alto degli altri, e la softmax lo porta all'85%.

E che cosa si porta via `cenzo` da questa testa? I valori della testa 2 hanno anch'essi un solo numero acceso, il secondo, e quello di `3(z)o` vale 1,02. La media pesata dà (0; 0,901). Potete leggerlo così: la testa 2 scrive nel vettore di `cenzo` un segnale «sono in un elenco numerato», forte quasi quanto l'ordinale stesso.

### Le schede affiancate e la sintesi

Il programma affianca le due uscite: (0,567; 0,976) della testa 1, che conoscete dalla lezione 4.2, e (0; 0,901) della testa 2, cioè (0,567; 0,976; 0; 0,901). Poi applica W_O, che ho scelto quasi uguale alla matrice identità con un solo incrocio: metà del quarto numero finisce nel terzo. Risultato: (0,567; 0,976; 0,45; 0,901). Il terzo numero, prima zero, mescola ora informazioni di teste diverse. In un modello vero W_O è appresa, ed è lì che i risultati delle teste si combinano davvero.

### Perché una testa grande non equivale a due piccole

Il caso della «testa sola» spiega l'esistenza stessa delle teste. Mettendo affiancate le tabelle delle due teste, la query di `cenzo` diventa un vettore di quattro numeri, i due della testa 1 seguiti dai due della testa 2, e così le chiavi. Il prodotto scalare su quattro numeri è allora la **somma** dei due prodotti scalari che avrebbero calcolato le due teste. Per `3(z)o` la parte della testa 2 è grande, per `Vin` è grande la parte della testa 1. Ma poi c'è *una* softmax sola, sulle somme, e la parte più grande vince. Con due teste, invece, ci sono due softmax separate, e ognuna sceglie in pace il suo vincitore.

In una frase: **una testa sceglie un punto in cui guardare; più teste scelgono più punti.**

### Le misure in un modello vero

Due esempi dagli articoli che descrivono le architetture:

| modello | numeri per token (d) | teste per strato | numeri per testa |
|---|---|---|---|
| transformer originale (Vaswani e altri, 2017) | 512 | 8 | 64 |
| GPT-3 nella versione più grande (Brown e altri, 2020) | 12.288 | 96 | 128 |

In entrambi i casi d = teste × numeri per testa. Per questo, contando i parametri, le tabelle W_Q, W_K, W_V e W_O di uno strato valgono sempre circa 4 × d × d, qualunque sia il numero di teste. Lo useremo nella lezione 4.5 per contare i miliardi di parametri.

### La testa di induzione, passo per passo

Nel programma `induzione.py` lo strato 1 fa guardare alla posizione i la posizione i − 1: la testa deve sapere quale posizione viene prima, e qui gliela diamo come un'etichetta (come si codifichi davvero è il tema della lezione 4.4). Nello strato 2 la query è il token attuale, le chiavi sono le annotazioni dello strato 1, i valori sono i token. L'ultimo `Vin` trova una sola posizione annotata `Vin`: la 3, `cenzo`. Se il testo finisce con `Carlo`, mai comparso prima, la testa non trova niente, dà il 10% a ciascuna delle dieci posizioni, e «vince» la parola più frequente, `il`, con il 20%. Quando l'induzione non ha nulla da copiare, resta la frequenza.

### Nel vostro lavoro: copiare dal contesto, nel bene e nel male

Nel laboratorio date al programma una sequenza costruita da me con parole di A 31: «e fù alleuata , e fù notata , e fù dottissimo , e fu diuotissima , e fù mesa , e». Arrivata all'ultimo `e`, la testa guarda con il 20% ciascuna le cinque posizioni che seguivano un `e`, e copia `fù` con peso 0,80 contro 0,20 di `fu`. Mettete questo accanto a due fatti documentati. Il [profilo del testimone](REPO:profili/BCP-2-Qq-A-31.md) conta `fù` 15 volte e `fu` una sola, a c. 4r r. 15. E le [note editoriali](REPO:data/trascrizioni/A31_note-editoriali.md) registrano che `fù` per `fu` lo fanno tutte e quattro le passate dei due modelli.

Attenzione a che cosa possiamo dire. Non sappiamo quali teste abbiano agito dentro Claude o Gemini su quella riga. Ma la copia dal contesto è documentata nei modelli studiati, ed è coerente con il dato: più una forma compare nella pagina, più diventa probabile alla sedicesima occorrenza. Il vostro Prompt A, nella regola R9, dice proprio «Non uniformare la stessa parola alle sue altre occorrenze nella stessa pagina». È un'istruzione che lavora *contro* una tendenza del meccanismo.

E il lato buono: quando R9 elenca `segne`, `mesa`, `Colleggio`, `perficione`, mette nel contesto forme che il meccanismo di copia può riprendere. Il documento [PARAMETRI](REPO:docs/PARAMETRI.md) registra un dato che va nella stessa direzione: la sessione cieca regolarizza verso la lingua standard, quella con il protocollo e le unità precedenti in memoria verso l'idioletto del testimone. Il contesto non elimina la tendenza: ne cambia il verso.

### Verifica

<details><summary>Perché mettere le tabelle di due teste in una testa sola cambia il risultato?</summary>

Perché nella testa sola i due prodotti scalari si sommano prima di un'unica softmax, e la componente più forte decide da sola dove guardare. Con due teste ci sono due softmax separate.
</details>

<details><summary>In GPT-3, nella versione più grande, quanti numeri ha ogni testa, e perché?</summary>

128, perché il vettore di 12.288 numeri è diviso fra 96 teste: 12.288 / 96 = 128.
</details>

<details><summary>Che cosa fa la testa di induzione quando il token attuale non è mai comparso prima?</summary>

Non trova chiavi corrispondenti, distribuisce i pesi in modo uniforme, e la parola copiata è di fatto la più frequente nel contesto.
</details>

## Livello 3 · Esperto

### La formula

Con h teste, per i = 1 … h:

testaᵢ = softmax( X·W_Qⁱ · (X·W_Kⁱ)ᵀ / √d_k + M ) · X·W_Vⁱ

MultiTesta(X) = [ testa₁ | testa₂ | … | testaₕ ] · W_O

dove la barra indica la concatenazione, W_Qⁱ, W_Kⁱ, W_Vⁱ hanno d righe e d_k = d / h colonne, e W_O ha d righe e d colonne.

Un modo equivalente, e più utile, di scrivere la seconda riga: si divide W_O in h blocchi di righe, W_Oⁱ, uno per testa. Allora

MultiTesta(X) = Σᵢ testaᵢ · W_Oⁱ

Ogni testa scrive il suo contributo indipendentemente, e i contributi si sommano. Nel laboratorio le righe 1-2 di W_O appartengono alla testa 1, le righe 3-4 alla testa 2.

### Circuiti QK e OV

Elhage e altri (2021) propongono di leggere ogni testa come due circuiti separati.

- Il **circuito QK**, W_Qⁱ · W_Kⁱᵀ, una matrice d × d di rango al più d_k: decide **dove guardare**. È la parte che produce la tabella dei pesi.
- Il **circuito OV**, W_Vⁱ · W_Oⁱ, anch'essa d × d di rango al più d_k: decide **che cosa scrivere** nel vettore del token che guarda, dato il token guardato.

Nella testa 2 del laboratorio il circuito QK collega «parte finale di nome» a «ordinale», e il circuito OV trasporta il segnale dell'ordinale.

### Composizione e teste di induzione

Le teste di strati diversi possono comporsi: l'uscita di una testa, sommata al vettore del token, entra nella query (composizione Q), nella chiave (composizione K) o nel valore (composizione V) di una testa successiva. La testa di induzione è il caso tipico di **composizione K**: la sua chiave legge ciò che una testa del token precedente ha scritto nello strato sotto.

Olsson e altri (2022) hanno osservato che nei modelli che studiavano le teste di induzione si formano in una fase precisa e piuttosto breve dell'addestramento, e che nella stessa fase migliora nettamente la capacità del modello di sfruttare il contesto, il cosiddetto apprendimento in contesto (*in-context learning*). Da qui l'ipotesi, argomentata con più linee di evidenza, che le teste di induzione ne siano una componente importante.

### Ridondanza e specializzazione

Due risultati del 2019, su modelli di traduzione e su BERT. Michel, Levy e Neubig: a modello addestrato molte teste si possono togliere con perdite piccole, e in alcuni strati ne basta una. Voita e altri: le teste davvero importanti tendono ad avere ruoli riconoscibili (posizionali, sintattiche, legate alle parole rare), e molte delle altre si possono potare. Le teste sono capacità a disposizione, che l'addestramento usa in modo diseguale.

Infine, un'anticipazione della lezione 4.6: per risparmiare memoria nella generazione, molti modelli recenti fanno condividere chiavi e valori fra gruppi di teste, mantenendo query separate (*multi-query* e *grouped-query attention*).

### Letture del livello 3

- Elhage e altri, *A Mathematical Framework for Transformer Circuits*, Anthropic, 2021.
- Olsson e altri, *In-context Learning and Induction Heads*, Anthropic, 2022.
- Clark, Khandelwal, Levy e Manning, *What Does BERT Look At? An Analysis of BERT's Attention*, 2019.
- Michel, Levy e Neubig, *Are Sixteen Heads Really Better than One?*, 2019.
- Voita e altri, *Analyzing Multi-Head Self-Attention: Specialized Heads Do the Heavy Lifting, the Rest Can Be Pruned*, 2019.

## Percorso di studio guidato

Seguite quest'ordine. Il tempo è indicativo.

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | [Jay Alammar, *The Illustrated Transformer*](https://jalammar.github.io/illustrated-transformer/), sezione «The Beast With Many Heads» | 30 min | la figura delle otto teste e della concatenazione | quale matrice della sua figura corrisponde alla nostra W_O? |
| 2 | Clark e altri, 2019, figure delle teste di BERT | 40 min | esempi di teste «sintattiche» e di teste che guardano il token precedente | quale delle loro teste somiglia alla nostra testa 2? |
| 3 | [Olsson e altri, 2022](https://transformer-circuits.pub/2022/in-context-learning-and-induction-heads/index.html), introduzione e sezione sulle teste di induzione | 60 min | la definizione operativa di testa di induzione | che cosa misurano per dire che una testa «copia»? |
| 4 | [Elhage e altri, 2021](https://transformer-circuits.pub/2021/framework/index.html), sezione sui modelli a due strati | 60 min | la composizione K | sapreste rifare con le loro parole il nostro programma `induzione.py`? |

## Percorsi trasversali che passano da qui

- **Capire perché il modello regolarizza e allucina** (moduli 3 → 4 → 5 → 6): la copia dal contesto è una delle spinte verso la forma più frequente nella pagina.
- **Costruire un agente per la trascrizione** (moduli 4 → 7 → 8 → 9): gli esempi in un prompt, in una skill o in un profilo funzionano perché ci sono meccanismi che copiano dal contesto; un esempio sbagliato viene copiato con la stessa diligenza.
- **La matematica minima** (moduli 1 → 2 → 3 → 4 → 6): la differenza fra una testa grande e due piccole è tutta nel fatto che la softmax di una somma non è la somma delle softmax.

## Laboratorio 4.3 · Due teste, poi un copista

**Che cosa vi serve**: Python 3, nient'altro. **Tempo**: un'ora.

### Passo 1. Due teste sugli stessi token

Copiate il programma in un file `teste.py` ed eseguitelo con `python3 teste.py`.

```python
# Due teste di attenzione sugli stessi quattro token della lezione 4.2.
# La testa 1 è quella della lezione 4.2; la testa 2 ha tabelle diverse.
# Le uscite si affiancano (concatenazione) e una matrice W_O le ricombina.
# Tutti i numeri sono scelti a mano per l'esercizio.
import math

token = ["il", "3(z)o", "Vin", "cenzo"]
X = [[1.0, 0.0, 0.0, 0.2],    # il
     [0.0, 1.0, 0.1, 0.0],    # 3(z)o
     [0.0, 0.2, 1.0, 0.5],    # Vin
     [0.1, 0.0, 0.6, 1.0]]    # cenzo

def matmul(A, B):
    return [[sum(a * b for a, b in zip(r, c)) for c in zip(*B)] for r in A]

def softmax(v):
    m = max(v); e = [math.exp(x - m) for x in v]; s = sum(e)
    return [x / s for x in e]

def testa(X, Wq, Wk, Wv):
    Q, K, V = matmul(X, Wq), matmul(X, Wk), matmul(X, Wv)
    d = len(Q[0])
    pesi = []
    for i in range(len(X)):
        s = [sum(q * k for q, k in zip(Q[i], K[j])) / math.sqrt(d) if j <= i
             else float("-inf") for j in range(len(X))]   # maschera causale
        pesi.append(softmax(s))
    return pesi, matmul(pesi, V)

teste = {
    # testa 1: la stessa della lezione 4.2 ("cerco il pezzo di nome che mi manca")
    "testa 1": ([[0.0, 0.1], [0.3, 0.0], [1.0, 0.2], [0.8, 0.1]],
                [[0.1, 0.0], [0.4, 0.1], [0.9, 0.0], [0.7, 0.3]],
                [[1.0, 0.0], [0.0, 1.0], [0.5, 0.5], [0.2, 0.8]]),
    # testa 2: le chiavi mettono in evidenza l'ordinale ("cerco chi mi dice che cosa sono")
    "testa 2": ([[0.0, 0.0], [0.0, 0.0], [0.5, 0.0], [2.0, 0.0]],
                [[0.0, 0.0], [2.0, 0.0], [0.2, 0.0], [0.0, 0.0]],
                [[0.0, 0.0], [0.0, 1.0], [0.0, 0.2], [0.0, 0.0]]),
}

uscite = []
for nome, (Wq, Wk, Wv) in teste.items():
    pesi, out = testa(X, Wq, Wk, Wv)
    uscite.append(out)
    print(nome, "· riga di 'cenzo':",
          "  ".join(f"{t} {p:.2f}" for t, p in zip(token, pesi[3])))

# concatenazione: per ogni token, i 2 numeri della testa 1 seguiti dai 2 della testa 2
concat = [u1 + u2 for u1, u2 in zip(*uscite)]
W_O = [[1.0, 0.0, 0.0, 0.0],      # ricombina le 4 colonne e torna a dimensione 4
       [0.0, 1.0, 0.0, 0.0],
       [0.0, 0.0, 1.0, 0.5],
       [0.0, 0.0, 0.5, 1.0]]
finale = matmul(concat, W_O)
print("concatenazione per 'cenzo':", [round(x, 3) for x in concat[3]])
print("dopo W_O per 'cenzo':      ", [round(x, 3) for x in finale[3]])
```

Dovete ottenere esattamente questo:

```
testa 1 · riga di 'cenzo': il 0.12  3(z)o 0.16  Vin 0.37  cenzo 0.35
testa 2 · riga di 'cenzo': il 0.03  3(z)o 0.85  Vin 0.08  cenzo 0.04
concatenazione per 'cenzo': [0.567, 0.976, 0.0, 0.901]
dopo W_O per 'cenzo':       [0.567, 0.976, 0.45, 0.901]
```

Domanda: da quale testa viene ciascuno dei quattro numeri della concatenazione?

<details><summary>Risposta</summary>

I primi due, (0,567; 0,976), sono l'uscita della testa 1, la stessa della lezione 4.2. Gli ultimi due, (0; 0,901), sono l'uscita della testa 2, che ha portato in `cenzo` il valore dell'ordinale.
</details>

### Passo 2. Una testa sola, con gli stessi numeri

In fondo al programma aggiungete queste righe:

```python
# --- Passo 2: una sola testa grande con gli stessi parametri ---
# Affianchiamo le colonne delle due teste: una testa di dimensione 4.
(Wq1, Wk1, Wv1), (Wq2, Wk2, Wv2) = teste["testa 1"], teste["testa 2"]
affianca = lambda A, B: [ra + rb for ra, rb in zip(A, B)]
pesi, out = testa(X, affianca(Wq1, Wq2), affianca(Wk1, Wk2), affianca(Wv1, Wv2))
print("una testa sola · riga di 'cenzo':",
      "  ".join(f"{t} {p:.2f}" for t, p in zip(token, pesi[3])))
print("uscita della testa sola per 'cenzo':", [round(x, 3) for x in out[3]])
```

Le due righe nuove dell'uscita devono essere:

```
una testa sola · riga di 'cenzo': il 0.05  3(z)o 0.61  Vin 0.22  cenzo 0.12
uscita della testa sola per 'cenzo': [0.285, 1.022, 0.0, 0.726]
```

Domanda: confrontate il primo numero dell'uscita, 0,285, con quello della testa 1, 0,567. Che cosa è andato perso?

<details><summary>Risposta</summary>

Il primo numero viene soprattutto dai valori di `Vin` e `cenzo`. Nella testa sola `Vin` riceve il 22% invece del 37%, perché l'ordinale si prende il 61% del bilancio: il contributo del «pezzo di nome che mi manca» si dimezza. Nella testa sola, inoltre, il divisore è √4 invece di √2, ma non è questo a decidere: è l'unica softmax sulle somme.
</details>

### Passo 3. Il copista

Copiate il secondo programma in `induzione.py` ed eseguitelo.

```python
# Una "testa di induzione" costruita a mano, in due strati.
# Strato 1: ogni posizione guarda quella prima e annota il token che c'era.
# Strato 2: l'ultima posizione cerca le posizioni il cui token precedente è
#   uguale al token attuale, e copia il token che stava lì.
# Le tabelle non sono apprese: sono scritte a mano per mostrare il meccanismo.
import math

testo = "il 3(z)o Vin cenzo et il 4(t)o Stefano . il 3(z)o Vin"
seq = testo.split()
vocab = sorted(set(seq))
NETTEZZA = 10.0     # quanto sono "decise" le query: alto = sguardo quasi secco

def softmax(v):
    m = max(v); e = [math.exp(x - m) for x in v]; s = sum(e)
    return [x / s for x in e]

def uno(tok):                      # vettore "uno-su-tutti" per un token
    return [1.0 if t == tok else 0.0 for t in vocab]

n = len(seq)
# Strato 1: la posizione i guarda la posizione i-1 (la posizione è data come
# etichetta: come la si codifica davvero è l'argomento della lezione 4.4).
precedente = []
for i in range(n):
    if i == 0:
        precedente.append([0.0] * len(vocab))      # nessuno prima del primo
        continue
    punteggi = [NETTEZZA if j == i - 1 else 0.0 for j in range(i + 1)]
    pesi = softmax(punteggi)
    precedente.append([sum(pesi[j] * uno(seq[j])[k] for j in range(i + 1))
                       for k in range(len(vocab))])

# Strato 2: query = token attuale; chiavi = "token precedente" scritto dallo
# strato 1; valori = token della posizione guardata.
i = n - 1
q = [NETTEZZA * x for x in uno(seq[i])]
punteggi = [sum(a * b for a, b in zip(q, precedente[j])) for j in range(i + 1)]
pesi = softmax(punteggi)

print("ultima parola:", seq[i])
print("dove guarda la testa di induzione (pesi sopra 0.05):")
for j in range(i + 1):
    if pesi[j] > 0.05:
        print(f"  posizione {j:2d} '{seq[j]}'  peso {pesi[j]:.2f}")
voto = {t: 0.0 for t in vocab}
for j in range(i + 1):
    voto[seq[j]] += pesi[j]
migliore = max(voto, key=voto.get)
print(f"token copiato in uscita: '{migliore}' (peso {voto[migliore]:.2f})")
```

Dovete ottenere:

```
ultima parola: Vin
dove guarda la testa di induzione (pesi sopra 0.05):
  posizione  3 'cenzo'  peso 1.00
token copiato in uscita: 'cenzo' (peso 1.00)
```

Domanda: perché la testa guarda la posizione 3 e non la posizione 2, dove c'è il vecchio `Vin`?

<details><summary>Risposta</summary>

Perché la query cerca le posizioni il cui *token precedente* è `Vin`, non le posizioni che contengono `Vin`. La posizione 3, `cenzo`, porta l'annotazione «prima di me c'era `Vin`», scritta dallo strato 1. Ed è il suo contenuto, `cenzo`, che viene copiato.
</details>

### Passo 4. Cambiate la domanda

Sostituite la riga `testo = ...` con `testo = "il 3(z)o Vin cenzo et il 4(t)o Stefano . il 4(t)o"`. Il programma deve stampare la posizione 7 `'Stefano'` con peso 1.00 e copiare `'Stefano'`. Poi provate `testo = "il 3(z)o Vin cenzo et il 4(t)o Stefano . Carlo"`. Che cosa succede, e perché?

<details><summary>Risposta</summary>

Con `Carlo` la testa non trova nessuna posizione preceduta da `Carlo`: tutte e dieci le posizioni ricevono 0.10, e il token copiato è `'il'` con peso 0.20, solo perché `il` compare due volte. Senza un precedente da copiare, vince la parola più frequente.
</details>

### Passo 5. Il copista e l'accento

Ora `testo = "e fù alleuata , e fù notata , e fù dottissimo , e fu diuotissima , e fù mesa , e"`. È una sequenza costruita da me con parole di A 31, non una riga del manoscritto. Dovete ottenere cinque posizioni con peso 0.20 ciascuna (quattro `'fù'` e un `'fu'`) e `token copiato in uscita: 'fù' (peso 0.80)`. Domanda: che cosa dovrebbe esserci nel contesto perché la sedicesima occorrenza venga trascritta `fu`?

<details><summary>Risposta</summary>

Con il solo meccanismo di copia, niente basterebbe: la copia segue il contesto, e il contesto dice `fù` quattro volte su cinque. A decidere deve essere un altro segnale, nel modello vero l'immagine della riga, che altre teste e altri strati devono far prevalere. È quello che la regola R9 del Prompt A cerca di rafforzare dicendo di non uniformare le occorrenze.
</details>
