# Lezione 4.6 · Generare: maschera causale, KV cache, costo del contesto

**Parte**: Modulo 4 · Il transformer · lezione 6 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, 45 minuti · laboratorio, 50 minuti
**Percorsi**: P2, P3, P6

## Dove eravamo rimasti

Nella lezione 4.5 abbiamo montato la macchina intera: embedding con la posizione, decine di blocchi con attenzione a più teste e MLP, il flusso residuo che li attraversa, e alla fine i logit, un punteggio per ogni token del vocabolario.

Oggi la facciamo lavorare. Vediamo come un transformer **scrive**, un token dopo l'altro; perché quel triangolo vuoto nella tabella della lezione 4.2, la maschera causale, è ciò che rende possibile sia l'addestramento sia la generazione; e quanto costa, in calcolo e in memoria, un contesto lungo. Il concetto della lezione: **il modello genera guardando solo il passato, e ogni token in più nel passato ha un prezzo.**

## Livello 1 · Essenziale

### Tre famiglie di transformer

Il transformer del 2017 era fatto per tradurre, e aveva due metà. Un **codificatore** (*encoder*) leggeva la frase da tradurre, e ogni sua parola poteva guardare tutte le altre, prima e dopo. Un **decodificatore** (*decoder*) scriveva la traduzione, guardando le parole già scritte e, attraverso un'attenzione apposita, la frase di partenza.

Poi le strade si sono divise:

- i modelli **solo codificatore**, come BERT (2018): ogni token vede tutto il testo, a destra e a sinistra. Sono ottimi per classificare un testo o produrne una rappresentazione, ma non sono fatti per scrivere;
- i modelli **solo decodificatore**, come la famiglia GPT: ogni token vede **solo i precedenti**. Quasi tutti i modelli conversazionali, nelle descrizioni pubbliche, sono di questo tipo.

Quando usate Claude o Gemini per trascrivere, state usando, per quanto è dato sapere, un modello di questa seconda famiglia, a cui si aggiunge la parte che legge le immagini (modulo 6).

### La maschera causale, rivista

Ricordate la tabella della lezione 4.2: `il` guardava solo sé stesso, `cenzo` guardava tutti e quattro. In alto a destra, un triangolo vuoto. È la **maschera causale**: prima della softmax, i punteggi verso le posizioni successive vengono messi a meno infinito, e il loro peso diventa zero.

Perché è così importante? Pensate a un esercizio di dettato con il foglio coperto. Il maestro vi mostra una riga del testo alla volta, e voi dovete indovinare la parola successiva prima che lui scopra il resto. Se poteste sbirciare sotto il foglio, l'esercizio non insegnerebbe niente.

Un modello si addestra proprio così: indovinando il token successivo. E qui la maschera fa un piccolo miracolo. In una sola frase di mille token ci sono mille esercizi: indovina il secondo token dal primo, il terzo dai primi due, e così via. Grazie alla maschera ogni posizione vede solo il suo passato, quindi **tutti i mille esercizi si possono svolgere insieme, in un solo passaggio**, senza che nessuno sbirci la risposta. È questo, più di ogni altra cosa, che rende l'addestramento dei transformer così efficiente: la promessa del parallelismo che vi avevo fatto nella lezione 4.1.

### Un token alla volta

Al momento dell'uso, invece, il parallelismo finisce. Il modello genera in modo **autoregressivo**, cioè usando il proprio stesso prodotto come ingresso:

1. riceve il contesto: istruzioni, immagine, testo già scritto;
2. calcola la distribuzione di probabilità sul token successivo;
3. ne sceglie uno (come, lo vedrete nel modulo 6);
4. lo aggiunge al contesto, e ricomincia dal punto 2.

Ogni token generato richiede un passaggio attraverso tutti i blocchi. Il futuro non esiste ancora: lo sta scrivendo.

Nel laboratorio di oggi riprendiamo il «copista» della lezione 4.3, la testa di induzione, e lo facciamo generare. Gli diamo «il 3(z)o Vin cenzo et il 4(t)o Stefano . li tre primi entrarono . il 3(z)o» e gli chiediamo otto token. Scrive: «Vin cenzo et il 3(z)o Vin cenzo et». Le prime parole sono giuste, perché le copia dal contesto. Poi, arrivato a `il`, trova nel contesto `il 3(z)o` due volte e `il 4(t)o` una volta, sceglie la continuazione più frequente e cade in un **ciclo**: riscrive all'infinito la stessa sequenza. Un modello vero ha molti più segnali di questo copista, ma la tendenza a ripetere ciò che è già nel contesto è reale, ed è uno dei motivi per cui il modo di scegliere il token (modulo 6) è importante.

### La KV cache: non ricalcolare il passato

Ogni volta che il modello aggiunge un token, deve rifare l'attenzione. Il nuovo token ha bisogno delle chiavi e dei valori di tutti i token precedenti. Ricalcolarli ogni volta?

Ecco dove la maschera causale fa un secondo regalo. Poiché nessun token guarda il futuro, aggiungere un token alla fine **non cambia niente** nei token precedenti: le loro chiavi e i loro valori, in ogni strato, restano identici. Allora si possono conservare in memoria e riusare. Questa memoria si chiama **KV cache** (K per *key*, chiave, V per *value*, valore). A ogni passo si calcolano query, chiave e valore del solo token nuovo.

Nel laboratorio contiamo il lavoro. Senza cache, per generare otto token, il nostro copista calcola 156 chiavi; con la cache ne calcola 23, una per posizione. Ma attenzione: i **confronti** fra la query nuova e le chiavi restano 156 in entrambi i casi. La cache risparmia il ricalcolo, non lo sguardo: ogni token nuovo deve comunque guardare tutto il passato.

### Il prezzo del contesto

E qui arriviamo al costo. Due conti, che vi conviene tenere sempre in mente.

Primo: **la tabella dei punteggi cresce con il quadrato**. Per un contesto di n token, la tabella dell'attenzione ha n × n caselle, per ogni testa e ogni strato. Con 2.000 token sono 4 milioni di caselle; con 200.000 token, 40 miliardi. Contesto cento volte più lungo, lavoro diecimila volte più grande.

Secondo: **la KV cache cresce in proporzione alla lunghezza**, ma è grande. Per una configurazione ipotetica, ma dell'ordine di quelle descritte per modelli aperti di media taglia, il programma del laboratorio calcola 128 KiB per token. Con 200.000 token sono più di 24 GiB di memoria, per una sola conversazione.

Per questo ogni modello ha una **finestra di contesto** massima, e per questo i fornitori fanno pagare a token, anche i token che il modello si limita a leggere.

### Il contesto è l'unica memoria

Un'ultima conseguenza, la più importante per chi costruisce agenti. Fra una chiamata e l'altra il modello non ricorda niente: i suoi pesi non cambiano mentre lo usate. Tutto quello che sa della vostra conversazione, del vostro progetto, delle carte precedenti, è nel contesto, e quindi nella KV cache. Ciò che non è nel contesto, per il modello, in quel momento non esiste. Sarà il punto di partenza dei moduli 7 e 8.

### Verifica

<details><summary>Perché la maschera causale rende efficiente l'addestramento?</summary>

Perché ogni posizione vede solo il proprio passato: ogni posizione di una frase diventa un esercizio valido di «indovina il token successivo», e tutti gli esercizi si calcolano insieme in un solo passaggio, senza che nessuno veda la risposta.
</details>

<details><summary>Perché le chiavi e i valori dei token già elaborati si possono conservare?</summary>

Perché, con la maschera causale, aggiungere un token alla fine non cambia nulla di ciò che i token precedenti vedono: le loro chiavi e i loro valori, in ogni strato, restano identici.
</details>

<details><summary>Che cosa risparmia la KV cache, e che cosa no?</summary>

Risparmia il ricalcolo di chiavi e valori dei token passati. Non risparmia i confronti: ogni token nuovo deve comunque confrontare la sua query con tutte le chiavi del passato.
</details>

### Riepilogo in cinque righe

1. I modelli conversazionali sono, nelle descrizioni pubbliche, transformer solo decodificatore: ogni token vede solo il passato.
2. La maschera causale permette di addestrare su tutte le posizioni di un testo in un solo passaggio.
3. Si genera un token alla volta, rimettendo ogni token prodotto nel contesto.
4. La KV cache conserva chiavi e valori del passato, che non cambiano: risparmia calcolo, costa memoria.
5. La tabella dell'attenzione cresce con il quadrato del contesto, la cache linearmente: il contesto lungo costa.

## Livello 2 · Approfondito

### Leggere e scrivere: le due fasi

Quando inviate una richiesta, il modello lavora in due fasi diverse. Nella prima, detta di **riempimento** (*prefill*), legge tutto il contesto che gli date: istruzioni, immagine, testo. Questa fase si svolge in parallelo su tutte le posizioni, come nell'addestramento, e produce la KV cache. Nella seconda, la **decodifica** (*decode*), genera un token alla volta, ciascuno con un passaggio completo attraverso i blocchi.

Ne seguono due cose che forse avete notato usando i modelli. Il tempo prima che compaia la prima parola dipende soprattutto da quanto è lungo il contesto; il ritmo con cui poi le parole compaiono dipende da quanto è grande il modello e da quanta cache deve leggere. E un prompt lungo, letto in parallelo, costa in tempo meno di quanto costerebbe generare lo stesso numero di token.

### I conti della cache

La memoria della KV cache, per ogni token, è:

2 (una chiave e un valore) × strati × teste che hanno chiavi e valori propri × numeri per testa × byte per numero

Con la configurazione ipotetica del laboratorio, 32 strati, 8 teste chiave-valore, 128 numeri per testa, 2 byte per numero: 2 × 32 × 8 × 128 × 2 = 131.072 byte, cioè 128 KiB per token.

| token nel contesto | KV cache | caselle della tabella, per testa e strato |
|---|---|---|
| 2.000 | 0,24 GiB | 4 milioni |
| 8.000 | 0,98 GiB | 64 milioni |
| 32.000 | 3,91 GiB | circa un miliardo |
| 200.000 | 24,41 GiB | 40 miliardi |

Perché ho scritto «8 teste chiave-valore»? Perché molti modelli recenti non danno a ogni testa chiavi e valori propri. Ricordate dalla lezione 4.3 che le teste sono capacità usate in modo diseguale: allora si fanno condividere chiavi e valori fra gruppi di teste, mantenendo query separate. Si chiama **attenzione a query raggruppate** (*grouped-query attention*); il caso estremo, una sola coppia chiave-valore per tutte le teste, è l'**attenzione multi-query**. Nel laboratorio porterete le teste chiave-valore da 8 a 32, come se ogni testa avesse le sue: la cache quadruplica, e a 200.000 token supera i 97 GiB.

### La tabella quadratica

La tabella n × n non va necessariamente conservata tutta in memoria: tecniche come FlashAttention (Dao e altri, 2022) la calcolano a pezzi, senza mai scriverla per intero, e rendono l'attenzione molto più veloce. Ma il numero di confronti resta n²: si risparmia sul modo di fare i conti, non sui conti. Per abbassare davvero la crescita quadratica bisogna cambiare il meccanismo, per esempio facendo guardare a ogni token solo una parte del passato. È una delle direzioni di ricerca del livello 3.

### Lungo non vuol dire ben usato

Una finestra di centinaia di migliaia di token non garantisce che il modello usi bene tutto ciò che contiene. Uno studio molto citato (Liu e altri, 2023) ha mostrato che, in compiti in cui l'informazione utile sta in un punto di un contesto lungo, molti modelli la usano meglio quando sta all'inizio o alla fine che quando sta nel mezzo: il fenomeno detto *lost in the middle*. Ve ne occuperete nel modulo 8. Per ora tenete il collegamento con la lezione 4.2: la softmax ha un bilancio fisso, e in un contesto affollato ogni informazione deve contendersi l'attenzione con tutte le altre.

### Nel vostro lavoro: perché si lavora per unità

Il vostro protocollo dà al modello una coppia di facciate per volta: il documento [PARAMETRI](REPO:docs/PARAMETRI.md) conta l'ampiezza della finestra di misura in facciate. Ora potete leggere questa scelta con i conti della lezione.

Il testo da trascrivere è la parte piccola del contesto. Le passate del livello B sull'unità cc. 3v-4r contano 216 parole. Il Prompt A, nel repository, conta 1.389 parole, il profilo del testimone 1.826 (li conterete voi nel laboratorio). Le istruzioni pesano molto più del testo, e si ripetono a ogni unità: per questo strumenti come la memorizzazione del prompt (*prompt caching*, modulo 8), che riusano l'elaborazione di un prefisso identico, sono pensati proprio per casi come il vostro.

Un contesto più lungo, poi, non è solo più caro: cambia le probabilità di ogni token. PARAMETRI registra che la sessione cieca regolarizza verso la lingua standard, mentre la sessione primaria a contesto esteso, che ha in memoria il protocollo, le norme emergenti e le unità precedenti, regolarizza verso l'idioletto del testimone: «il contesto non elimina il meccanismo, ne cambia il verso». Con le lezioni 4.3 e 4.5 avete i due ingredienti per capirlo: la copia dal contesto e la conoscenza nei pesi, con pesi relativi che cambiano secondo ciò che il contesto contiene.

E il prezzo delle unità corte è il confine. Il profilo del testimone lo dice in modo esplicito: «l'ultima frase di ogni unità va riletta alla giunzione con la successiva». Il modello non vede ciò che non gli date, e nella KV cache di un'unità non c'è la carta successiva.

### Verifica

<details><summary>Perché il tempo prima della prima parola dipende soprattutto dalla lunghezza del contesto?</summary>

Perché prima di generare il modello deve leggere tutto il contesto nella fase di riempimento, calcolando chiavi e valori di ogni posizione in ogni strato; solo dopo comincia la decodifica, un token alla volta.
</details>

<details><summary>Che cosa fa l'attenzione a query raggruppate, e perché riduce la memoria?</summary>

Fa condividere le stesse chiavi e gli stessi valori a gruppi di teste, che mantengono query proprie. La cache conserva chiavi e valori solo per i gruppi, non per ogni testa: con 8 gruppi invece di 32 teste, un quarto della memoria.
</details>

<details><summary>FlashAttention elimina il costo quadratico dell'attenzione?</summary>

No. Evita di conservare in memoria l'intera tabella e rende il calcolo più veloce, ma il numero di confronti resta proporzionale a n².
</details>

## Livello 3 · Esperto

### Addestramento in una riga

Per una sequenza di token x₁, …, xₙ, la perdita di un modello generativo è l'entropia incrociata media (modulo 5):

L = −(1/n) Σₜ log p(xₜ | x₁, …, xₜ₋₁)

Con la maschera M (0 dove j ≤ i, −∞ dove j > i) tutte le probabilità condizionate si ottengono con un solo passaggio in avanti sulla sequenza intera. Durante l'addestramento all'ingresso si dà sempre il testo vero, non quello generato dal modello (*teacher forcing*): un'asimmetria con la generazione, in cui il modello si nutre dei propri token, e un errore iniziale può propagarsi.

### Il costo della generazione

Con la cache, il passo t della decodifica costa, per ogni strato, circa O(t · d) per l'attenzione (una query contro t chiavi) più O(d²) per le proiezioni e la MLP. Generare m token dopo un contesto di n costa quindi un termine proporzionale a m · n nell'attenzione e uno proporzionale a m · d² nel resto. Senza cache, il passo t ricalcolerebbe anche le proiezioni di tutte le t posizioni. La memoria della cache, per una richiesta, è 2 · L · h_kv · d_testa · n · b byte, con L strati, h_kv teste chiave-valore e b byte per numero; si moltiplica per il numero di richieste servite insieme. Per gestirla senza sprechi, sistemi come vLLM la dividono in pagine di dimensione fissa (*PagedAttention*, Kwon e altri, 2023).

### Ridurre la cache

- **Multi-query attention** (Shazeer, 2019): una sola coppia chiave-valore condivisa da tutte le teste.
- **Grouped-query attention** (Ainslie e altri, 2023): h_kv gruppi, con 1 < h_kv < h; gli autori mostrano anche come convertire un modello multi-testa in uno a gruppi con un addestramento aggiuntivo limitato.
- **Quantizzazione della cache**: conservare chiavi e valori con meno byte per numero, al prezzo di una piccola perdita di precisione (modulo 11 per la quantizzazione in generale).

### Abbassare il quadrato, accelerare la fila

Per ridurre il termine n² si sono proposte attenzioni **sparse**, in cui ogni token guarda solo alcune posizioni (Child e altri, 2019), attenzioni a **finestra locale** con pochi token globali (Beltagy e altri, 2020, Longformer), attenzioni **lineari**, e i modelli a spazio di stati citati nella lezione 4.1, che tornano a un riassunto di misura fissa. Per accelerare la decodifica, la **decodifica speculativa** (Leviathan e altri, 2023; Chen e altri, 2023) fa proporre più token a un modello piccolo e li fa verificare in parallelo dal modello grande, ottenendo la stessa distribuzione d'uscita con meno passaggi in fila. Quali di queste tecniche usino i modelli commerciali, in genere, non è dichiarato.

### Letture del livello 3

- Devlin e altri, *BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding*, 2018: per il confronto con i modelli solo decodificatore.
- Shazeer, *Fast Transformer Decoding: One Write-Head is All You Need*, 2019.
- Ainslie e altri, *GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints*, 2023.
- Dao e altri, *FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness*, 2022.
- Liu e altri, *Lost in the Middle: How Language Models Use Long Contexts*, 2023.

## Percorso di studio guidato

Seguite quest'ordine. Il tempo è indicativo.

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Andrej Karpathy, *Let's build GPT: from scratch, in code, spelled out* (YouTube, 2023), la parte sulla generazione | 30 min | il ciclo che aggiunge un token alla volta al contesto | dove, nel suo codice, si vede che il contesto viene troncato alla lunghezza massima? |
| 2 | [Jay Alammar, *The Illustrated GPT-2*](https://jalammar.github.io/illustrated-gpt2/) | 45 min | la maschera nell'auto-attenzione e il riuso di chiavi e valori | che cosa dice dei token già elaborati quando ne arriva uno nuovo? |
| 3 | Shazeer, 2019, introduzione | 30 min | perché la decodifica è limitata dalla memoria più che dal calcolo | come si collega al nostro conto di 128 KiB per token? |
| 4 | Liu e altri, 2023, figure principali | 40 min | la curva a U dell'accuratezza secondo la posizione dell'informazione | che cosa ne segue per l'ordine in cui mettete istruzioni, profilo e immagine? |
| 5 | Dao e altri, 2022, introduzione | 30 min | la distinzione fra numero di operazioni e accessi alla memoria | perché un algoritmo con le stesse operazioni può essere molto più veloce? |

## Percorsi trasversali che passano da qui

- **Dal manoscritto al modello** (moduli 3 → 4 → 6): dal vettore contestualizzato alla parola scritta; il modulo 6 riprende dal punto in cui ci fermiamo, la scelta del token.
- **Costruire un agente per la trascrizione** (moduli 4 → 7 → 8 → 9): qui si capisce perché il contesto è l'unica memoria del modello, il presupposto di tutto il lavoro sugli agenti.
- **L'AI in un progetto di ricerca** (moduli 4 → 5 → 11 → 12): il costo di un contesto lungo, in calcolo e in memoria, è la base dei prezzi a token e delle scelte di progetto come il lavoro per unità.

## Laboratorio 4.6 · Il copista che scrive

**Che cosa vi serve**: Python 3 e una copia locale del repository del protocollo. **Tempo**: 50 minuti.

### Passo 1. Eseguite il programma

Copiate il programma in un file `generazione.py` ed eseguitelo con `python3 generazione.py`.

```python
# Generazione autoregressiva con il "modello" a testa di induzione della
# lezione 4.3, in due versioni: senza KV cache (ricalcola tutto a ogni passo)
# e con KV cache (calcola solo la posizione nuova). Contiamo il lavoro.
# Le tabelle sono scritte a mano: il meccanismo è quello vero, il modello no.
import math

prompt = "il 3(z)o Vin cenzo et il 4(t)o Stefano . li tre primi entrarono . il 3(z)o"
NUOVI = 8           # quanti token generare
NETTEZZA = 10.0

def softmax(v):
    m = max(v); e = [math.exp(x - m) for x in v]; s = sum(e)
    return [x / s for x in e]

def annota(seq, i):
    # strato 1 per la posizione i: la chiave dello strato 2 è "il token prima di me"
    return seq[i - 1] if i > 0 else None

def prossimo(seq, chiavi):
    # strato 2 per l'ultima posizione: guarda le posizioni il cui token
    # precedente è uguale al token attuale e ne copia il token
    i = len(seq) - 1
    punteggi = [NETTEZZA if chiavi[j] == seq[i] else 0.0 for j in range(i + 1)]
    pesi = softmax(punteggi)
    voto = {}
    for j, p in enumerate(pesi):
        voto[seq[j]] = voto.get(seq[j], 0.0) + p
    return max(voto, key=voto.get), len(punteggi)

def genera(usa_cache):
    seq = prompt.split()
    calcolate, confronti, cache = 0, 0, []
    for _ in range(NUOVI):
        if usa_cache:
            for i in range(len(cache), len(seq)):     # solo le posizioni nuove
                cache.append(annota(seq, i)); calcolate += 1
            chiavi = cache
        else:
            chiavi = [annota(seq, i) for i in range(len(seq))]   # tutto da capo
            calcolate += len(seq)
        tok, n = prossimo(seq, chiavi)
        confronti += n
        seq.append(tok)                               # il token entra nel contesto
    return seq, calcolate, confronti

for usa_cache in (False, True):
    seq, calcolate, confronti = genera(usa_cache)
    print("con KV cache   " if usa_cache else "senza KV cache ",
          f"chiavi calcolate: {calcolate:3d}  confronti query-chiave: {confronti}")
print("testo generato:", " ".join(seq[len(prompt.split()):]))

# Memoria della KV cache per una configurazione IPOTETICA:
# 32 strati, 8 teste chiave/valore, 128 numeri per testa, 2 byte per numero.
strati, teste_kv, d_testa, byte = 32, 8, 128, 2
per_token = 2 * strati * teste_kv * d_testa * byte     # 2 = una chiave e un valore
print(f"\nKV cache, configurazione ipotetica: {per_token // 1024} KiB per token")
for n in (2_000, 8_000, 32_000, 200_000):
    print(f"  {n:>7,d} token: cache {n * per_token / 2**30:6.2f} GiB,"
          f" tabella dei punteggi {n * n:>15,d} caselle per testa e strato")
```

Dovete ottenere esattamente questo:

```
senza KV cache  chiavi calcolate: 156  confronti query-chiave: 156
con KV cache    chiavi calcolate:  23  confronti query-chiave: 156
testo generato: Vin cenzo et il 3(z)o Vin cenzo et

KV cache, configurazione ipotetica: 128 KiB per token
    2,000 token: cache   0.24 GiB, tabella dei punteggi       4,000,000 caselle per testa e strato
    8,000 token: cache   0.98 GiB, tabella dei punteggi      64,000,000 caselle per testa e strato
   32,000 token: cache   3.91 GiB, tabella dei punteggi   1,024,000,000 caselle per testa e strato
  200,000 token: cache  24.41 GiB, tabella dei punteggi  40,000,000,000 caselle per testa e strato
```

Domanda: il contesto iniziale ha 16 token e se ne generano 8. Da dove vengono 156 e 23?

<details><summary>Risposta</summary>

Senza cache, a ogni passo si ricalcolano le chiavi di tutte le posizioni presenti: 16 + 17 + … + 23 = 156. Con la cache si calcola ogni posizione una volta sola: le 16 iniziali e le 7 generate prima dell'ultimo passo, 23. I confronti sono 156 in entrambi i casi, perché a ogni passo la query nuova guarda tutte le posizioni.
</details>

### Passo 2. Generare più a lungo

Cambiate `NUOVI = 8` in `NUOVI = 16`. Le prime righe devono diventare `chiavi calcolate: 376` senza cache e `chiavi calcolate:  31` con la cache, con `confronti query-chiave: 376` in entrambe, e il testo generato `Vin cenzo et il 3(z)o Vin cenzo et il 3(z)o Vin cenzo et il 3(z)o Vin`. Domanda: raddoppiando i token generati, come crescono le due colonne?

<details><summary>Risposta</summary>

Con la cache le chiavi calcolate crescono quanto i token (da 23 a 31: otto in più). Senza cache crescono molto di più (da 156 a 376), perché ogni passo ricalcola tutto il passato, che si allunga. I confronti crescono come senza cache: è il costo che la cache non elimina.
</details>

### Passo 3. Senza condivisione fra teste

Rimettete `NUOVI = 8`. Nella riga della configurazione ipotetica cambiate `teste_kv` da 8 a 32: `strati, teste_kv, d_testa, byte = 32, 32, 128, 2`. Dovete ottenere `512 KiB per token`, e per 200.000 token `cache  97.66 GiB`. Domanda: che cosa rappresenta questa modifica?

<details><summary>Risposta</summary>

Un modello in cui ognuna delle 32 teste ha chiavi e valori propri, cioè l'attenzione a più teste classica. Con 8 gruppi condivisi, come nella configurazione di partenza, la cache è un quarto. È la ragione pratica dell'attenzione a query raggruppate: a parità di contesto, servire più conversazioni con la stessa memoria.
</details>

### Passo 4. Quanto pesa il vostro contesto

Dalla cartella del repository del protocollo eseguite:

```
wc -w prompts/prompt-A-diplomatica.md profili/BCP-2-Qq-A-31.md
```

Nella versione del repository su cui è scritta questa lezione dovete ottenere 1389 parole per il Prompt A e 1826 per il profilo, 3215 in tutto. Ora fate un'ipotesi dichiarata, per esempio due token per parola, e confrontate con le 216 parole di un'unità del livello B. Domanda: che frazione del contesto testuale è il testo da trascrivere? E se metteste nello stesso contesto cinque unità invece di una, di quanto crescerebbe la tabella dell'attenzione?

<details><summary>Risposta</summary>

Con l'ipotesi di due token per parola, istruzioni e profilo sono circa 6.400 token, l'unità circa 430: il testo è intorno al 6% del contesto testuale, a cui si aggiungono i token dell'immagine. Con cinque unità il testo diventerebbe circa 2.200 token e il contesto testuale circa 8.600 invece di 6.900: la tabella crescerebbe di (8.600 / 6.900)², circa una volta e mezza. Il rapporto token per parola va verificato con il contatore di token del fornitore che usate: per le grafie antiche, come avete visto nel modulo 3, può essere più alto.
</details>

### Passo 5. Il ciclo

Tornate al testo generato del passo 1: «Vin cenzo et il 3(z)o Vin cenzo et». Senza modificare il programma, rispondete: in quale punto esatto il copista «sceglie» di tornare indietro, e che cosa avrebbe dovuto esserci nel contesto perché scrivesse invece `il 4(t)o Stefano`?

<details><summary>Che cosa osservare</summary>

Dopo `et`, il copista trova un solo precedente, `et il`, e scrive `il`. Dopo `il`, trova `il 3(z)o` due volte (all'inizio e alla fine del prompt) e `il 4(t)o` una sola: vince `3(z)o`, e da lì la sequenza si ripete. Perché scrivesse `il 4(t)o` servirebbe un segnale che la copia da sola non ha, per esempio la consapevolezza che il terzo fratello è già stato nominato. Nel modello vero quel segnale può venire da altre teste e dagli strati MLP; nel copista non c'è. È il rischio di ogni meccanismo che copia dal contesto, e la ragione per cui, nel vostro protocollo, ciò che il modello ha già scritto nella pagina pesa sulla riga successiva.
</details>
