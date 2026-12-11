# Lezione 7.3 · Il ciclo agentico: dieci righe che fanno un agente

**Parte**: Modulo 7 · Dal modello all'agente · lezione 3 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, 40 minuti · laboratorio, un'ora
**Percorsi**: P3

## Dove eravamo rimasti

Abbiamo ora due pezzi. Dalla lezione 7.1 sappiamo che il modello non esegue nulla: scrive una richiesta, l'harness la esegue e gli rimette il risultato nel contesto. Dalla lezione 7.2 sappiamo come si descrive uno strumento perché il modello lo usi bene: nome, descrizione, schema.

Ma finora abbiamo visto *una* chiamata. Il modello chiede, il programma esegue, il modello riprende. E poi? Un compito vero, come confrontare due passate di un'unità di A 31, richiede di leggere la prima, leggere la seconda, confrontarle, magari controllare il profilo, e solo alla fine rispondere. Oggi vediamo il meccanismo che tiene insieme tutti questi passi. È sorprendentemente piccolo: un ciclo di una decina di righe. Ma dentro quelle dieci righe c'è la differenza fra un modello e un agente.

## Livello 1 · Essenziale

### Il revisore con la lista

Pensate a come lavorate quando confrontate due passate. Non avete un piano scritto riga per riga. Avete un obiettivo («trovare dove le passate divergono») e procedete un passo alla volta. Leggete la prima passata. Leggete la seconda. Le mettete a fronte. Vedete che a c. 4r r. 10 una ha `segno` e l'altra `segne`. *Allora*, e solo allora, decidete di controllare il profilo. Se le passate fossero state identiche, non l'avreste fatto.

Ecco il punto: **il passo successivo dipende da quello che avete appena visto**. Non è scritto in anticipo. È scelto, ogni volta, guardando il risultato del passo precedente.

Un agente funziona esattamente così. Ripete tre gesti: guarda il contesto, sceglie un'azione, ne osserva il risultato. E ricomincia, finché decide di aver finito.

### Il ciclo, ridotto all'osso

Scritto come una ricetta, il ciclo è questo:

```
contesto ← [istruzioni, compito]
ripeti:
    azione ← modello(contesto)
    se azione è una risposta finale: fermati
    risultato ← esegui(azione)
    contesto ← contesto + azione + risultato
```

Leggiamolo una riga alla volta.

- **Prima riga.** All'inizio il contesto contiene solo le istruzioni (il «messaggio di sistema», che dice al modello chi è e quali strumenti ha) e il compito («confronta le passate K1 e K2 di c. 4r»).
- **«ripeti».** Da qui comincia il ciclo.
- **`azione ← modello(contesto)`.** Si chiama il modello con tutto il contesto. Il modello genera o una richiesta di strumento o una risposta finale. È il momento 2 della lezione 7.1.
- **«se è una risposta finale: fermati».** Se il modello ha risposto invece di chiedere, il ciclo finisce.
- **`risultato ← esegui(azione)`.** L'harness esegue lo strumento. Momento 3.
- **`contesto ← contesto + azione + risultato`.** Si aggiungono al contesto sia la richiesta sia il suo risultato. Momento 4. Poi si torna su.

Tutto qui. Cinque righe di sostanza. Tutto il resto che sentirete dire sugli agenti (pianificazione, memoria, sotto-agenti, riflessione) è costruito *sopra* questo ciclo, non al posto suo.

### Che cosa cambia rispetto a una catena fissa

Confrontate il ciclo con un altro modo di usare un modello, che probabilmente avete già usato senza chiamarlo così. Scrivete un programma che fa: primo, manda al modello la passata K1 e chiede di trascriverla; secondo, manda la K2; terzo, confronta le due con una funzione Python; quarto, scrive il risultato in un CSV. I passi sono quattro, sempre gli stessi, nello stesso ordine. Li avete decisi voi.

Questa si chiama **catena fissa**, o *workflow*. Il modello è un ingranaggio dentro un percorso che avete scritto voi.

Nell'agente, invece, **il percorso non è scritto in anticipo**. Il modello sceglie a ogni giro che cosa fare, guardando quello che ha davanti. Se le passate coincidono, si ferma dopo il confronto. Se divergono, può decidere di consultare il profilo. Se uno strumento restituisce un errore, può decidere di riprovare in un altro modo.

Questa è la fonte della forza degli agenti: si adattano. Ed è anche la fonte della loro debolezza: non sapete in anticipo che cosa faranno. Nella lezione 7.6 vedremo come scegliere fra le due architetture. Per ora tenete a mente la distinzione: **nella catena decidete voi il percorso; nell'agente lo decide il modello**.

### Il contesto cresce

Guardate l'ultima riga del ciclo: `contesto ← contesto + azione + risultato`. A ogni giro il contesto si allunga. Non si accorcia mai, a meno che qualcuno non intervenga apposta.

Nel laboratorio di oggi un piccolo agente confronta due passate di tre righe di c. 4r. Ecco come cresce il suo contesto:

| passo | che cosa fa | messaggi | caratteri |
|---|---|---|---|
| 1 | legge K1 | 3 | 256 |
| 2 | legge K2 | 5 | 454 |
| 3 | confronta | 7 | 846 |
| 4 | risponde | | |

Tre righe di testo, e il contesto ha già superato gli 800 caratteri. Ricordate che a ogni passo il modello rilegge *tutto*. Con un'unità vera di trentasei righe, nel laboratorio, si arriva a quasi 7.000 caratteri al terzo passo. Con un lotto di dieci unità, a qualcosa di enorme.

Ricordate anche la lezione 4.2: il costo dell'attenzione cresce con il quadrato della lunghezza. Un contesto che cresce a ogni passo rende ogni passo più lento e più caro del precedente. È il problema di cui si occupa tutto il modulo 8.

### Un dettaglio che rivela molto

C'è una cosa che il nostro piccolo agente fa e che vale la pena notare subito. Al passo 3 chiede lo strumento `confronta`, e come argomenti gli passa... il testo intero delle due passate, che aveva appena letto. Il contesto fa un salto: da 454 a 846 caratteri.

Perché? Perché lo strumento `confronta` è stato progettato per ricevere testi. Il modello, per usarlo, deve ricopiarli nella richiesta. E ricopiare costa: costa contesto, e costa tempo di generazione, perché ogni carattere degli argomenti è generato token per token. Nel laboratorio cambiamo lo strumento in modo che riceva solo i *nomi* delle passate (`K1`, `K2`) e le legga da sé. Con trentasei righe, il contesto al passo 3 scende da 6.882 a 3.455 caratteri. Stesso risultato, metà della spesa.

È la lezione 7.2 vista da un altro lato: la progettazione degli strumenti non decide solo se il modello sbaglia, decide anche quanto il ciclo costa.

### Verifica

<details><summary>Qual è la differenza essenziale fra un agente e una catena fissa?</summary>

Nella catena fissa la sequenza dei passi è scritta in anticipo da chi programma. Nell'agente il modello sceglie a ogni giro il passo successivo, in base a ciò che ha appena osservato.
</details>

<details><summary>Perché il contesto di un agente cresce a ogni passo?</summary>

Perché a ogni giro si aggiungono al contesto la richiesta del modello e il risultato dello strumento, e niente viene tolto, a meno di un intervento esplicito.
</details>

<details><summary>Perché passare a `confronta` i nomi delle passate invece dei testi riduce il costo?</summary>

Perché il modello non deve ricopiare i testi negli argomenti: gli argomenti sono generati token per token ed entrano nel contesto. Se lo strumento legge i testi da sé, la richiesta è brevissima.
</details>

### Riepilogo in cinque righe

1. Un agente ripete tre gesti: guarda il contesto, sceglie un'azione, osserva il risultato.
2. Il ciclo che lo realizza ha cinque righe di sostanza; tutto il resto è costruito sopra.
3. In una catena fissa il percorso lo decidete voi; in un agente lo decide il modello, passo per passo.
4. Il contesto cresce a ogni giro, e ogni giro rilegge tutto: i passi costano sempre di più.
5. Strumenti ben progettati riducono anche il costo del ciclo, non solo gli errori.

## Livello 2 · Approfondito

### Il ciclo, guardato in funzione

Il programma del laboratorio realizza il ciclo con un «modello» finto: una funzione scritta a mano che guarda quanti risultati di strumenti ci sono nel contesto e decide che cosa fare. Al posto della rete neurale c'è un `if`. Tutto il resto, strumenti, contesto, limite di passi, risposta finale, ha la forma di un agente vero.

Le due passate sono costruite per l'esercizio, ma riproducono errori reali di cc. 3v-4r. In K1 c'è `segno` per `segne` (l'errore che Gemini ha fatto stabilmente, due volte su due) e `messa` per `mesa`; in K2 le due forme sono giuste. Entrambe hanno `fù` alla riga 15, dove il testimone ha `fu`: è l'errore che tutte e quattro le passate dei due modelli hanno commesso sull'unità.

L'esecuzione:

```
passo 1: leggi_passata -> {"10": "diede segno della futura Santità", "15": "cose di de...
         contesto: 3 messaggi, 256 caratteri
passo 2: leggi_passata -> {"10": "diede segne della futura Santità", "15": "cose di de...
         contesto: 5 messaggi, 454 caratteri
passo 3: confronta     -> r. 10: segno / segne; r. 17: messa / mesa
         contesto: 7 messaggi, 846 caratteri
passo 4: RISPOSTA FINALE  Divergenze: r. 10: segno / segne; r. 17: messa / mesa. Decide l'editore sull'originale.
```

Due osservazioni, una tecnica e una filologica.

La tecnica: la risposta finale non sceglie fra `segno` e `segne`. Rimanda all'editore. Qui è scritto a mano; in un agente vero è un comportamento che va *ottenuto* con le istruzioni e poi *verificato*, perché un modello addestrato a essere utile tende a concludere scegliendo. Ci torneremo nella lezione 7.5.

La filologica, ed è la più importante: **la riga 15 non compare fra le divergenze**. Le due passate hanno entrambe `fù`, il confronto non vede niente, l'agente risponde con sicurezza. Eppure la riga 15 è sbagliata in entrambe. L'agente ha fatto benissimo il suo lavoro, e il suo lavoro non poteva trovare quell'errore. Le note editoriali di A 31 lo dicono così: «Nessun controllo di coerenza può intercettarli, perché l'errore è esattamente ciò su cui i modelli concordano». Un agente che confronta passate è un controllo di coerenza. Eredita esattamente questo limite.

### Quando uno strumento fallisce

Nel laboratorio facciamo chiedere al modello finto una passata `K3`, che non esiste. Lo strumento risponde con un errore chiaro («passate disponibili: K1, K2»). Ma il modello finto non legge le osservazioni: va avanti con il suo copione, chiede K2, poi chiede di confrontare il messaggio d'errore con K2. E il programma si blocca con un errore di Python (`JSONDecodeError`), perché `confronta` riceve un testo che non è una passata.

È un esito istruttivo, perché mostra due cose distinte.

La prima riguarda l'**harness**: un'eccezione dentro uno strumento non deve far crollare il ciclo. Si avvolge l'esecuzione in un blocco che cattura l'errore e lo trasforma in un'osservazione: «ERRORE nello strumento confronta: JSONDecodeError». Con questa modifica il ciclo arriva in fondo.

La seconda riguarda il **modello**: arrivato in fondo, il modello finto risponde «Divergenze: ERRORE nello strumento confronta: JSONDecodeError. Decide l'editore sull'originale». Ha impacchettato un errore in una risposta dall'aria compiuta. Un modello che non legge davvero le osservazioni, e il nostro per costruzione non le legge, produce questo. Un modello vero legge le osservazioni, ed è proprio quello che lo schema ReAct della prossima lezione rende esplicito.

### Nel vostro lavoro: le passate come sotto-agenti

Torniamo alle note editoriali: per le unità 1-4 le passate sono state eseguite «in contesti indipendenti (sub-agenti)». Adesso potete descrivere con precisione che cosa vuol dire. Un ciclo principale (l'orchestratore) lancia più cicli secondari, ognuno con un contesto vuoto e un solo compito: trascrivere l'unità con il Prompt A. Ogni ciclo secondario non vede gli altri, e restituisce all'orchestratore solo il risultato finale.

Perché contesti indipendenti? Per due ragioni, che ora potete apprezzare. La prima è metodologica: se la seconda passata vedesse la prima, la copierebbe, e il loop K perderebbe senso. La seconda è economica: il contesto dell'orchestratore non si riempie delle trascrizioni intermedie di ogni passata, ma solo dei risultati.

E notate che per le unità 5-6 le note registrano invece «passate in chat indipendenti»: stessa indipendenza dei contesti, ottenuta a mano invece che con un orchestratore. Il principio è identico; cambia solo chi fa girare il ciclo.

### Verifica

<details><summary>Perché l'agente del laboratorio non trova l'errore della riga 15?</summary>

Perché le due passate hanno lo stesso errore (`fù` per `fu`), e lo strumento `confronta` vede solo le differenze. Un errore condiviso non produce divergenza: è invisibile a qualunque controllo di coerenza.
</details>

<details><summary>Che cosa deve fare l'harness quando uno strumento solleva un'eccezione?</summary>

Catturarla e trasformarla in un'osservazione (un messaggio d'errore nel contesto), così che il ciclo non si interrompa e il modello possa reagire.
</details>

<details><summary>Perché le passate K del protocollo vanno eseguite in contesti indipendenti?</summary>

Perché una passata che vede la precedente tende a ripeterla, e la ripetizione non misurerebbe più la variabilità del modello. Inoltre l'orchestratore riceve solo i risultati, e il suo contesto resta piccolo.
</details>

## Livello 3 · Esperto

### Il ciclo come processo decisionale

Formalmente, il ciclo agentico è una versione semplice di un oggetto studiato da decenni: un **processo decisionale** in cui un agente, a ogni passo t, osserva uno stato, sceglie un'azione aₜ secondo una politica π, e riceve un'osservazione oₜ. Nel caso di un modello linguistico, lo «stato» che il modello vede è l'intero contesto cₜ = (istruzioni, compito, a₁, o₁, …, aₜ₋₁, oₜ₋₁), e la politica è la distribuzione del modello: aₜ ~ P(· | cₜ).

Due conseguenze tecniche seguono da questa scrittura.

La prima: **la politica è stocastica**. Se il modello campiona con temperatura maggiore di zero, due esecuzioni dello stesso agente sullo stesso compito possono prendere strade diverse, e la divergenza si amplifica: un'azione diversa al passo 2 produce un'osservazione diversa, che produce un contesto diverso al passo 3. È il non-determinismo che il vostro protocollo misura con il loop K (garanzia V7), ma moltiplicato per il numero di passi.

La seconda: **lo stato cresce linearmente con t**, e il costo di ogni chiamata cresce almeno linearmente con la lunghezza del contesto (quadraticamente nell'attenzione, linearmente con la KV cache e il prompt caching). Il costo totale di un'esecuzione di n passi cresce quindi più che linearmente con n. Se ogni passo aggiunge in media m token, il contesto al passo t è circa c₀ + t·m, e la somma dei token letti in n passi è circa n·c₀ + m·n²/2. Il termine in n² domina presto. Il laboratorio lo mostra in piccolo: la somma dei caratteri riletti nei quattro passi è 256 + 454 + 846 ≈ 1.550 per un compito che produce una riga di risposta.

### Parallelismo e sotto-agenti

Due varianti del ciclo base sono così comuni da meritare un nome.

**Chiamate parallele.** In un singolo passo il modello può chiedere più strumenti insieme (per esempio leggere K1 e K2 nello stesso turno). L'harness li esegue, anche in parallelo, e restituisce tutti i risultati in un solo messaggio. Il numero di passi scende, e con esso il termine quadratico.

**Sotto-agenti.** Un passo del ciclo principale consiste nel lanciare un altro ciclo, con un contesto suo. Il risultato del sotto-agente torna al principale come una sola osservazione, di solito un riassunto. È il modo principale per tenere piccolo il contesto del ciclo principale, ed è quello che le note di A 31 descrivono per le passate delle unità 1-4. Nel modulo 9 lo vedremo come architettura (orchestratore e lavoratori).

### Letture del livello 3

- [Anthropic, *Building effective agents*](https://www.anthropic.com/engineering/building-effective-agents), 2024: la distinzione fra *workflows* e *agents*, e i cinque schemi di workflow.
- Russell e Norvig, *Artificial Intelligence: A Modern Approach*, capitolo 2 («Intelligent Agents»): la definizione classica di agente come funzione da sequenze di percezioni ad azioni.
- [Lilian Weng, *LLM Powered Autonomous Agents*](https://lilianweng.github.io/posts/2023-06-23-agent/), 2023: lo schema pianificazione, memoria, strumenti.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Il programma del laboratorio, con i passi 2-5 eseguiti | 60 min | la riga dove il contesto cresce | dove mettereste un limite al numero di passi, e quale? |
| 2 | [Anthropic, *Building effective agents*](https://www.anthropic.com/engineering/building-effective-agents), sezioni «What are agents?» e «Agents» | 30 min | la figura del ciclo con l'ambiente | dove sta, nella figura, il vostro editore? |
| 3 | [Documentazione Anthropic sull'uso degli strumenti](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview), la parte sul ciclo e sulle chiamate parallele | 30 min | come si restituiscono più risultati nello stesso turno | perché i risultati paralleli vanno in un solo messaggio? |
| 4 | Russell e Norvig, capitolo 2, prime sezioni | 45 min | agente, ambiente, percezioni, azioni | il vostro agente di confronto delle passate è un «agente reattivo semplice» o ha uno stato interno? |
| 5 | Le note editoriali di A 31, sezione «Provenienza e versioni» | 15 min | sub-agenti e chat indipendenti | che cosa cambia, per la misura del loop K, fra le due modalità? |

## Percorsi trasversali che passano da qui

- **Costruire un agente per la trascrizione** (moduli 7 → 8 → 9): il ciclo è la struttura su cui si costruisce tutto il resto; la crescita del contesto vista qui è il problema da cui parte il modulo 8.

## Laboratorio 7.3 · Un agente in sessanta righe, e come rompere il ciclo

**Che cosa vi serve**: Python 3, nient'altro. **Tempo**: un'ora.

### Passo 1. Eseguite l'agente

Copiate il programma in `ciclo.py` ed eseguitelo.

```python
# Lezione 7.3 - Il ciclo agentico, con un "modello" finto.
# La struttura (strumenti, contesto che cresce, limite di passi, risposta finale) è
# quella di un agente vero; la decisione è scritta a mano al posto della rete neurale.
# Le due passate sono COSTRUITE per l'esercizio, sul modello di errori reali di cc. 3v-4r.
import json

PASSATE = {
    "K1": {10: "diede segno della futura Santità",
           15: "cose di deuotione, fù sempre diuotis",
           17: "dieci fù messa di suo Padre nel"},
    "K2": {10: "diede segne della futura Santità",
           15: "cose di deuotione, fù sempre diuotis",
           17: "dieci fù mesa di suo Padre nel"},
}

def leggi_passata(nome):
    if nome not in PASSATE:
        return f"ERRORE: passata {nome} inesistente. Passate disponibili: {', '.join(PASSATE)}"
    return json.dumps(PASSATE[nome], ensure_ascii=False)

def confronta(a, b):
    a, b = json.loads(a), json.loads(b)
    diff = []
    for riga in a:
        for x, y in zip(a[riga].split(), b[riga].split()):
            if x != y:
                diff.append(f"r. {riga}: {x} / {y}")
    return "; ".join(diff) if diff else "nessuna divergenza"

STRUMENTI = {"leggi_passata": leggi_passata, "confronta": confronta}

def modello_finto(contesto):
    """Guarda il contesto e restituisce una chiamata di strumento o una risposta finale."""
    risultati = [m["testo"] for m in contesto if m["ruolo"] == "strumento"]
    if len(risultati) == 0:
        return {"tipo": "tool_use", "nome": "leggi_passata", "input": {"nome": "K1"}}
    if len(risultati) == 1:
        return {"tipo": "tool_use", "nome": "leggi_passata", "input": {"nome": "K2"}}
    if len(risultati) == 2:
        return {"tipo": "tool_use", "nome": "confronta",
                "input": {"a": risultati[0], "b": risultati[1]}}
    return {"tipo": "fine", "testo": f"Divergenze: {risultati[2]}. Decide l'editore sull'originale."}

def esegui_agente(compito, max_passi=10):
    contesto = [{"ruolo": "utente", "testo": compito}]
    for passo in range(1, max_passi + 1):
        azione = modello_finto(contesto)
        if azione["tipo"] == "fine":
            print(f"passo {passo}: RISPOSTA FINALE  {azione['testo']}")
            return contesto
        esito = STRUMENTI[azione["nome"]](**azione["input"])
        contesto.append({"ruolo": "assistente", "testo": json.dumps(azione, ensure_ascii=False)})
        contesto.append({"ruolo": "strumento", "testo": esito})
        caratteri = sum(len(m["testo"]) for m in contesto)
        print(f"passo {passo}: {azione['nome']:13s} -> {esito[:60]}{'...' if len(esito) > 60 else ''}")
        print(f"         contesto: {len(contesto)} messaggi, {caratteri} caratteri")
    print(f"ARRESTO: raggiunto il limite di {max_passi} passi")
    return contesto

esegui_agente("Confronta le passate K1 e K2 di c. 4r, righe 10, 15 e 17.")
```

L'output deve essere quello riportato al livello 2. Individuate nel codice le cinque righe del ciclo della lezione. Domanda: dove sta il «modello», e che cosa lo distingue da un modello vero?

<details><summary>Risposta</summary>

Il modello è la funzione `modello_finto`. Decide in base al *numero* di risultati nel contesto, non al loro contenuto: non legge le osservazioni. Un modello vero genera la sua azione leggendo l'intero contesto, compreso il contenuto dei risultati.
</details>

### Passo 2. Chiedete una passata che non esiste

Nella prima `return` di `modello_finto` cambiate `"K1"` in `"K3"`. Eseguite. Le prime righe sono:

```
passo 1: leggi_passata -> ERRORE: passata K3 inesistente. Passate disponibili: K1, K2
         contesto: 3 messaggi, 186 caratteri
passo 2: leggi_passata -> {"10": "diede segne della futura Santità", "15": "cose di de...
         contesto: 5 messaggi, 384 caratteri
```

e poi il programma si interrompe con un `json.decoder.JSONDecodeError`. Domanda: chi ha sbagliato, il modello o l'harness?

<details><summary>Risposta</summary>

Tutti e due. Il modello ha ignorato un errore chiaro e ha passato a `confronta` un messaggio d'errore come se fosse una passata. L'harness non ha protetto il ciclo: un'eccezione dentro uno strumento ha fatto crollare tutto.
</details>

### Passo 3. Proteggete il ciclo

Sempre con `K3`, sostituite in `esegui_agente` la riga `esito = STRUMENTI[...]` con:

```python
        try:
            esito = STRUMENTI[azione["nome"]](**azione["input"])
        except Exception as e:                       # l'errore diventa un'osservazione
            esito = f"ERRORE nello strumento {azione['nome']}: {type(e).__name__}"
```

Eseguite. Ora il ciclo arriva in fondo:

```
passo 3: confronta     -> ERRORE nello strumento confronta: JSONDecodeError
         contesto: 7 messaggi, 702 caratteri
passo 4: RISPOSTA FINALE  Divergenze: ERRORE nello strumento confronta: JSONDecodeError. Decide l'editore sull'originale.
```

Domanda: il programma non si blocca più. Il risultato è migliore?

<details><summary>Risposta</summary>

Il ciclo è più robusto, ma la risposta è peggiore in un senso: ha l'aria di un risultato compiuto e contiene un errore. Proteggere l'harness è necessario ma non basta: serve un modello che legga le osservazioni e reagisca (lezione 7.4) e un controllo sulla risposta finale (lezione 7.5).
</details>

### Passo 4. Un'unità vera: trentasei righe

Riportate `K3` a `K1` e togliete il `try`. Subito prima di `def leggi_passata` aggiungete:

```python
for k in PASSATE:                      # Passo 4: 36 righe, come un'unità vera
    for r in range(1, 37):
        PASSATE[k].setdefault(r, "testo di prova lungo come una riga")
```

Eseguite. I contesti diventano:

```
         contesto: 3 messaggi, 1699 caratteri
         contesto: 5 messaggi, 3340 caratteri
         contesto: 7 messaggi, 6882 caratteri
```

Domanda: perché il terzo passo raddoppia il contesto?

<details><summary>Risposta</summary>

Perché `confronta` riceve come argomenti i testi interi delle due passate, che il modello deve ricopiare nella richiesta. Le passate entrano così nel contesto due volte: una come risultato della lettura, una come argomento del confronto.
</details>

### Passo 5. Riprogettate lo strumento

Tenendo le trentasei righe, fate in modo che `confronta` riceva i nomi delle passate. Sostituite le prime due righe della funzione con:

```python
def confronta(a, b):                  # Passo 5: riceve i NOMI delle passate
    a, b = PASSATE[a], PASSATE[b]
```

e in `modello_finto` sostituite `"input": {"a": risultati[0], "b": risultati[1]}}` con `"input": {"a": "K1", "b": "K2"}}`. Eseguite:

```
passo 1: leggi_passata -> {"10": "diede segno della futura Santità", "15": "cose di de...
         contesto: 3 messaggi, 1699 caratteri
passo 2: leggi_passata -> {"10": "diede segne della futura Santità", "15": "cose di de...
         contesto: 5 messaggi, 3340 caratteri
passo 3: confronta     -> r. 10: segno / segne; r. 17: messa / mesa
         contesto: 7 messaggi, 3455 caratteri
passo 4: RISPOSTA FINALE  Divergenze: r. 10: segno / segne; r. 17: messa / mesa. Decide l'editore sull'originale.
```

Domanda: con il nuovo `confronta`, i passi 1 e 2 servono ancora? Che cosa ne segue per la progettazione di un agente?

<details><summary>Risposta</summary>

Per questo compito no: `confronta` legge da sé le passate, e il modello potrebbe chiamarlo subito, con due passi in meno e un contesto di poche centinaia di caratteri. Ne segue che gli strumenti si progettano attorno ai compiti, non attorno alle operazioni elementari: uno strumento che fa il lavoro giusto in un passo vale più di tre strumenti generici che il modello deve combinare, e tiene i testi lunghi fuori dal contesto. Il modello vede le passate solo se deve davvero ragionarci sopra.
</details>
