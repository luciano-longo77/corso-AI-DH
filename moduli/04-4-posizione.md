# Lezione 4.4 · La posizione: insegnare l'ordine a chi non lo vede

**Parte**: Modulo 4 · Il transformer · lezione 4 di 6
**Durata**: livello 1, 30 minuti · livello 2, 35 minuti · livello 3, 45 minuti · laboratorio, 50 minuti
**Percorsi**: P2, P5

## Dove eravamo rimasti

Nel laboratorio della lezione 4.2 avete fatto un esperimento che sorprende quasi tutti: tolta la maschera e rovesciato l'ordine delle quattro parole, il nuovo vettore di `cenzo` restava identico, (0,567; 0,976). L'attenzione, da sola, tratta la frase come un sacchetto di parole. E nella lezione 4.3, per costruire la testa di induzione, ho dovuto barare: ho detto alla testa del token precedente quale posizione veniva prima, come un'etichetta scritta a mano.

Oggi togliamo l'etichetta e vediamo come il transformer impara l'ordine. Il concetto della lezione: **la posizione va messa dentro i numeri**, e il modo in cui la si mette decide che cosa il modello può fare con le distanze.

## Livello 1 · Essenziale

### Il sacchetto di parole

Riprendiamo l'esempio della lezione 4.2: «il padre chiamò la figlia» e «la figlia chiamò il padre». Stesse parole, senso opposto. Per l'attenzione senza posizione sono identiche: ogni parola fa la sua media pesata delle altre, e una media non sa in che ordine erano gli addendi.

In A 31 l'ordine porta informazione dappertutto. «il primo Pietro, il 2(ond)o Carlo, il 3(z)o Vin»: qui il copista ha scritto gli ordinali, ma il nome che segue «il 3(z)o» è il terzo fratello *perché viene subito dopo*. Il richiamo `cenzo` vale come compimento di `Vin` perché sta alla fine della carta e la carta seguente riprende da lì. Togliete l'ordine e non resta niente di tutto questo.

Il problema è chiaro. La domanda è: come si scrive la posizione in un vettore?

### Il numero di riga

Voi la posizione la scrivete continuamente, con un sistema che conoscete bene: carta e riga. Il profilo del testimone colloca l'unico `fu` senza accento «a c. 4r r. 15». È un indirizzo.

L'idea più ingenua, per un modello, sarebbe la stessa: aggiungere a ogni token un numero, la sua posizione: 1, 2, 3, fino a 100.000. Ma un numero che cresce senza limite è un pessimo ingrediente per una rete neurale. Alla posizione 100.000 quel numero sommerebbe tutto il resto del vettore. Serve una rappresentazione della posizione che resti sempre della stessa grandezza.

### La soluzione del 2017: un orologio con molte lancette

Il transformer originale usa un'idea elegante. Pensate a un orologio con molte lancette che girano a velocità diverse: una velocissima, una più lenta, una lentissima. Leggendo insieme la posizione di tutte le lancette, sapete esattamente che ora è, anche se ogni lancetta da sola si ripete continuamente.

La **codifica sinusoidale** fa proprio questo. A ogni posizione associa un vettore costruito con seni e coseni a frequenze diverse: alcune coppie di numeri cambiano rapidamente da una posizione all'altra, altre lentamente. Ogni posizione ha così un'impronta unica, e tutti i numeri restano fra −1 e 1. Questo vettore si **somma** all'embedding del token, prima del primo strato.

Nel laboratorio stampate l'impronta delle prime cinque posizioni con soli quattro numeri. La prima coppia, la lancetta veloce, cambia molto a ogni passo: 0; 0,84; 0,91; 0,14; −0,76. La seconda coppia, la lancetta lenta, si muove appena: 0; 0,01; 0,02; 0,03; 0,04.

Esiste anche un'alternativa più semplice: lasciare che il modello *impari* un vettore per ogni posizione, come impara gli embedding dei token. Lo facevano per esempio BERT e GPT-2. Il difetto è che il modello conosce solo le posizioni viste in addestramento: GPT-2 ne aveva 1024, e la 1025 per lui non esiste.

### Contare le distanze, non gli indirizzi

Ora una riflessione da filologo. Per capire che `cenzo` completa `Vin`, vi serve sapere che `Vin` è alla riga 15? No. Vi serve sapere che `Vin` è *subito prima*. Che la coppia stia in cima alla pagina o in fondo non cambia nulla. Conta la **distanza relativa**, non l'indirizzo assoluto.

Molti modelli recenti usano una codifica che rispetta esattamente questa intuizione. Si chiama **RoPE**, *rotary position embedding*, codifica rotativa della posizione (Su e altri, 2021). Funziona così: prima di confrontare query e chiavi, si **ruotano** entrambe di un angolo proporzionale alla loro posizione. La query del token in posizione 10 è ruotata di 10 scatti, la chiave del token in posizione 9 di 9 scatti.

Ora pensate a due lancette che ruotano dello stesso numero di scatti: l'angolo *fra* di loro non cambia. Il prodotto scalare fra query e chiave, che dipende proprio dall'angolo fra i due vettori, finisce per dipendere solo dalla **differenza** fra le posizioni. Nel laboratorio lo verificate: il punteggio fra la query di `cenzo` e la chiave di `Vin`, a distanza 1, vale 1,636 sia nelle posizioni 3 e 2, sia nelle posizioni 10 e 9, sia nelle posizioni 500 e 499. A distanza 2 vale 0,970, ovunque.

### Che cosa cambia nell'attenzione

Rifacciamo allora l'esperimento della lezione 4.2, con RoPE. Nell'ordine giusto, «il 3(z)o Vin cenzo», `cenzo` dà il 35% a `Vin`. Ora mescoliamo: «Vin il 3(z)o cenzo». Senza posizione, i pesi restano identici, 37% a `Vin` come prima. Con RoPE, `Vin` è ora a tre posizioni di distanza e il suo peso crolla al 14%.

Finalmente l'attenzione sa che `Vin` è lontano. Ed è esattamente il segnale che serve: un troncone di nome si completa con il frammento che lo segue *immediatamente*, non con uno a tre parole di distanza.

### Verifica

<details><summary>Perché non basta aggiungere al vettore il numero della posizione, 1, 2, 3…?</summary>

Perché quel numero cresce senza limite e, nelle posizioni lontane, sommerge il resto del vettore. Serve una rappresentazione della posizione che resti sempre della stessa grandezza, come i seni e coseni o le rotazioni.
</details>

<details><summary>Che cosa hanno in comune la codifica sinusoidale e un orologio?</summary>

Entrambi descrivono un momento con molte «lancette» che girano a velocità diverse: ognuna da sola si ripete, ma la loro combinazione identifica la posizione in modo univoco.
</details>

<details><summary>Che cosa garantisce RoPE che la codifica sinusoidale sommata non garantisce direttamente?</summary>

Che il punteggio fra query e chiave dipenda solo dalla distanza fra le due posizioni, non dalla loro posizione assoluta: ruotando entrambe, l'angolo fra di loro dipende solo dalla differenza delle rotazioni.
</details>

### Riepilogo in cinque righe

1. L'attenzione da sola non conosce l'ordine: la posizione va aggiunta ai numeri.
2. Il numero grezzo della posizione non va bene, perché cresce senza limite.
3. La codifica sinusoidale somma all'embedding un'impronta fatta di seni e coseni a frequenze diverse.
4. Le posizioni apprese funzionano, ma solo fino alla lunghezza vista in addestramento.
5. RoPE ruota query e chiavi: il punteggio dipende dalla distanza relativa, che è ciò che conta per leggere.

## Livello 2 · Approfondito

### La tabella delle lancette, letta da vicino

Ecco l'uscita completa della parte 3 del programma:

| posizione | lancetta veloce, seno | lancetta veloce, coseno | lancetta lenta, seno | lancetta lenta, coseno |
|---|---|---|---|---|
| 0 | 0,000 | 1,000 | 0,000 | 1,000 |
| 1 | 0,841 | 0,540 | 0,010 | 1,000 |
| 2 | 0,909 | −0,416 | 0,020 | 1,000 |
| 3 | 0,141 | −0,990 | 0,030 | 1,000 |
| 4 | −0,757 | −0,654 | 0,040 | 0,999 |

La lancetta veloce avanza di un radiante per posizione, e compie un giro completo in circa 6,3 posizioni. La lenta avanza di un centesimo di radiante, e per un giro le servono circa 628 posizioni. Con quattro numeri soli, le posizioni si distinguono bene fino a qualche centinaio. In un modello vero, con centinaia di numeri per token, ci sono centinaia di lancette, la più lenta delle quali, con la formula del 2017, impiega decine di migliaia di posizioni per un giro.

Vi chiederete: sommare questa impronta all'embedding non rovina il significato della parola? Un po' sì, in teoria. In pratica i vettori hanno centinaia o migliaia di dimensioni, e l'addestramento impara a tenere le due informazioni in «zone» abbastanza separate del vettore. Vaswani e colleghi provarono anche le posizioni apprese e riportarono risultati quasi identici; scelsero i seni e coseni sperando che il modello si estendesse meglio a frasi più lunghe di quelle viste.

### RoPE in numeri

Nella parte 2 del programma la query di `cenzo` e la chiave di `Vin` vengono ruotate prima del prodotto scalare. Senza rotazione il loro prodotto scalare vale 1,901 (è l'1,90 che avete calcolato a mano nella lezione 4.2, prima della divisione per √2). Ecco che cosa succede al variare della distanza, con 0,5 radianti per scatto:

| posizioni | distanza | punteggio |
|---|---|---|
| 3 e 3 | 0 | 1,901 |
| 3 e 2, oppure 10 e 9, oppure 500 e 499 | 1 | 1,636 |
| 3 e 1, oppure 10 e 8 | 2 | 0,970 |
| 8 e 2 | 6 | −1,892 |
| 15 e 2, oppure 16 e 3 | 13 | 1,842 |

Le prime righe sono la buona notizia: il punteggio dipende solo dalla distanza. L'ultima riga è il problema: a distanza 13 il punteggio torna quasi quello di distanza 0. Perché? Perché 13 scatti da 0,5 radianti fanno 6,5 radianti, poco più di un giro completo (6,28). Con una sola lancetta, la rotazione si ripete. È per questo che RoPE, nei modelli veri, usa molte coppie di numeri, ciascuna con la sua velocità, come la codifica sinusoidale: le lancette veloci distinguono i vicini, le lente le grandi distanze, e insieme non tornano mai allo stesso punto dentro la lunghezza di contesto prevista.

Notate infine un effetto secondario, nella parte 1 del programma. Con RoPE, `cenzo` dà a sé stesso il 39% invece del 35%. Il motivo: il confronto con sé stesso è a distanza 0, nessuna rotazione, e il punteggio resta pieno; quello con `Vin`, a distanza 1, viene un po' ridotto dalla rotazione.

### La maschera causale sa già qualcosa

Ecco una sottigliezza che vi riporta all'esperimento della lezione 4.2. Lì, per mostrare che l'attenzione non vede l'ordine, abbiamo dovuto **togliere** la maschera. Perché? Perché con la maschera l'attenzione non è più del tutto cieca all'ordine: il primo token può guardare solo sé stesso, il secondo due token, il decimo dieci. Ogni posizione ha un «campo visivo» di ampiezza diversa, e da questo un modello può ricavare indirettamente dove si trova. Alcuni studi hanno mostrato che modelli generativi addestrati senza alcuna codifica di posizione imparano comunque informazioni posizionali (Haviv e altri, 2022). Nei modelli in uso, però, una codifica esplicita c'è quasi sempre.

### Più lunghi di quanto hanno visto

Il punto pratico più importante della codifica della posizione riguarda la lunghezza. Un modello addestrato su testi fino a una certa lunghezza ha visto solo certe distanze. Che cosa succede oltre? Con le posizioni apprese, semplicemente non si può andare. Con le codifiche sinusoidali o rotative si può calcolare l'impronta di qualunque posizione, ma il modello non ha mai imparato a usare quelle grandi rotazioni, e in genere peggiora.

Per questo esiste una piccola letteratura su come **estendere la finestra di contesto** di un modello già addestrato, per esempio «comprimendo» le posizioni in modo che il nuovo testo lungo ricada nelle rotazioni già note, e poi addestrando ancora un po' su testi lunghi. Non è un dettaglio: è una delle strade per cui le finestre di contesto, negli ultimi anni, sono cresciute tanto.

### Nel vostro lavoro: righe, carte e token

Il modello riceve una posizione per ogni *token*, non per ogni riga o carta. Le vostre convenzioni lo aiutano: nella diplomatica `/` marca il cambio di riga e `// (c. 2r)` il cambio di carta. Sono token come gli altri, e l'attenzione li può usare come punti di riferimento. Ma «la riga 15 di c. 4r» non è un'informazione che il modello possiede direttamente: per ricavarla dovrebbe contare i `/` dall'ultimo marcatore di carta, e contare con precisione non è un'operazione per cui l'attenzione sia fatta.

La conseguenza pratica: quando il profilo vi dice che l'unico `fu` è a c. 4r r. 15, quell'indirizzo è utilissimo a voi, che validate sull'originale. Per guidare un modello sono più utili gli appigli testuali, come le parole vicine, che il profilo riporta infatti accanto all'indirizzo: «cose di deuotione, fu sempre diuotis/sima». Un contesto locale si trova con l'attenzione; un numero di riga va calcolato.

### Verifica

<details><summary>Nella tabella sinusoidale, perché la quarta colonna resta quasi a 1?</summary>

Perché è il coseno della lancetta lenta, che avanza di un centesimo di radiante per posizione: dopo quattro posizioni l'angolo è 0,04, e il coseno di 0,04 è circa 0,999.
</details>

<details><summary>Perché a distanza 13 il punteggio RoPE torna quasi quello di distanza 0, e come si evita nei modelli veri?</summary>

Perché con 0,5 radianti per scatto 13 scatti fanno quasi un giro completo. Nei modelli veri si usano molte coppie con velocità diverse, così che la combinazione delle rotazioni non si ripeta dentro la lunghezza di contesto.
</details>

<details><summary>Perché, per mostrare che l'attenzione non vede l'ordine, nella lezione 4.2 si è tolta la maschera?</summary>

Perché la maschera dà a ogni posizione un campo visivo di ampiezza diversa, e da questo il modello può ricavare indirettamente la posizione. Senza maschera l'attenzione è davvero indifferente all'ordine.
</details>

## Livello 3 · Esperto

### La codifica sinusoidale

Per la posizione pos e per i = 0, 1, …, d/2 − 1:

PE(pos, 2i) = sin( pos / 10000^(2i/d) )
PE(pos, 2i+1) = cos( pos / 10000^(2i/d) )

Il vettore PE(pos) si somma all'embedding. Le frequenze vanno da 1 radiante per posizione a 1/10000, in progressione geometrica. Vaswani e colleghi notano che, per ogni spostamento fisso k, PE(pos + k) è una funzione lineare di PE(pos): per ogni coppia è una rotazione. È l'osservazione da cui, quattro anni dopo, nasce RoPE.

### RoPE

Si dividono le d_k componenti della query in coppie, e la coppia i della query in posizione m si ruota di un angolo m · θᵢ, con θᵢ = 10000^(−2i/d_k). Lo stesso per le chiavi. Indicando con R(α) la rotazione di un angolo α nel piano:

⟨ R(m·θ) q , R(n·θ) k ⟩ = ⟨ q , R((n − m)·θ) k ⟩

perché una rotazione conserva il prodotto scalare e le rotazioni si compongono sommando gli angoli. Il punteggio dipende da m e n solo attraverso n − m. Tre differenze rispetto alla codifica sinusoidale: la posizione non si somma all'embedding ma agisce su query e chiavi; agisce in **ogni strato**, non solo all'ingresso; e i valori non vengono ruotati, quindi ciò che si copia non è contaminato dalla posizione.

### Altre soluzioni

- **Posizioni relative apprese** (Shaw, Uszkoreit e Vaswani, 2018): un vettore appreso per ogni distanza, fino a una distanza massima, aggiunto nel calcolo dell'attenzione.
- **ALiBi** (Press, Smith e Lewis, 2021): niente vettori di posizione; al punteggio fra i e j si sottrae una penalità proporzionale alla distanza, m · |i − j|, con una pendenza m diversa per ogni testa. Gli autori mostrano che il modello si estende a testi più lunghi di quelli visti in addestramento meglio delle alternative che confrontano.
- **Nessuna codifica** (*NoPE*): Haviv e altri (2022) e Kazemnejad e altri (2023) studiano modelli generativi senza codifica esplicita, che ricavano la posizione dalla maschera causale; il secondo lavoro trova che in alcuni compiti generalizzano alla lunghezza meglio di quelli con codifica.

### Estendere il contesto

Con RoPE, un modello addestrato su contesti di lunghezza L non ha mai visto angoli m · θᵢ con m > L. L'**interpolazione delle posizioni** (Chen e altri, 2023) riscala le posizioni di un fattore L / L′, così che un contesto di lunghezza L′ ricada negli angoli noti, e richiede un breve addestramento aggiuntivo. Varianti successive, come YaRN (Peng e altri, 2023), riscalano in modo diverso le frequenze veloci e quelle lente, per non perdere la capacità di distinguere i vicini. Quali di queste tecniche usino i modelli commerciali, in genere, non è dichiarato.

### Letture del livello 3

- Vaswani e altri, *Attention Is All You Need*, 2017, sezione 3.5.
- Su e altri, *RoFormer: Enhanced Transformer with Rotary Position Embedding*, 2021.
- Press, Smith e Lewis, *Train Short, Test Long: Attention with Linear Biases Enables Input Length Extrapolation*, 2021.
- Kazemnejad e altri, *The Impact of Positional Encoding on Length Generalization in Transformers*, 2023.
- Chen e altri, *Extending Context Window of Large Language Models via Positional Interpolation*, 2023.

## Percorso di studio guidato

Seguite quest'ordine. Il tempo è indicativo.

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | [Jay Alammar, *The Illustrated Transformer*](https://jalammar.github.io/illustrated-transformer/), sezione «Representing The Order of The Sequence Using Positional Encoding» | 25 min | la figura a colori della codifica sinusoidale | dove vedete, nella figura, le lancette veloci e quelle lente? |
| 2 | Vaswani e altri, 2017, sezione 3.5 | 20 min | la formula e la motivazione della scelta | perché preferiscono i seni e coseni alle posizioni apprese? |
| 3 | Su e altri, 2021, sezione sulla formulazione di RoPE | 60 min | la rotazione a coppie e la dimostrazione della dipendenza relativa | coincide con la formula del livello 3? |
| 4 | Press e altri, 2021, introduzione e figura 1 | 40 min | come cambia la perplessità oltre la lunghezza di addestramento | che cosa succede alla codifica sinusoidale oltre quella lunghezza? |
| 5 | Chen e altri, 2023, introduzione | 30 min | l'idea di interpolare invece di estrapolare | perché riscalare le posizioni è più sicuro che lasciarle crescere? |

## Percorsi trasversali che passano da qui

- **Dal manoscritto al modello** (moduli 3 → 4 → 6): il token arriva al modello con due informazioni, che cosa è e dove sta; questa lezione dice come si scrive la seconda, e perché il modello conta i token e non le righe.
- **La matematica minima** (moduli 1 → 2 → 3 → 4 → 6): seni, coseni e rotazioni; il prodotto scalare del modulo 3 dipende dall'angolo fra due vettori, e ruotandoli entrambi si controlla che cosa misura.

## Laboratorio 4.4 · Rotazioni

**Che cosa vi serve**: Python 3 e, per l'ultimo passo, un modello in chat. **Tempo**: 50 minuti.

### Passo 1. Eseguite il programma

Copiate il programma in un file `posizione.py` ed eseguitelo con `python3 posizione.py`.

```python
# La posizione nell'attenzione: tre esperimenti sugli stessi quattro token
# della lezione 4.2 (stessi embedding, stesse tabelle Wq e Wk).
import math

token = ["il", "3(z)o", "Vin", "cenzo"]
emb = {"il": [1.0, 0.0, 0.0, 0.2], "3(z)o": [0.0, 1.0, 0.1, 0.0],
       "Vin": [0.0, 0.2, 1.0, 0.5], "cenzo": [0.1, 0.0, 0.6, 1.0]}
Wq = [[0.0, 0.1], [0.3, 0.0], [1.0, 0.2], [0.8, 0.1]]
Wk = [[0.1, 0.0], [0.4, 0.1], [0.9, 0.0], [0.7, 0.3]]
THETA = 0.5          # angolo di rotazione per ogni passo di posizione (RoPE)

def proietta(x, W):
    return [sum(x[i] * W[i][j] for i in range(len(x))) for j in range(len(W[0]))]

def ruota(v, pos):   # RoPE in due dimensioni: ruota il vettore di pos * THETA
    a = pos * THETA
    return [v[0] * math.cos(a) - v[1] * math.sin(a),
            v[0] * math.sin(a) + v[1] * math.cos(a)]

def softmax(v):
    m = max(v); e = [math.exp(x - m) for x in v]; s = sum(e)
    return [x / s for x in e]

def pesi_di(parola, seq, rope):
    # attenzione SENZA maschera, per isolare l'effetto della posizione
    Q = [proietta(emb[t], Wq) for t in seq]
    K = [proietta(emb[t], Wk) for t in seq]
    if rope:
        Q = [ruota(q, p) for p, q in enumerate(Q)]
        K = [ruota(k, p) for p, k in enumerate(K)]
    i = seq.index(parola)
    pesi = softmax([sum(a * b for a, b in zip(Q[i], K[j])) / math.sqrt(2)
                    for j in range(len(seq))])
    return "  ".join(f"{t} {pesi[seq.index(t)]:.2f}" for t in token)

print("1. Dove guarda 'cenzo', nell'ordine giusto e in uno mescolato")
mescolato = ["Vin", "il", "3(z)o", "cenzo"]
for rope in (False, True):
    print("   con RoPE" if rope else "   senza posizione")
    print("     giusto:     ", pesi_di("cenzo", token, rope))
    print("     mescolato:  ", pesi_di("cenzo", mescolato, rope))

print("2. RoPE: punteggio fra la query di 'cenzo' e la chiave di 'Vin'")
q, k = proietta(emb["cenzo"], Wq), proietta(emb["Vin"], Wk)
for m, n in ((3, 2), (10, 9), (500, 499), (3, 1), (10, 8)):
    s = sum(a * b for a, b in zip(ruota(q, m), ruota(k, n)))
    print(f"   cenzo in posizione {m:3d}, Vin in posizione {n:3d}"
          f" (distanza {m - n}): punteggio {s:.3f}")

print("3. Codifica sinusoidale (d = 4): il vettore sommato a ogni posizione")
for pos in range(5):
    pe = []
    for i in range(0, 4, 2):
        freq = 1 / 10000 ** (i / 4)
        pe += [math.sin(pos * freq), math.cos(pos * freq)]
    print(f"   posizione {pos}: " + "  ".join(f"{x:6.3f}" for x in pe))
```

Dovete ottenere esattamente questo:

```
1. Dove guarda 'cenzo', nell'ordine giusto e in uno mescolato
   senza posizione
     giusto:      il 0.12  3(z)o 0.16  Vin 0.37  cenzo 0.35
     mescolato:   il 0.12  3(z)o 0.16  Vin 0.37  cenzo 0.35
   con RoPE
     giusto:      il 0.11  3(z)o 0.15  Vin 0.35  cenzo 0.39
     mescolato:   il 0.16  3(z)o 0.21  Vin 0.14  cenzo 0.49
2. RoPE: punteggio fra la query di 'cenzo' e la chiave di 'Vin'
   cenzo in posizione   3, Vin in posizione   2 (distanza 1): punteggio 1.636
   cenzo in posizione  10, Vin in posizione   9 (distanza 1): punteggio 1.636
   cenzo in posizione 500, Vin in posizione 499 (distanza 1): punteggio 1.636
   cenzo in posizione   3, Vin in posizione   1 (distanza 2): punteggio 0.970
   cenzo in posizione  10, Vin in posizione   8 (distanza 2): punteggio 0.970
3. Codifica sinusoidale (d = 4): il vettore sommato a ogni posizione
   posizione 0:  0.000   1.000   0.000   1.000
   posizione 1:  0.841   0.540   0.010   1.000
   posizione 2:  0.909  -0.416   0.020   1.000
   posizione 3:  0.141  -0.990   0.030   1.000
   posizione 4: -0.757  -0.654   0.040   0.999
```

Domanda: nella parte 1, senza posizione, le due righe sono identiche. Che cosa vi ricorda?

<details><summary>Risposta</summary>

Il passo 4 del laboratorio 4.2: senza posizione e senza maschera l'attenzione è indifferente all'ordine. Con RoPE le due righe si separano.
</details>

### Passo 2. Conta la distanza, non l'indirizzo

Cambiate la riga `mescolato = ...` in `mescolato = ["3(z)o", "il", "Vin", "cenzo"]`. Ora `Vin` è di nuovo subito prima di `cenzo`, ma `il` e `3(z)o` sono scambiati. La riga «mescolato» con RoPE deve diventare `il 0.13  3(z)o 0.12  Vin 0.35  cenzo 0.40`. Domanda: perché il peso di `Vin` è lo stesso dell'ordine giusto, mentre quelli di `il` e `3(z)o` cambiano?

<details><summary>Risposta</summary>

Perché con RoPE il punteggio dipende solo dalla distanza: `Vin` è a distanza 1 in entrambi gli ordini, quindi ha lo stesso punteggio. `il` e `3(z)o` hanno scambiato le distanze, 3 e 2, e i loro punteggi cambiano di conseguenza.
</details>

### Passo 3. Una rotazione più rapida

Rimettete il `mescolato` originale e cambiate `THETA = 0.5` in `THETA = 1.0`. Nella parte 1, con RoPE, dovete ottenere `il 0.11  3(z)o 0.11  Vin 0.28  cenzo 0.50` per l'ordine giusto e `il 0.15  3(z)o 0.22  Vin 0.04  cenzo 0.59` per quello mescolato; nella parte 2, `0.970` a distanza 1 e `-0.853` a distanza 2. Domanda: che effetto ha una lancetta più veloce?

<details><summary>Risposta</summary>

Distingue di più le distanze piccole: già a distanza 1 il punteggio scende molto, e a distanza 3 `Vin` riceve quasi nulla. Ma, come vedrete nel passo successivo, una lancetta veloce compie presto un giro intero, e allora distanze diverse diventano indistinguibili.
</details>

### Passo 4. Il giro completo

Rimettete `THETA = 0.5`. Nella parte 2 sostituite la riga `for m, n in ...` con:

```python
for m, n in ((3, 3), (3, 2), (8, 2), (15, 2), (16, 3)):
```

Dovete ottenere i punteggi `1.901`, `1.636`, `-1.892`, `1.842`, `1.842` per le distanze 0, 1, 6, 13, 13. Domanda: perché la distanza 13 assomiglia alla distanza 0, e che cosa ne concludete per i modelli veri?

<details><summary>Risposta</summary>

Perché 13 × 0,5 = 6,5 radianti, poco più di un giro (6,28): la query torna quasi allineata a come era senza rotazione. Con una sola coppia di numeri la posizione si ripete. I modelli veri usano molte coppie a velocità diverse, come le lancette di un orologio, così che la combinazione non si ripeta dentro il contesto.
</details>

### Passo 5. Righe e token, con un modello vero

Aprite un modello in chat. Incollate la trascrizione diplomatica di c. 1v dal file [A31_diplomatica.md](REPO:data/trascrizioni/A31_diplomatica.md), dal marcatore `(c. 1v)` fino a `// (c. 2r)`, con le barre `/` che separano le righe. Chiedete: «Quale parola apre la riga 11 di questa carta? Rispondi solo con la parola». Poi chiedete: «Quale parola segue immediatamente "et una"?». Ripetete in una chat nuova.

<details><summary>Che cosa osservare</summary>

Il riferimento, contato a mano: la riga 11 si apre con «spesso», e dopo «et una» viene «sorella», oltre una barra di fine riga. La seconda domanda chiede un contesto locale, che l'attenzione trova direttamente; la prima chiede di contare le barre, un'operazione che il modello deve eseguire token dopo token e che non è garantita. Annotate se le risposte coincidono con il vostro conteggio e se cambiano fra una chat e l'altra. Qualunque sia l'esito, la lezione pratica è la stessa del livello 2: per orientare un modello, un appiglio testuale vale più di un numero di riga.
</details>
