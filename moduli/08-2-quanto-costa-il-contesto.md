# Lezione 8.2 · Quanto costa il contesto

**Parte**: Modulo 8 · Contesto e memoria · lezione 2 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, un'ora · laboratorio, un'ora
**Percorsi**: P3, P5, P6

## Dove eravamo rimasti

Nella lezione 8.1 abbiamo stabilito il principio: il modello non ricorda, rilegge. A ogni chiamata il programma gli rispedisce tutto, istruzioni, documenti, storia, e il modello elabora tutto da capo. Abbiamo usato l'immagine dello studioso che perde la memoria ogni volta che si alza dal tavolo, e ritrova il lavoro solo grazie alle carte che ci sono sopra.

Oggi ci chiediamo: quanto costa rimettere tutte quelle carte sul tavolo, ogni volta? La risposta è: più di quanto sembri, e in modi diversi. E capire *come* cresce il costo ci darà le prime due tecniche di gestione del modulo: la compattazione e il prompt caching.

## Livello 1 · Essenziale

### Tre modi di pagare

Il contesto si paga in tre valute diverse.

**Denaro e tempo.** Le API dei fornitori fanno pagare ogni token: quelli che mandate (in ingresso) e quelli che il modello genera (in uscita). E i token in ingresso si pagano **a ogni chiamata**. Se il vostro Prompt B è lungo qualche migliaio di token e fate cento chiamate, pagate il Prompt B cento volte. Lo stesso per il tempo: prima di scrivere la prima parola della risposta, il modello deve elaborare tutto il contesto, e un contesto lungo vuol dire un'attesa più lunga.

**Calcolo e memoria.** Lo avete visto nella lezione 4.2: l'attenzione fa guardare a ogni token tutti i token precedenti. Più il contesto è lungo, più confronti, più memoria nei calcolatori del fornitore. Questo costo voi non lo vedete direttamente, ma è la ragione per cui la finestra ha un limite e per cui i contesti lunghi costano di più.

**Qualità.** Più testo c'è sul tavolo, più è difficile trovare e usare quello che serve. È il costo meno ovvio e, per voi, il più importante. Gli dedichiamo tutta la lezione 8.3.

Oggi ci concentriamo sulle prime due valute, e soprattutto su un fenomeno che chi comincia a usare agenti scopre di solito con sorpresa, guardando la fattura.

### L'agente che rilegge tutto

Riprendete il ciclo del modulo 7. L'agente riceve il compito, fa un'azione, il risultato entra nel contesto, l'agente viene richiamato. Ogni passo **aggiunge** qualcosa al contesto: la richiesta dello strumento e il suo risultato. E ogni chiamata **rilegge** tutto quello che c'è.

Facciamo un esempio con numeri tondi. Un agente parte con un contesto di 20.000 token: istruzioni, descrizione degli strumenti, Prompt B, profilo. A ogni passo aggiunge in media 2.000 token: legge un file, confronta due passate, scrive una riga di log. Fa 30 passi.

Quanto è lungo il contesto alla fine? 20.000 più 29 volte 2.000, cioè 78.000 token. Non è molto: sta comodamente in una finestra moderna.

Ma quanti token ha *letto* il modello in tutto? Alla prima chiamata 20.000. Alla seconda 22.000. Alla terza 24.000. E così via fino a 78.000. Sommate tutto: **1.470.000 token**. Quasi venti volte il contesto finale.

Fermatevi su questo numero, perché è il cuore della lezione. Il contesto finale cresce in modo **lineare** con i passi: due passi in più, quattromila token in più. Ma il totale letto cresce con il **quadrato** dei passi, perché ogni passo rilegge tutti i precedenti. Raddoppiate i passi, da 30 a 60, e il totale non raddoppia: più che triplica, arriva a 4.740.000 token. Lo verificate nel laboratorio.

### Un'analogia d'archivio

Immaginate di lavorare con un collaboratore molto diligente ma senza memoria, a cui spedite le domande per posta. Ogni volta che gli scrivete, dovete allegare la fotocopia dell'intero fascicolo: tutte le lettere precedenti, tutti i documenti. Alla trentesima lettera il fascicolo è spesso, e voi avete fotocopiato le prime pagine trenta volte.

Che cosa fareste, in pratica? Due cose, probabilmente.

La prima: invece di fotocopiare tutte le lettere precedenti, ogni tanto scrivereste un **riassunto** («fin qui abbiamo deciso questo e quest'altro») e spedireste quello al posto delle lettere vecchie. È la **compattazione**.

La seconda: per le pagine che non cambiano mai, le norme, il regolamento, vi mettereste d'accordo con il collaboratore perché ne tenga una copia sulla sua scrivania, e voi gli diciate solo «come al solito, più questo». È il **prompt caching**.

### Il prompt caching, in parole semplici

Torniamo un momento alla lezione 8.1. Una conversazione è una serie di chiamate in cui ogni contesto contiene il precedente come inizio. Le prime migliaia di token, le istruzioni e i documenti fissi, sono **identiche** da una chiamata all'altra.

Il fornitore può approfittarne. Quando il modello elabora un testo, produce dei risultati intermedi (li vediamo al livello 3). Se l'inizio del contesto è identico a quello di una chiamata recente, il fornitore può conservare quei risultati intermedi e non rifare il lavoro. Si chiama **prompt caching**, «memorizzazione del prompt», e i fornitori che lo offrono fanno pagare la parte già in memoria molto meno del prezzo normale, e la elaborano molto più in fretta.

C'è però una condizione, ed è rigida: funziona solo per la parte **iniziale** del contesto, e solo finché è **identica**, carattere per carattere. Se cambiate una sola lettera all'inizio, tutto quello che segue va rielaborato da capo.

### La regola pratica che ne viene

Ne segue una regola di progettazione semplicissima, che vale per ogni contesto che costruirete:

> **Prima ciò che non cambia, poi ciò che cambia.**

In testa le istruzioni stabili, il Prompt B, la *Nota al testo*, il profilo del testimone. Dopo, ciò che cambia a ogni chiamata: l'unità corrente, il segmento da normalizzare, la domanda.

Sembra ovvio, ed è facilissimo sbagliarlo. Basta un'intestazione con la data della sessione in cima al prompt, o un «Unità corrente: cc. 5v-6r» messo prima delle istruzioni, e la memorizzazione non serve più a niente. Nel laboratorio misurate la differenza: con la parte variabile in testa, del contesto della chiamata successiva si può riutilizzare l'1%; con la parte fissa in testa, quasi tutto.

E notate una cosa bella: la stessa regola, per ragioni completamente diverse, la ritroveremo nella lezione 8.3, a proposito della qualità. Le istruzioni essenziali stanno bene all'inizio anche perché il modello le usa meglio lì.

### Verifica

<details><summary>Un agente fa 30 passi e il suo contesto finale è di 78.000 token. Ha letto 78.000 token in tutto?</summary>

No, molti di più: a ogni passo rilegge tutto il contesto accumulato fino a quel momento. Con 20.000 token iniziali e 2.000 aggiunti per passo, il totale letto è di 1.470.000 token.
</details>

<details><summary>Perché raddoppiare i passi più che triplica il totale dei token letti?</summary>

Perché la somma contiene un termine che cresce con il quadrato del numero di passi: ogni passo rilegge tutti i contributi dei passi precedenti. Il contesto finale cresce in modo lineare, il totale letto in modo quadratico.
</details>

<details><summary>Avete un prompt che comincia con «Sessione del 12 dicembre, unità cc. 5v-6r», seguito dal Prompt B e dal profilo. Che cosa cambiereste, e perché?</summary>

Sposterei la riga con la data e l'unità alla fine, dopo il Prompt B e il profilo. Il prompt caching riutilizza solo la parte iniziale identica del contesto: con una riga variabile in testa, ogni chiamata ricomincia da capo.
</details>

### Riepilogo in cinque righe

1. Il contesto si paga in denaro e tempo, in calcolo e memoria, in qualità.
2. Un agente rilegge tutto il contesto a ogni passo: il totale letto cresce con il quadrato dei passi.
3. La compattazione sostituisce ogni tanto la storia con un riassunto e riporta la crescita quasi in linea.
4. Il prompt caching rende economica la parte iniziale identica del contesto.
5. Regola di progetto: prima ciò che non cambia, poi ciò che cambia.

## Livello 2 · Approfondito

### La somma, scritta per intero

Chiamiamo c₀ i token iniziali, a i token aggiunti a ogni passo, n il numero di passi. Al passo k (contando da zero) il contesto è lungo c₀ + k·a. Il totale letto è la somma di tutti questi contesti:

T = c₀ + (c₀ + a) + (c₀ + 2a) + … + (c₀ + (n − 1)·a) = n·c₀ + a · n(n − 1)/2

Il primo pezzo, n·c₀, è il costo di rileggere sempre le istruzioni: cresce in linea con i passi. Il secondo, a · n(n − 1)/2, è il costo di rileggere la storia: cresce con il quadrato. Con i nostri numeri: 30 · 20.000 = 600.000 per le istruzioni, 2.000 · 30 · 29 / 2 = 870.000 per la storia. Già a trenta passi la storia pesa più delle istruzioni.

Questa scomposizione è utile perché dice quale tecnica attacca quale termine. Il prompt caching rende economico il **primo** termine: le istruzioni si pagano piene una volta e poi a tariffa ridotta. La compattazione attacca il **secondo**: ogni tanto la storia accumulata viene sostituita da un riassunto, e la crescita quadratica si interrompe.

### Le due tecniche a confronto

Il programma del laboratorio confronta le tre situazioni con i nostri numeri:

| | token letti | rispetto al caso base |
|---|---|---|
| nessuna gestione | 1.470.000 | 100% |
| compattazione ogni 10 passi a un riassunto di 3.000 token | 930.000 | 63% |
| prefisso in memoria, sconto ipotetico al 10% | 948.000 token pieni | 64% |

Il «10%» è un'ipotesi per l'esercizio: nella documentazione di Anthropic, al momento in cui scriviamo, la lettura di un prefisso già memorizzato costa di norma un decimo del prezzo normale dei token in ingresso (per alcuni modelli recenti anche meno), e la prima scrittura in memoria costa un po' di più del prezzo normale. Altri fornitori hanno regole diverse, e le tariffe cambiano: controllate sempre la pagina dei prezzi.

Notate che le due tecniche hanno effetti simili su un agente di trenta passi, ma si comportano in modo molto diverso se i passi aumentano. Con 60 passi la compattazione porta il totale al 40% del caso base, il caching solo al 78%: il caching non tocca il termine quadratico. Le due tecniche non sono alternative, si sommano.

### I dettagli del caching che contano in pratica

Tre dettagli, che in genere si scoprono a proprie spese.

**La memoria dura poco.** Il prefisso memorizzato resta disponibile per un tempo breve, nella documentazione di Anthropic dell'ordine di qualche minuto, rinnovato a ogni uso (con un'opzione a pagamento per durate più lunghe). Se fate una passata, andate a pranzo e ne fate un'altra, la seconda ripaga tutto.

**Il prefisso è tutto ciò che precede.** Nelle API il contesto è composto, in quest'ordine, da strumenti, istruzioni di sistema e messaggi. Se cambiate la descrizione di uno strumento, anche le istruzioni che vengono dopo vanno rielaborate.

**Va chiesto.** In alcune API il caching è automatico, in altre bisogna segnare esplicitamente fin dove arriva la parte da memorizzare. Chi usa un'applicazione di chat di solito non lo controlla affatto; chi costruisce una pipeline sì.

### Nel vostro lavoro: la forma di una pipeline di confronto

Facciamo i conti per un caso vostro, con numeri plausibili ma inventati: una pipeline che confronta le passate di un'unità, con un contesto iniziale di 15.000 token (Prompt B, profilo, *Nota al testo*), 3.000 token aggiunti per passo (una passata letta, un confronto, una riga di log) e 12 passi. Il totale letto è 378.000 token. Compattando ogni 4 passi a un riassunto di 2.000 token si scende a 250.000, circa un terzo in meno. Con il caching del prefisso, a sconto ipotetico del 10%, si scende a 229.500 token pieni.

Ma la cosa più interessante non è il risparmio. È che il vostro protocollo ha già la forma giusta per il caching, senza averlo cercato. Il Prompt B, la *Nota al testo* e il profilo del testimone sono **stabili dentro un lotto**: il profilo, secondo la sua sezione «Come si aggiorna», cambia solo alla chiusura di ogni lotto. Ciò che cambia da una chiamata all'altra è soltanto il segmento di diplomatico. Basta metterlo alla fine.

E c'è un'eco più profonda. Il vostro protocollo distingue già ciò che è norma stabile (la *Nota al testo* 1.0, che non cambia fra le unità e per questo non azzera i contatori) da ciò che è materiale di lavoro (le passate, le unità). La stessa distinzione, che avete fatto per ragioni filologiche, è quella che rende un contesto economico.

### Verifica

<details><summary>Quale termine della somma attacca il prompt caching, e quale la compattazione?</summary>

Il caching rende economico n·c₀, cioè il costo di rileggere le istruzioni fisse. La compattazione interrompe a · n(n − 1)/2, cioè la crescita quadratica dovuta alla storia accumulata.
</details>

<details><summary>Con 60 passi, perché la compattazione batte il caching?</summary>

Perché con molti passi domina il termine quadratico della storia, che il caching non tocca. La compattazione lo spezza a intervalli regolari.
</details>

<details><summary>Fate una passata alle 10 e la successiva alle 14, con lo stesso prefisso. Il caching vi fa risparmiare sulla seconda?</summary>

In genere no: il prefisso memorizzato dura pochi minuti dall'ultimo uso. Dopo quattro ore va rielaborato e pagato per intero.
</details>

## Livello 3 · Esperto

### Il costo del calcolo dentro una chiamata

Una singola chiamata ha due fasi. Nella prima, detta di **riempimento** (*prefill*), il modello elabora tutti gli n token del contesto in parallelo. L'attenzione costruisce la tabella Q · Kᵀ della lezione 4.2, di n × n caselle, per ogni testa e ogni strato: il costo cresce come n²·d, con d la dimensione dei vettori. Nella seconda fase, la **generazione** (*decode*), il modello produce un token alla volta. Qui interviene la **KV cache**: le chiavi e i valori dei token già elaborati non cambiano, perché la maschera causale impedisce ai token vecchi di guardare quelli nuovi, e quindi si conservano. Ogni nuovo token calcola solo la propria query e la confronta con n chiavi già pronte: costo proporzionale a n·d per token.

Il prompt caching fra una chiamata e l'altra è esattamente questa stessa idea, estesa nel tempo: il fornitore conserva la KV cache del prefisso e la riusa alla chiamata successiva. È anche la ragione profonda per cui funziona solo sul prefisso. La chiave e il valore del token i dipendono, attraverso gli strati, da tutti i token che lo precedono: se cambiate il token 5, cambiano chiavi e valori di tutti i token dal 5 in poi. Ciò che sta prima resta valido, ciò che sta dopo no.

### Quanta memoria occupa un contesto

La KV cache ha un costo in memoria facile da calcolare. Per ogni token e ogni strato si conservano una chiave e un valore per ciascuna testa di chiavi e valori:

memoria per token = 2 × strati × teste_kv × dimensione_testa × byte per numero

Prendiamo dimensioni simili a quelle pubblicate per un modello aperto da 70 miliardi di parametri come Llama 2 70B: 80 strati, 8 teste di chiavi e valori, dimensione della testa 128, numeri a 16 bit (2 byte). Viene 2 × 80 × 8 × 128 × 2 = 327.680 byte, circa un terzo di megabyte **per token**. Un contesto di 100.000 token occupa circa 33 gigabyte solo di KV cache, per una sola conversazione.

Quell'«8 teste di chiavi e valori» è già un'ottimizzazione: il modello ha 64 teste di query, ma gruppi di query condividono la stessa chiave e lo stesso valore (*grouped-query attention*). Con una chiave e un valore per ognuna delle 64 teste la memoria sarebbe otto volte tanto. Buona parte della ricerca sui contesti lunghi degli ultimi anni consiste nel ridurre questo numero: condividere teste, comprimere chiavi e valori, scartare i token meno guardati.

### La compattazione come controllo della crescita

Torniamo alla somma. Se ogni m passi la storia viene sostituita da un riassunto di r token, il contesto non supera mai c₀ + r + (m − 1)·a, e il totale letto su n passi diventa, approssimativamente,

T ≈ n · (c₀ + r + a·(m − 1)/2)

cioè **lineare** in n. Il prezzo è nascosto in r: un riassunto troppo corto perde informazione, uno troppo lungo non fa risparmiare. E c'è un prezzo che la formula non vede: il riassunto lo scrive un modello, che può sbagliare, e un errore nel riassunto diventa un fatto acquisito per tutti i passi successivi. È il tema della lezione 8.5.

### Letture del livello 3

- Pope e altri, *Efficiently Scaling Transformer Inference*, 2022: le due fasi, riempimento e generazione, e il ruolo della KV cache.
- Ainslie e altri, *GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints*, 2023: la condivisione di chiavi e valori fra teste.
- [Documentazione Anthropic sul prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching): durata della memoria, prezzi, ordine dei blocchi.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | [Documentazione Anthropic sul prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) | 40 min | che cosa invalida la memoria, in che ordine sono considerati strumenti, sistema e messaggi | che cosa succede se modificate la descrizione di uno strumento? |
| 2 | La pagina dei prezzi del fornitore che usate | 15 min | prezzo dei token in ingresso, in uscita, in memoria | quanto costerebbe, ai prezzi di oggi, la pipeline del livello 2? |
| 3 | [Anthropic, *Effective context engineering for AI agents*](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), 2025, la parte sul contesto come risorsa finita | 20 min | l'idea di «budget» di attenzione | perché un contesto grande che entra nella finestra può essere comunque un problema? |
| 4 | Andrej Karpathy, *Let's build GPT: from scratch, in code, spelled out* (YouTube, 2023), la parte sulla generazione | 40 min | come il modello genera un token alla volta rileggendo il contesto | in quale punto del codice servirebbe una KV cache? |
| 5 | Pope e altri, 2022, sezioni introduttive | 60 min | la distinzione fra riempimento e generazione | perché il riempimento è più parallelizzabile della generazione? |

## Percorsi trasversali che passano da qui

- **Costruire un agente per la trascrizione** (moduli 4 → 7 → 8 → 9): un agente che rilegge tutto a ogni passo ha un costo quadratico; qui si impara a progettarlo perché non lo abbia.
- **La matematica minima** (moduli 1 → 4 → 8): la somma di una progressione aritmetica spiega una fattura, e la formula della KV cache spiega un limite tecnico.
- **L'AI in un progetto di ricerca** (moduli 8 → 11 → 12): il costo dei token è una voce di bilancio, e la forma del contesto la decide in larga parte.

## Laboratorio 8.2 · La fattura di un agente

**Che cosa vi serve**: Python 3; facoltativamente Claude Code. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Copiate il programma in `costo.py` ed eseguitelo.

```python
# Quanto costa un agente che rilegge il contesto a ogni passo.
# c0 = token iniziali (istruzioni, strumenti, documenti)
# a  = token aggiunti a ogni passo (richiesta + risultato dello strumento)
# n  = numero di passi (chiamate al modello)

def token_in_ingresso(c0, a, n, ogni=None, r=0):
    """Somma dei token letti dal modello in n chiamate.
    Se ogni=m, ogni m passi la storia accumulata è sostituita da un riassunto di r token."""
    totale, storia = 0, 0
    for k in range(n):
        if ogni and k > 0 and k % ogni == 0:
            storia = r                      # compattazione
        totale += c0 + storia               # il modello legge tutto, ogni volta
        storia += a
    return totale

c0, a, n = 20_000, 2_000, 30
base = token_in_ingresso(c0, a, n)
print(f"contesto finale: {c0 + (n - 1) * a} token; letti in tutto: {base} token")
print(f"formula chiusa n*c0 + a*n*(n-1)/2 = {n * c0 + a * n * (n - 1) // 2}")

OGNI, R = 10, 3_000        # compattazione: ogni quanti passi, e lunghezza del riassunto
comp = token_in_ingresso(c0, a, n, ogni=OGNI, r=R)
print(f"con compattazione ogni {OGNI} passi a {R} token: {comp} ({comp / base:.0%} del totale)")

# Prompt caching: il prefisso identico fra una chiamata e l'altra si paga meno.
# SCONTO è un'IPOTESI per l'esercizio: controllate la tariffa del vostro fornitore.
SCONTO = 0.10
def costo_relativo(c0, a, n, sconto):
    """Prezzo in 'token pieni': c0 pieno alla prima chiamata, scontato dopo."""
    return sum((c0 if k == 0 else c0 * sconto) + k * a for k in range(n))
cache = costo_relativo(c0, a, n, SCONTO)
print(f"con il prefisso in cache (sconto ipotetico {SCONTO:.0%}): {cache:.0f} token pieni "
      f"({cache / base:.0%})")

# Perché la parte fissa deve stare in testa: la cache vale per il prefisso comune.
def prefisso_comune(x, y):
    i = 0
    while i < min(len(x), len(y)) and x[i] == y[i]:
        i += 1
    return i

ISTRUZIONI = "Prompt B v2.3 ... (testo stabile della norma) " * 40
PROFILO = "Profilo del testimone BCP 2 Qq A 31 ... " * 25
def contesto(unita, ordine):
    variabile = f"Unità corrente: {unita}. "
    if ordine == "fisso in testa":
        return ISTRUZIONI + PROFILO + variabile
    return variabile + ISTRUZIONI + PROFILO

print()
for ordine in ["fisso in testa", "variabile in testa"]:
    c1, c2 = contesto("cc. 5v-6r", ordine), contesto("cc. 6v-7r", ordine)
    p = prefisso_comune(c1, c2)
    print(f"{ordine:<20} riutilizzabile {p:>5} caratteri su {len(c2)} ({p / len(c2):.0%})")
```

Dovete ottenere:

```
contesto finale: 78000 token; letti in tutto: 1470000 token
formula chiusa n*c0 + a*n*(n-1)/2 = 1470000
con compattazione ogni 10 passi a 3000 token: 930000 (63% del totale)
con il prefisso in cache (sconto ipotetico 10%): 948000 token pieni (64%)

fisso in testa       riutilizzabile  2860 caratteri su 2867 (100%)
variabile in testa   riutilizzabile    20 caratteri su 2867 (1%)
```

Domanda: nella riga «fisso in testa» il riutilizzo arrotondato è 100%, ma non sono riutilizzabili tutti i caratteri. Quali restano fuori?

<details><summary>Risposta</summary>

Gli ultimi sette: la parte variabile «Unità corrente: cc. 5v-6r. » e «… cc. 6v-7r. » coincide fino a «cc. », e diverge dall'unità in poi. Nella riga «variabile in testa» il prefisso comune si ferma allo stesso punto, ma lì quel punto è all'inizio, e tutto ciò che segue va rielaborato.
</details>

### Passo 2. Raddoppiate i passi

Cambiate `n` da 30 a 60. Le prime quattro righe devono diventare:

```
contesto finale: 138000 token; letti in tutto: 4740000 token
formula chiusa n*c0 + a*n*(n-1)/2 = 4740000
con compattazione ogni 10 passi a 3000 token: 1890000 (40% del totale)
con il prefisso in cache (sconto ipotetico 10%): 3678000 token pieni (78%)
```

Domanda: il contesto finale non è nemmeno raddoppiato, il totale letto è più che triplicato. E perché il caching, che a 30 passi valeva quanto la compattazione, ora vale molto meno?

<details><summary>Risposta</summary>

Il contesto finale cresce di a per passo; il totale letto contiene il termine a · n(n − 1)/2, che passa da 870.000 a 3.540.000. Il caching sconta solo la parte fissa c₀, che a 60 passi pesa poco rispetto alla storia; la compattazione spezza proprio la storia.
</details>

### Passo 3. I vostri numeri

Rimettete `n` a 30, poi impostate i parametri della pipeline del livello 2: `c0, a, n = 15_000, 3_000, 12` e `OGNI, R = 4, 2_000`. Dovete ottenere:

```
contesto finale: 48000 token; letti in tutto: 378000 token
formula chiusa n*c0 + a*n*(n-1)/2 = 378000
con compattazione ogni 4 passi a 2000 token: 250000 (66% del totale)
con il prefisso in cache (sconto ipotetico 10%): 229500 token pieni (61%)
```

Domanda: se il vostro riassunto, per non perdere le decisioni, dovesse essere lungo 8.000 token invece di 2.000, la compattazione converrebbe ancora?

<details><summary>Risposta</summary>

Provatelo: con `R = 8_000` la riga della compattazione diventa `con compattazione ogni 4 passi a 8000 token: 298000 (79% del totale)`. Il risparmio scende da un terzo a circa un quinto: al momento della compattazione la storia vale 12.000 token, e il riassunto, che se ne porta dietro 8.000 per tutti i passi seguenti, ne toglie pochi. È il compromesso del livello 3: un riassunto deve essere breve per far risparmiare e completo per non far perdere informazione. La lezione 8.5 mostra come ottenere entrambe le cose scegliendo *che cosa* riassumere.
</details>

### Passo 4. Un errore di impaginazione

Rimettete i parametri iniziali. Nella funzione `contesto`, cambiate la riga `return ISTRUZIONI + PROFILO + variabile` in `return ISTRUZIONI + variabile + PROFILO`: l'unità corrente finisce fra la norma e il profilo. Le ultime due righe devono diventare:

```
fisso in testa       riutilizzabile  1860 caratteri su 2867 (65%)
variabile in testa   riutilizzabile    20 caratteri su 2867 (1%)
```

Domanda: che cosa avete perso, e a quale situazione reale corrisponde?

<details><summary>Risposta</summary>

Si riutilizza solo la norma; il profilo, che viene dopo la parte variabile, va rielaborato a ogni chiamata anche se non è cambiato. Corrisponde a un prompt in cui si scrive «stiamo lavorando all'unità tale» subito dopo le istruzioni generali e prima dei materiali di riferimento: un ordine naturale per chi scrive, costoso per chi legge.
</details>

### Passo 5. Guardate un contesto vero

Se usate Claude Code, aprite una sessione nel repository del protocollo, chiedetegli di leggere il Prompt B e il profilo, e poi usate il comando che mostra l'occupazione della finestra di contesto (nelle versioni recenti `/context`; il comando `/usage`, di cui `/cost` è ora un alias, mostra invece la spesa della sessione). Se non usate Claude Code, fate lo stesso ragionamento su una chat: contate quanti documenti avete allegato e quante volte li avete «pagati».

<details><summary>Che cosa osservare</summary>

Vedrete che una parte non piccola della finestra è occupata prima ancora che voi scriviate: istruzioni di sistema, descrizioni degli strumenti, file di memoria. È il c₀ della formula. Poi, a ogni lettura di file, cresce la parte che corrisponde ad a. Chiedetevi quali di quei file servivano davvero al compito: è la domanda della lezione 8.6.
</details>
