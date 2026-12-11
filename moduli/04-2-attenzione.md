# Lezione 4.2 · L'attenzione: come una parola guarda le altre

**Parte**: Modulo 4 · Il transformer · lezione 2 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, un'ora · laboratorio, un'ora
**Percorsi**: P2, P5, P1

## Dove eravamo rimasti

Nella lezione precedente ci siamo lasciati con un problema. Ogni token, ricordate, a questo punto è diventato un vettore, cioè una lista di numeri che ne rappresenta il significato. Ma è un vettore *isolato*. Il vettore di `cenzo` è sempre lo stesso, che stia in «il 3(z)o Vin / cenzo» o in una lista di sillabe senza senso. E un token che non sa niente dei suoi vicini non può capire niente.

Oggi vediamo il meccanismo che risolve questo problema. Si chiama **attenzione**, ed è il cuore di tutti i modelli linguistici che usate. Se capite questa lezione, avete capito la parte più importante del transformer.

## Livello 1 · Essenziale

### Partiamo da voi, non dalla macchina

Facciamo un esperimento. Siete davanti a c. 1v di A 31. In fondo alla carta leggete: «il primo Pietro, il 2(ond)o Carlo, il 3(z)o Vin». Girate la carta. La c. 2r comincia con «cenzo».

Che cosa fate? Non leggete «cenzo» da solo. Lo leggete *guardando indietro*. Il vostro occhio, o meglio la vostra mente, va a cercare quello che serve: «Vin», naturalmente, ma anche «il 3(z)o», che vi dice che siamo in un elenco di fratelli, e quindi che stiamo aspettando un nome proprio. Non guardate tutto con la stessa intensità. «il primo Pietro» vi serve poco. «Vin» vi serve moltissimo.

Ecco. Tenete a mente questa immagine: **ogni parola va a cercare, fra le parole precedenti, quelle che le servono per essere capita, e le pesa in modo diverso.** Questa è l'attenzione. Tutto il resto della lezione è la spiegazione di come una macchina riesce a fare una cosa del genere con dei numeri.

### Lo schedario

Per capire il meccanismo, usiamo un'immagine che conoscete bene: lo schedario di una biblioteca.

Avete una **domanda**. Diciamo: «cerco opere sul Riglione». Nello schedario ogni scheda ha un'**intestazione**, il soggetto, e rimanda a un **contenuto**, il libro sullo scaffale. Che cosa fate? Confrontate la vostra domanda con le intestazioni. Quando trovate quella giusta, prendete il contenuto.

Ora immaginate uno schedario un po' strano. Invece di prendere *una* scheda, quella giusta, voi date un **voto** a ogni scheda: quanto la sua intestazione somiglia alla vostra domanda. E poi prendete un po' del contenuto di *tutte* le schede, in proporzione al voto. Molto da quelle che corrispondono bene, pochissimo da quelle che non c'entrano.

Questa è esattamente l'attenzione. Si chiama anche «ricerca morbida», perché non sceglie una sola risposta: fa una miscela.

### Tre ruoli per ogni parola

Nel transformer ogni parola, o meglio ogni token, gioca contemporaneamente tre ruoli nello schedario. E per ciascun ruolo produce un vettore diverso.

- La **domanda**, che in inglese si chiama *query*: è quello che la parola sta cercando. `cenzo` cerca, diciamo così, «il pezzo di parola che mi manca».
- L'**intestazione**, la *key*, la chiave: è quello che la parola offre a chi la cerca. `Vin` offre, diciamo, «sono l'inizio di un nome lasciato a metà».
- Il **contenuto**, il *value*, il valore: è l'informazione che la parola trasmette a chi la sceglie.

Fermiamoci un attimo, perché qui c'è una cosa importante. Questi tre vettori la parola non li sceglie a caso. Li calcola dal proprio vettore di partenza, moltiplicandolo per tre tabelle di numeri, tre matrici. E queste tabelle **sono apprese durante l'addestramento**. Nessuno ha scritto da qualche parte «le parole troncate cercano il loro completamento». Il modello l'ha scoperto da solo, perché guardare in quel modo lo aiutava a prevedere meglio la parola successiva.

### I quattro passi

Adesso mettiamo insieme i pezzi. Per ogni parola, il modello fa quattro cose.

1. **Confronta** la propria domanda con la chiave di ogni parola precedente, e anche con la propria. Il confronto è un'operazione semplicissima, il prodotto scalare, che abbiamo visto nel modulo 3: dà un numero alto se due vettori «puntano nella stessa direzione».
2. **Ridimensiona** questi punteggi, dividendoli per un numero fisso. È un dettaglio tecnico, lo vediamo al livello 3: serve a non far esplodere i numeri.
3. **Trasforma** i punteggi in percentuali che sommano a cento, con una funzione che si chiama softmax. Ora abbiamo i pesi: quanto guardare ciascuna parola.
4. **Mescola** i contenuti delle parole secondo quei pesi. Il risultato è un nuovo vettore per la nostra parola, che adesso contiene informazioni prese dalle altre.

### Vediamolo con i numeri

Nel laboratorio di questa lezione c'è un piccolo programma che fa esattamente questi quattro passi su «il 3(z)o Vin cenzo». Le tabelle le ho scelte a mano, perché un modello vero ne ha di enormi, ma il calcolo è identico. Ecco il risultato, riga per riga.

| chi guarda ↓ / chi è guardato → | il | 3(z)o | Vin | cenzo |
|---|---|---|---|---|
| **il** | 100% | | | |
| **3(z)o** | 48% | 52% | | |
| **Vin** | 18% | 24% | 58% | |
| **cenzo** | 12% | 16% | **37%** | 35% |

Leggiamo l'ultima riga insieme. `cenzo` distribuisce la sua attenzione così: 37% a `Vin`, 35% a sé stesso, 16% a `3(z)o`, 12% a `il`. `Vin` è la parola che guarda di più, più ancora di sé stessa. È esattamente quello che facevate voi girando la carta.

E notate un'altra cosa: la tabella ha un triangolo vuoto. `il` non guarda `cenzo`, perché `cenzo` viene dopo. Un modello che genera testo non può guardare il futuro, perché il futuro non l'ha ancora scritto. Questo si chiama **maschera causale**, e ci torneremo nella lezione 4.6.

### Perché è una rivoluzione

Prima del 2017 i modelli leggevano una parola alla volta, portandosi dietro un riassunto di quello che avevano letto. Come chi legge un manoscritto lungo e si ricorda solo un'idea generale delle prime carte. Le informazioni lontane si perdevano per strada.

Con l'attenzione no. Ogni parola può guardare *direttamente* qualunque parola precedente, anche lontanissima, in un solo passo. Per questo un modello può collegare un pronome a un nome comparso tre pagine prima. Ed è anche per questo, come vedremo nella lezione 4.6, che un contesto lungo costa così tanto: tutti devono guardare tutti.

### Verifica

<details><summary>Che cosa sono query, chiave e valore, detto con l'immagine dello schedario?</summary>

La query è la domanda che una parola pone; la chiave è l'intestazione della scheda di ogni parola; il valore è il contenuto della scheda, quello che viene effettivamente prelevato e mescolato.
</details>

<details><summary>Chi decide che `cenzo` deve guardare `Vin`?</summary>

Nessuno lo decide esplicitamente. Le tabelle che producono query e chiavi sono apprese con l'addestramento: se guardare in quel modo aiuta a prevedere il testo, i pesi si aggiustano fino a farlo.
</details>

<details><summary>Perché nella tabella c'è un triangolo vuoto?</summary>

Per la maschera causale: un modello che genera testo da sinistra a destra non può far guardare a una parola quelle che vengono dopo.
</details>

### Riepilogo in cinque righe

1. Senza attenzione ogni token è un vettore isolato, che non sa nulla dei vicini.
2. Con l'attenzione ogni token cerca fra i precedenti ciò che gli serve, e lo pesa.
3. Ogni token produce una domanda (query), un'intestazione (chiave) e un contenuto (valore).
4. Il nuovo vettore del token è la media dei contenuti, pesata dalla somiglianza fra la sua domanda e le chiavi degli altri.
5. Le tabelle che producono query, chiavi e valori sono apprese, non scritte a mano.

## Livello 2 · Approfondito

### Riprendiamo il calcolo, ma da dentro

Al livello 1 vi ho dato la tabella finale. Adesso apriamo la scatola e guardiamo da dove vengono quei numeri, per la sola riga di `cenzo`.

Primo passo: la query di `cenzo`. Nel programma è il vettore (1,40; 0,23). Le chiavi delle quattro parole sono:

| | il | 3(z)o | Vin | cenzo |
|---|---|---|---|---|
| chiave | (0,24; 0,06) | (0,49; 0,10) | (1,33; 0,17) | (1,25; 0,30) |

Secondo passo: il confronto. Il prodotto scalare fra la query di `cenzo` e la chiave di `Vin` è 1,40 × 1,33 + 0,23 × 0,17, cioè circa 1,90. Lo dividiamo per la radice di 2, perché i vettori hanno due componenti, e otteniamo 1,34. Facendo lo stesso con tutte e quattro le chiavi abbiamo i punteggi:

| | il | 3(z)o | Vin | cenzo |
|---|---|---|---|---|
| punteggio | 0,25 | 0,50 | **1,34** | 1,29 |

Terzo passo: la softmax. Si eleva il numero e (circa 2,718) a ciascun punteggio, e poi si divide ciascun risultato per la somma. Gli esponenziali sono circa 1,28; 1,65; 3,83; 3,62, la somma è 10,38, e le percentuali vengono 12%, 16%, 37%, 35%. Ecco la riga della tabella.

Vedete che cosa fa la softmax? I punteggi di `Vin` e di `cenzo` differivano di poco, 1,34 contro 1,29, e infatti i pesi sono vicini. Quelli di `il` erano molto più bassi, e il peso è crollato. La softmax amplifica le differenze, ma non le rende assolute: nessuno riceve zero.

### La temperatura dell'attenzione

Questo ci porta a un fenomeno interessante. Che cosa succede se le query diventano più «decise»? Nel laboratorio moltiplichiamo per tre la tabella che produce le query. I punteggi si triplicano, e la softmax li separa molto di più:

| | il | 3(z)o | Vin | cenzo |
|---|---|---|---|---|
| pesi originali | 12% | 16% | 37% | 35% |
| query ×3 | 2% | 4% | **51%** | 43% |

L'attenzione si è concentrata. È lo stesso effetto della temperatura che conoscete dal modulo 6, applicato non alla scelta della parola ma alla scelta di dove guardare. Un modello addestrato impara anche *quanto* essere deciso, testa per testa: alcune teste guardano quasi solo un token, altre distribuiscono lo sguardo largamente.

### L'attenzione non sa l'ordine

Ecco un fatto che sorprende quasi tutti. Togliete la maschera e rovesciate l'ordine delle quattro parole: «cenzo Vin 3(z)o il». Il nuovo vettore di `cenzo` è *identico* al precedente, (0,567; 0,976), fino alla terza cifra decimale. Il laboratorio ve lo fa verificare.

Perché? Perché l'attenzione confronta tutti con tutti e poi fa una media. E una media non dipende dall'ordine degli addendi. Per l'attenzione, da sola, una frase è un sacchetto di parole. È per questo che serve aggiungere l'informazione di posizione, che è l'argomento della lezione 4.4. Senza, «il padre chiamò la figlia» e «la figlia chiamò il padre» sarebbero la stessa cosa.

### Più di una domanda alla volta

Una parola ha molte ragioni per guardare le altre: la grammatica, il referente, la parola immediatamente precedente, il tema. Un'unica miscela non basta. Per questo il transformer fa molte attenzioni in parallelo, le **teste**, ognuna con le sue tabelle. Lo vediamo nella lezione 4.3. Per adesso tenete a mente che la tabella che avete visto è *una* testa, e che un modello grande ne ha decine per strato e decine di strati.

### Nel vostro lavoro: perché il modello ricompone «Vincenzo»

Ora potete leggere in modo nuovo un dato delle vostre note editoriali. Al livello B il richiamo cade e la parola si ricompone: `Vin` più `cenzo` dà *Vincenzo*. I modelli lo fanno bene, quando le due parti sono nel contesto. Il motivo è proprio l'attenzione: `cenzo` può guardare `Vin` direttamente, anche se fra le due c'è la marca di carta, il richiamo, la segnatura.

Ma notate il rovescio. L'attenzione lavora solo su ciò che è nel contesto. Se la carta precedente non è stata data al modello, `cenzo` non ha niente da guardare. E un modello senza informazione non si ferma: produce comunque la continuazione più probabile. È uno dei motivi per cui le passate per unità di due facciate, nel vostro protocollo, vanno controllate con particolare cura proprio al confine fra un'unità e l'altra.

### Verifica

<details><summary>Se due chiavi danno punteggi 1,34 e 1,29, i pesi saranno molto diversi?</summary>

No. La softmax amplifica le differenze in proporzione alla loro grandezza: punteggi vicini danno pesi vicini (qui 37% e 35%).
</details>

<details><summary>Che cosa succede ai pesi se si moltiplicano tutte le query per tre?</summary>

I punteggi si triplicano e la softmax li separa di più: l'attenzione si concentra sul token più affine (qui `Vin` passa dal 37% al 51%).
</details>

<details><summary>Perché l'attenzione da sola non distingue «il padre chiamò la figlia» da «la figlia chiamò il padre»?</summary>

Perché il nuovo vettore di ogni parola è una media pesata, e la media non dipende dall'ordine. Serve una codifica della posizione.
</details>

## Livello 3 · Esperto

### La formula

Tutto quello che abbiamo fatto a mano si scrive in una riga. Se X è la tabella degli embedding, una riga per token:

Q = X · W_Q   K = X · W_K   V = X · W_V

Attenzione(Q, K, V) = softmax( Q · Kᵀ / √d_k + M ) · V

Leggiamola pezzo per pezzo.

- **Q · Kᵀ** è la tabella di tutti i prodotti scalari: riga i, colonna j, quanto la query del token i somiglia alla chiave del token j. È la tabella dei punteggi del livello 2, per tutte le righe insieme.
- **√d_k** è la radice della dimensione dei vettori. Perché proprio la radice? Se le componenti di query e chiavi sono casuali con varianza 1, il loro prodotto scalare ha varianza d_k. Con d_k = 128, valore tipico, i punteggi avrebbero oscillazioni di ±11 e la softmax darebbe quasi tutto il peso a un solo token, con gradienti quasi nulli durante l'addestramento. Dividere per √d_k riporta la varianza a 1.
- **M** è la maschera: zero dove j ≤ i, meno infinito dove j > i. Poiché e elevato a meno infinito è zero, il futuro riceve peso nullo. È il triangolo vuoto.
- **softmax** si applica riga per riga, e ogni riga somma a 1.
- **· V** fa la media pesata dei valori.

### Il costo

La tabella Q · Kᵀ ha n × n caselle, con n il numero di token. Raddoppiate il contesto e quadruplicate il lavoro dell'attenzione. Con 100.000 token sono 10 miliardi di caselle per testa e per strato. Questa crescita quadratica è la ragione principale per cui la finestra di contesto è limitata, e per cui esiste tutta una letteratura su attenzioni più efficienti. Nella generazione, però, si usa un trucco: le chiavi e i valori dei token già elaborati non cambiano, e si conservano in memoria. È la KV cache, lezione 4.6.

### Che cosa fanno davvero le teste

Gli studi di interpretabilità hanno cominciato ad aprire le teste dei modelli addestrati. Il risultato più noto riguarda le **teste di induzione** (Olsson e altri, 2022): una coppia di teste che insieme realizzano la regola «se prima ho visto A seguito da B, e ora rivedo A, prevedi B». È un meccanismo di copia dal contesto, e si ritiene che stia alla base di molta parte della capacità dei modelli di imparare da esempi messi nel prompt. Pensate a che cosa significa per voi: quando nel Prompt A elencate `segne`, `mesa`, `Colleggio`, state dando a meccanismi di questo tipo qualcosa da copiare.

### Letture del livello 3

- Vaswani e altri, *Attention Is All You Need*, 2017: sezione 3.2. Sono tre pagine, e ora potete leggerle.
- Elhage e altri, *A Mathematical Framework for Transformer Circuits*, Anthropic, 2021: come leggere l'attenzione come somma di «circuiti».
- Olsson e altri, *In-context Learning and Induction Heads*, Anthropic, 2022.

## Percorso di studio guidato

Seguite quest'ordine. Il tempo è indicativo.

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | [Jay Alammar, *The Illustrated Transformer*](https://jalammar.github.io/illustrated-transformer/), fino a «Matrix Calculation of Self-Attention» | 40 min | le figure di query, key, value; i numeri d'esempio | sapreste rifare la sua figura con «il 3(z)o Vin cenzo»? |
| 2 | 3Blue1Brown, *Attention in transformers, step-by-step* (titolo originale *Attention in transformers, visually explained*; YouTube, serie *Neural networks*, capitolo 6) | 30 min | l'esempio dell'aggettivo che «aggiorna» il nome | che cosa rappresenta, nel video, il vettore valore? |
| 3 | Andrej Karpathy, *Let's build GPT: from scratch, in code, spelled out* (YouTube, 2023), la parte sulla self-attention | 60 min | il «trucco matematico» della media pesata con una matrice triangolare | perché la maschera si applica prima della softmax e non dopo? |
| 4 | Vaswani e altri, 2017, sezione 3.2 | 30 min | la formula e la nota sul fattore √d_k | la loro spiegazione del fattore coincide con quella del livello 3? |
| 5 | Elhage e altri, 2021, introduzione e sezione sui circuiti QK e OV | 90 min | la separazione fra «dove guardare» (QK) e «che cosa copiare» (OV) | come si traduce questa separazione nello schedario? |

## Percorsi trasversali che passano da qui

- **Capire perché il modello regolarizza e allucina** (moduli 3 → 4 → 5 → 6): questa lezione spiega come il contesto entra nella previsione; la regolarizzazione di `fu` in `fù` a c. 4r è un caso in cui il contesto, guardato dall'attenzione, spinge verso la forma più frequente nella pagina.
- **Dal manoscritto al modello** (moduli 3 → 4 → 6): dal token al vettore, dal vettore al vettore contestualizzato, dal vettore alla parola generata.
- **La matematica minima** (moduli 1 → 2 → 3 → 4 → 6): il prodotto scalare del modulo 3 e la softmax lavorano qui insieme per la prima volta, in un meccanismo completo che potete calcolare a mano.

## Laboratorio 4.2 · L'attenzione a mano, poi la rompiamo

**Che cosa vi serve**: Python 3, nient'altro. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Copiate il programma qui sotto in un file `attenzione.py` ed eseguitelo con `python3 attenzione.py`.

```python
# Self-attention a una testa, con maschera causale, su quattro token.
# Embedding e matrici sono piccoli e scelti a mano: in un modello vero
# sono appresi e hanno migliaia di dimensioni.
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

# Proiezioni (dimensione del modello 4, dimensione della testa 2)
Wq = [[0.0, 0.1], [0.3, 0.0], [1.0, 0.2], [0.8, 0.1]]
Wk = [[0.1, 0.0], [0.4, 0.1], [0.9, 0.0], [0.7, 0.3]]
Wv = [[1.0, 0.0], [0.0, 1.0], [0.5, 0.5], [0.2, 0.8]]
Q, K, V = matmul(X, Wq), matmul(X, Wk), matmul(X, Wv)
d = len(Q[0])

pesi = []
for i in range(len(token)):
    punteggi = []
    for j in range(len(token)):
        if j > i:
            punteggi.append(float("-inf"))   # maschera causale: niente futuro
        else:
            punteggi.append(sum(q * k for q, k in zip(Q[i], K[j])) / math.sqrt(d))
    pesi.append(softmax(punteggi))

print("pesi di attenzione (riga = chi guarda, colonna = chi è guardato)")
print(" " * 8 + "".join(f"{t:>8s}" for t in token))
for t, riga in zip(token, pesi):
    print(f"{t:>8s}" + "".join(f"{p:8.2f}" for p in riga))

uscita = matmul(pesi, V)                     # media pesata dei vettori valore
print("\nnuovo vettore di 'cenzo':", [round(x, 3) for x in uscita[3]])
```

Dovete ottenere esattamente questo:

```
pesi di attenzione (riga = chi guarda, colonna = chi è guardato)
              il   3(z)o     Vin   cenzo
      il    1.00    0.00    0.00    0.00
   3(z)o    0.48    0.52    0.00    0.00
     Vin    0.18    0.24    0.58    0.00
   cenzo    0.12    0.16    0.37    0.35

nuovo vettore di 'cenzo': [0.567, 0.976]
```

### Passo 2. Rendete l'attenzione più decisa

Subito dopo la definizione di `Wq` aggiungete la riga:

```python
Wq = [[3 * x for x in riga] for riga in Wq]
```

Eseguite di nuovo. La riga di `cenzo` deve diventare `0.02  0.04  0.51  0.43`. Domanda: perché `il` e `3(z)o` sono quasi scomparsi, mentre `cenzo` ha perso poco?

<details><summary>Risposta</summary>

Moltiplicare le query per tre triplica tutti i punteggi. Le differenze fra punteggi alti e bassi crescono, e la softmax, che è esponenziale, schiaccia i bassi. `cenzo` aveva un punteggio vicino a quello di `Vin`, quindi resta in gara.
</details>

### Passo 3. Togliete la maschera

Togliete l'aggiunta del passo 2. Poi sostituite `if j > i:` con `if False:`. Ora ogni token guarda anche quelli che vengono dopo. La riga di `il` diventa `0.23  0.24  0.26  0.26`. Domanda: perché la riga di `cenzo` non cambia?

<details><summary>Risposta</summary>

Perché `cenzo` è l'ultimo token: non c'è niente dopo di lui da mascherare. La maschera cambia solo le righe dei token che hanno un futuro.
</details>

### Passo 4. Mescolate le parole

Tenendo la maschera tolta, rovesciate l'ordine: scrivete `X = X[::-1]` e `token = token[::-1]` subito dopo le definizioni. Cercate il nuovo vettore di `cenzo` (ora è il primo token: cambiate `uscita[3]` in `uscita[0]`). Deve venire di nuovo `[0.567, 0.976]`. Spiegate con parole vostre perché, e che cosa ne segue per un modello di linguaggio.

<details><summary>Risposta</summary>

Senza maschera ogni token fa una media pesata su tutti gli altri, e la media non dipende dall'ordine. L'attenzione, da sola, tratta la frase come un insieme di parole. Ne segue che un modello di linguaggio deve ricevere in qualche modo la posizione delle parole: è la codifica posizionale della lezione 4.4.
</details>

### Passo 5. Una prova sul vostro testo

Aggiungete un quinto token, `Stefano`, con un vettore inventato da voi, e date a `cenzo` una ragione per guardarlo: per esempio un vettore simile a quello di `Vin`. Osservate come si ridistribuisce l'attenzione. Annotate che cosa succede se il nuovo token è molto simile, un po' simile, per niente simile.

<details><summary>Che cosa osservare</summary>

Il peso totale è sempre 100%: aggiungere un candidato attraente sottrae attenzione agli altri, a cominciare da quelli con punteggio simile. È un modo concreto di vedere perché, in un contesto molto lungo e affollato, un'informazione importante può ricevere meno attenzione di quanto meriterebbe: ne parliamo nel modulo 8, a proposito del problema detto *lost in the middle*.
</details>
