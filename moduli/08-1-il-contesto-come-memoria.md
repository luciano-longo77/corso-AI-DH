# Lezione 8.1 · Il modello non ricorda: il contesto è tutta la sua memoria

**Parte**: Modulo 8 · Contesto e memoria · lezione 1 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, un'ora · laboratorio, un'ora
**Percorsi**: P2, P3

## Dove eravamo rimasti

Nel modulo 7 abbiamo costruito un agente. Ricordate lo schema: un modello, degli strumenti, un ciclo. A ogni giro il modello riceve il contesto, decide un'azione, il programma la esegue e rimette il risultato nel contesto. Poi si ricomincia.

C'era una frase, in quel modulo, che conviene riprendere adesso: tutto ciò che il modello sa del mondo esterno è ciò che i risultati degli strumenti hanno scritto nel contesto. Oggi la prendiamo sul serio fino in fondo. Non vale solo per il mondo esterno: vale per *tutto*. Per le istruzioni, per le decisioni che avete preso un'ora fa, per la riga di c. 4r che avete già validato. Se non è nel contesto, per il modello non esiste.

È il punto di partenza di tutto il modulo. Nelle prossime cinque lezioni vedremo quanto costa il contesto (8.2), come si degrada quando diventa lungo (8.3), come sposta le attese del modello (8.4), e come lo si gestisce (8.5 e 8.6). Ma prima bisogna capire bene che cosa è.

## Livello 1 · Essenziale

### Una domanda che sembra banale

Fate questo esperimento mentale. Siete in chat con un modello e state validando l'unità cc. 3v-4r di A 31. A un certo punto scrivete: «a c. 4r r. 10 si legge `segne`, forma del testimone, non `segno`». Il modello risponde «ricevuto». Andate avanti per venti righe. Poi chiedete: «come avevamo deciso di scrivere c. 4r r. 10?». E il modello risponde giusto: `segne`.

Domanda: dove stava quella decisione, nel frattempo? Dove l'ha «tenuta» il modello, mentre lavorava sulle altre venti righe?

La risposta istintiva è: nella sua memoria. Come voi, che ve la ricordate. Ed è sbagliata. Il modello non l'ha tenuta da nessuna parte. È il *programma* della chat che, a ogni vostro messaggio, ha rispedito al modello tutta la conversazione dall'inizio, compresa la vostra frase su `segne`. Il modello l'ha semplicemente riletta.

### I parametri non si muovono

Per capire perché, torniamo per un momento alla Parte I del corso. Un modello linguistico è fatto di parametri, miliardi di numeri, fissati alla fine dell'addestramento. Quando lo usate, quei numeri **non cambiano**. Non c'è nessun meccanismo, durante una conversazione, che scriva da qualche parte dentro il modello «l'editore ha deciso `segne`».

Che cosa fa allora il modello? Fa sempre e solo una cosa: riceve una sequenza di token e calcola la probabilità del token successivo. Ne sceglie uno, lo aggiunge alla sequenza, ricomincia. Lo sapete dal modulo 6. Tutto quello che il modello «sa» della vostra situazione deve stare in quella sequenza.

Questa sequenza si chiama **contesto**. La sua lunghezza massima, quella oltre la quale il modello non può andare, si chiama **finestra di contesto** (in inglese *context window*).

### Che cosa c'è dentro il contesto

Quando parlate con un modello attraverso un'applicazione, il contesto che il modello riceve a ogni turno contiene, in genere, queste cose, in quest'ordine:

1. le **istruzioni di sistema** (*system prompt*), che voi di solito non vedete: chi è il modello, come deve comportarsi;
2. la **descrizione degli strumenti**, se ce ne sono, come nel modulo 7;
3. gli eventuali **documenti** che avete allegato: il Prompt B, la *Nota al testo*, un'immagine della carta;
4. **tutti i messaggi precedenti**, vostri e del modello;
5. i **risultati degli strumenti** chiamati finora;
6. il vostro **ultimo messaggio**.

Tutto questo, ogni volta. Una «conversazione» con un modello è in realtà una serie di chiamate indipendenti, in cui il programma ricostruisce e rispedisce l'intera storia. Il modello non sa nemmeno che c'è stata una chiamata precedente: vede un testo lungo che contiene, fra l'altro, dei turni di dialogo, e lo continua.

### L'analogia della sala di lettura

Pensate a uno studioso che lavora in una sala di lettura con una regola strana: ogni volta che si alza dal tavolo, perde completamente la memoria. Non ricorda chi è, che cosa stava facendo, che cosa ha deciso. Può però tornare al tavolo e trovarci sopra delle carte. Se le carte dicono «stai trascrivendo A 31, sei a c. 4r, a r. 10 hai deciso `segne`», lo studioso riprende il lavoro come se ricordasse. Se le carte non lo dicono, riparte da zero.

Il modello è quello studioso, e il contesto è il tavolo. Tre conseguenze, che vedremo una per lezione:

- il tavolo ha una **superficie limitata**: è la finestra di contesto;
- rimettere tutte le carte sul tavolo a ogni ritorno **costa**: è la lezione 8.2;
- un tavolo troppo pieno si legge **male**: è la lezione 8.3.

E una quarta, meno ovvia: le carte che trovate sul tavolo non sono neutre, **orientano** la lettura. Ne parliamo nella lezione 8.4, ed è forse la più importante per voi.

### Perché allora le chat «ricordano»?

Se il modello non ricorda nulla, come mai una chat sembra ricordarsi di voi? Per tre ragioni, tutte esterne al modello.

La prima, l'abbiamo vista: il programma rimanda la storia della conversazione. Finché la conversazione sta nella finestra, sembra memoria.

La seconda: alcune applicazioni offrono una funzione di **memoria** fra conversazioni diverse. Ma guardate come funziona, in genere: il programma salva da qualche parte alcune informazioni su di voi e, quando aprite una chat nuova, le **inserisce nel contesto**, di solito fra le istruzioni di sistema. Sotto, è ancora testo sul tavolo.

La terza: strumenti come Claude Code leggono all'avvio dei file di istruzioni del progetto (il file `CLAUDE.md`) e li mettono nel contesto. Di nuovo: carte sul tavolo, scritte da qualcuno prima.

In tutti e tre i casi la «memoria» è un pezzo di testo che qualcuno ha deciso di rimettere nel contesto. Il modello non ricorda: **rilegge**.

### Quando le carte non ci sono: un caso vostro

Le vostre note editoriali contengono un caso perfetto di questo principio, anche se non è stato descritto in questi termini. Al livello B, unità cc. 2v-3r, la passata ha chiuso con un punto la frase «e fu la prima abbadessa.». Sembrava giusto. Ma la frase continuava sulla carta seguente, con il suo aggettivo: «triennale». Il punto ne alterava il senso. È l'evento registrato nel log come `B-011`.

Perché è successo? Perché c. 3v **non era nel contesto**. Il modello ha giudicato l'ultima frase del segmento senza il suo seguito, e una frase senza seguito sembra compiuta. Non ha «dimenticato» niente: non l'ha mai avuto. Il Prompt B v2.3, al § 9, ora lo dice esplicitamente: «L'ultima frase del segmento può proseguire sulla carta seguente». È un'istruzione scritta proprio per compensare un limite del contesto.

### La finestra, in numeri

Quanto è grande il tavolo? Nei modelli descritti pubblicamente, la finestra va oggi da qualche centinaio di migliaia di token fino a un milione e oltre. Sembra enorme, e in un certo senso lo è: tutto il materiale del vostro protocollo, prompt, *Nota al testo*, profilo del testimone e note editoriali, sta comodamente in una finestra moderna. Lo misuriamo nel laboratorio: sono circa quattordicimila parole.

Ma tenete a mente fin da ora la distinzione che attraversa tutto il modulo: la finestra dice quanto testo **entra**, non quanto testo viene **usato bene**. Una sala di lettura con un tavolo di dieci metri non vi rende capaci di leggere dieci metri di carte con la stessa attenzione.

### Verifica

<details><summary>Durante una conversazione, i parametri del modello cambiano per tener conto di ciò che gli avete detto?</summary>

No. I parametri sono fissati alla fine dell'addestramento e non cambiano durante l'uso. Ciò che il modello «sa» della conversazione è solo ciò che il programma gli rimanda nel contesto a ogni chiamata.
</details>

<details><summary>Una funzione di «memoria» di un'applicazione di chat smentisce il principio?</summary>

No. In genere l'applicazione salva delle informazioni e le reinserisce nel contesto delle conversazioni successive. È sempre testo rimesso sul tavolo, non un cambiamento del modello.
</details>

<details><summary>Perché la passata del livello B ha messo il punto dopo «la prima abbadessa» (`B-011`)?</summary>

Perché la carta seguente, che conteneva «triennale», non era nel contesto. Il modello ha giudicato la frase senza il suo seguito; non poteva usare un'informazione che non aveva ricevuto.
</details>

### Riepilogo in cinque righe

1. I parametri del modello non cambiano durante l'uso: il modello non ha memoria della conversazione.
2. A ogni chiamata il programma gli rispedisce tutto: istruzioni, strumenti, documenti, storia, ultimo messaggio. Questo è il contesto.
3. La finestra di contesto è la lunghezza massima del contesto: oggi grande, ma limitata.
4. Ogni «memoria» delle applicazioni è testo reinserito nel contesto da un programma.
5. Ciò che non è nel contesto, per il modello, non esiste: il confine del segmento è un confine di conoscenza.

## Livello 2 · Approfondito

### La conversazione vista dal programma

Apriamo la scatola. Quando usate un modello attraverso un'API, cioè l'interfaccia di programmazione del fornitore, la conversazione è una lista di messaggi, ciascuno con un ruolo. Una chiamata, semplificando, ha questa forma:

```
sistema:  Sei un assistente per la validazione di trascrizioni...
utente:   Validiamo insieme l'unità cc. 3v-4r.
modello:  Ricevuto.
utente:   A c. 4r r. 10 si legge «segne», forma del testimone.
modello:  Ricevuto.
utente:   Come avevamo deciso di scrivere c. 4r r. 10?
```

La chiamata successiva conterrà tutto questo, più la risposta del modello, più il vostro nuovo messaggio. La lista cresce a ogni turno, e a ogni turno viene spedita **per intero**. Le API più diffuse sono progettate così: il servizio non conserva lo stato della conversazione al posto vostro, siete voi (o l'applicazione) a doverlo rimandare. Anche dove un servizio offre per comodità di conservare la conversazione sul server, il modello, al momento di rispondere, la rilegge comunque tutta.

### Due tipi di sapere

Conviene distinguere, da qui in avanti, due modi in cui un modello «sa» qualcosa.

- Il **sapere parametrico**: ciò che sta nei pesi, appreso durante l'addestramento. Il modello sa che *segno* è una parola italiana frequente, che *Collegio* si scrive con una *g*, che dopo «Compagnia di» viene spesso «Gesù». È un sapere vasto, ma vago e non aggiornabile: una specie di ricordo statistico.
- Il **sapere contestuale**: ciò che sta nel contesto di questa chiamata. Che a c. 4r r. 10 il testimone scrive `segne`. Che la *Nota al testo* 1.0 conserva `perficione`. È preciso, ma vive solo finché sta sul tavolo.

Gran parte di ciò che avete osservato nelle vostre note editoriali è un conflitto fra questi due saperi. Quando una passata scrive `segno` per `segne`, il sapere parametrico (la forma standard è molto più probabile) prevale su quello visivo e contestuale (l'immagine dice `segne`). Torneremo su questo conflitto nella lezione 8.4.

### Contesti indipendenti: che cosa vuol dire, esattamente

Nelle vostre note editoriali compare due volte una formula: le passate di Claude delle unità 1-4 sono state eseguite «in contesti indipendenti (sub-agenti)», quelle delle unità 5-6 «in chat indipendenti». Adesso possiamo dire con precisione che cosa garantisce questa scelta.

Garantisce che nessuna passata **legga** l'altra. La passata K2 non ha sul tavolo il testo della K1, e quindi non può copiarlo, né esserne influenzata. È esattamente ciò che serve per misurare il non-determinismo.

Non garantisce, invece, che le passate siano **indipendenti nei loro errori**. Le due passate condividono gli stessi parametri, cioè lo stesso sapere parametrico. Ricordate l'unità cc. 4v-5r: le due passate cieche di Claude hanno coinciso carattere per carattere, 36 righe su 36, e hanno coinciso anche su `Collegio`, `un altra` e `La` maiuscolo, tre dei loro sei errori. Il contesto era separato; l'attesa era la stessa. Le vostre note lo dicono così: «Claude K1 e K2 sono una sola osservazione ripetuta». È un'osservazione sul confine fra contesto e parametri, e la riprenderemo nella lezione 8.4.

### Nel vostro lavoro: che cosa sta sul tavolo di una passata

Proviamo a elencare il contesto di una passata B del vostro protocollo. Sul tavolo ci sono: il Prompt B v2.3, che a sua volta riprende le nove classi della *Nota al testo*; il segmento di diplomatico validato; dal lotto 2, il profilo del testimone come «terzo input». Non c'è l'immagine: il Prompt B dice esplicitamente, al § 0, «Non torni mai sul manoscritto». È una scelta di progetto del contesto, ed è una buona scelta: il livello B deve normalizzare una lettura già decisa, non rifarla.

Notate quante decisioni del vostro protocollo sono, in realtà, decisioni su *che cosa mettere sul tavolo*. Il Prompt B non riceve l'immagine. Le passate cieche non ricevono le altre passate. La sessione primaria dell'unità 6 riceve, secondo il CHANGELOG, «il protocollo, le norme emergenti e le cinque unità precedenti». Sono tre contesti diversi, e producono, come vedremo, tre comportamenti diversi. Progettare un protocollo con un modello significa, in larga parte, progettare dei contesti.

### Verifica

<details><summary>Il servizio di un'API «ricorda» la conversazione fra due chiamate?</summary>

Nelle API più diffuse no: è il programma che usa l'API a rimandare tutta la lista dei messaggi a ogni chiamata. Anche dove il servizio conserva la conversazione per comodità, il modello la rilegge per intero a ogni risposta.
</details>

<details><summary>Che differenza c'è fra sapere parametrico e sapere contestuale? Fate un esempio da A 31.</summary>

Il parametrico sta nei pesi e viene dall'addestramento (per esempio, che *segno* è una parola frequente); il contestuale sta nel contesto della chiamata (per esempio, che a c. 4r r. 10 il testimone scrive `segne`). Il primo è vasto e vago, il secondo preciso ma temporaneo.
</details>

<details><summary>Due passate in chat indipendenti hanno errori indipendenti?</summary>

Non necessariamente. Le chat indipendenti impediscono che una passata legga l'altra, ma le passate dello stesso modello condividono gli stessi parametri e quindi le stesse attese. All'unità cc. 4v-5r le due passate cieche di Claude hanno coinciso anche su tre errori.
</details>

## Livello 3 · Esperto

### La funzione, scritta per intero

Formalmente, un modello linguistico è una funzione con parametri θ che, data una sequenza di token x₁ … xₙ, restituisce una distribuzione di probabilità sul token successivo:

p_θ(xₙ₊₁ | x₁, …, xₙ)

Durante l'uso, θ è costante. L'unico «stato» del sistema è la sequenza x₁ … xₙ. Una conversazione di T turni è quindi una successione di chiamate alla stessa funzione su sequenze sempre più lunghe, ciascuna delle quali contiene la precedente come prefisso. Questa proprietà, che il contesto di un turno sia il prefisso del contesto del turno successivo, sembra un dettaglio. È invece ciò che rende possibili due ottimizzazioni che vedremo nella lezione 8.2: la KV cache dentro una singola generazione e il prompt caching fra una chiamata e l'altra.

La finestra di contesto è il limite superiore di n. Dipende dalla lunghezza delle sequenze viste in addestramento, a cui è calibrata la codifica posizionale (lezione 4.5), e dal fatto che memoria e calcolo crescono con n (lezione 8.2). «Entrare nella finestra» ed «essere usato bene» restano due proprietà distinte, che i banchi di prova della lezione 8.3 misurano separatamente.

### Apprendimento nel contesto

C'è un fenomeno che rende il contesto molto più di un semplice deposito: l'**apprendimento nel contesto** (*in-context learning*). Se mettete nel contesto alcuni esempi di un compito, il modello lo esegue meglio, senza che nessun parametro cambi. Il fenomeno è stato documentato su larga scala con GPT-3 (Brown e altri, 2020), e gli studi di interpretabilità ne hanno individuato almeno un meccanismo nelle teste di induzione (Olsson e altri, 2022), che avete incontrato nella lezione 4.2: copiare dal contesto le continuazioni di schemi già visti.

Per voi questo ha una conseguenza diretta. Gli esempi che mettete in un prompt non sono illustrazioni inerti: sono materiale che il modello tende a copiare. È la ragione per cui un esempio sbagliato in una tabella, come la riga `perficione` > *perfezione* della tabella N4 nel Prompt B v2.2, è così pericoloso: non è una frase fra le altre, è un modello da imitare. Ci torniamo nella lezione 8.3.

### Il contesto come memoria di lavoro

Andrej Karpathy, in una sua presentazione divulgativa del 2023, ha proposto un'analogia che è diventata corrente: il modello come il processore di un nuovo tipo di sistema operativo, la finestra di contesto come la sua memoria di lavoro (la RAM), e i file, le ricerche, gli strumenti come la memoria di massa da cui caricare ciò che serve. L'analogia è utile perché suggerisce subito il problema di progetto: la RAM è veloce ma piccola e volatile, la memoria di massa è grande ma va interrogata. Gestire un agente significa decidere che cosa tenere in RAM e che cosa caricare quando serve. Un sistema di ricerca, MemGPT (Packer e altri, 2023), ha preso l'analogia alla lettera, con un modello che sposta esplicitamente informazioni fra un contesto principale e degli archivi esterni. Lo riprendiamo nella lezione 8.5.

### Letture del livello 3

- Brown e altri, *Language Models are Few-Shot Learners*, 2020: le sezioni sull'apprendimento nel contesto.
- Olsson e altri, *In-context Learning and Induction Heads*, Anthropic, 2022.
- Packer e altri, *MemGPT: Towards LLMs as Operating Systems*, 2023: le prime pagine bastano per l'idea.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Andrej Karpathy, *Intro to Large Language Models* (YouTube, 2023), la parte sul «sistema operativo» dei modelli | 30 min | la finestra di contesto come memoria di lavoro | che cosa corrisponde, nel vostro protocollo, alla «memoria di massa»? |
| 2 | Andrej Karpathy, *Deep Dive into LLMs like ChatGPT* (YouTube, 2025), la parte sulla conoscenza nei parametri e nel contesto | 30 min | la distinzione fra ricordo vago (parametri) e memoria di lavoro (contesto) | in quale dei due vive `segne`, in una passata cieca? |
| 3 | [Anthropic, *Effective context engineering for AI agents*](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), 2025, prime sezioni | 30 min | la definizione di contesto come risorsa finita | quali componenti del contesto elencati nell'articolo ritrovate in una passata B? |
| 4 | [Documentazione di Claude Code](https://code.claude.com/docs/en/memory), la pagina sulla memoria e sui file `CLAUDE.md` | 20 min | quando e dove vengono letti i file di memoria | che cosa scrivereste nel `CLAUDE.md` di un progetto di trascrizione? |
| 5 | Olsson e altri, 2022, introduzione | 40 min | la definizione di apprendimento nel contesto | perché un esempio sbagliato in un prompt è più pericoloso di una frase sbagliata? |

## Percorsi trasversali che passano da qui

- **Dal manoscritto al modello** (moduli 3 → 4 → 6 → 8): qui si vede che cosa riceve davvero il modello quando gli date una carta da trascrivere: non solo l'immagine, ma un intero contesto costruito da un programma.
- **Costruire un agente per la trascrizione** (moduli 4 → 7 → 8 → 9): il principio di questa lezione, ciò che non è nel contesto non esiste, è il presupposto di ogni decisione di progetto dei moduli 8 e 9.

## Laboratorio 8.1 · Un modello che non ricorda niente

**Che cosa vi serve**: Python 3, la cartella del repository del protocollo, un modello in chat. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Il programma qui sotto contiene un «modello» finto: una funzione che risponde guardando **solo** i messaggi che riceve. È una caricatura, ma rispetta la regola vera. Copiatelo in `senza_memoria.py` ed eseguitelo con `python3 senza_memoria.py`.

```python
# Un "modello" senza memoria e il programma che gli rimanda la storia.
# Il modello finto risponde solo con ciò che trova nel contesto ricevuto:
# è una caricatura, ma rispetta la regola vera: i parametri non cambiano
# fra una chiamata e l'altra, e ciò che non è nel contesto non esiste.
import sys
from pathlib import Path

def modello(contesto):
    """Riceve una lista di messaggi e risponde guardando SOLO quelli."""
    domanda = contesto[-1]["testo"]
    if domanda.endswith("?"):
        for m in reversed(contesto[:-1]):
            if "DECISIONE" in m["testo"]:
                return "Secondo quanto abbiamo deciso: " + m["testo"].split("DECISIONE: ")[1]
        return "La forma attesa è «segno»."      # senza informazioni, la forma più probabile
    return "Ricevuto."

def chat(turni, finestra=None, fissi=()):
    """finestra = quanti messaggi recenti spedire (None = tutti);
    fissi = messaggi spediti sempre in testa, come le istruzioni di sistema."""
    storia = []
    for t in turni:
        storia.append({"ruolo": "utente", "testo": t})
        recenti = list(storia) if finestra is None else storia[-finestra:]
        contesto = list(fissi) + recenti
        risposta = modello(contesto)
        storia.append({"ruolo": "modello", "testo": risposta})
        print(f"  [{len(contesto)} messaggi spediti] {t[:46]:<46} -> {risposta}")

turni = ["Validiamo insieme l'unità cc. 3v-4r.",
         "DECISIONE: a c. 4r r. 10 si legge «segne», forma del testimone.",
         "Passiamo alla riga successiva.",
         "Come avevamo deciso di scrivere a c. 4r r. 10?"]

print("Chat che rimanda tutta la storia:")
chat(turni)
print("\nChat con finestra ridotta:")
chat(turni, finestra=1)

# Seconda parte: quanto pesa il materiale che vorreste nel contesto.
# Passate come argomento la cartella del repository del protocollo.
if len(sys.argv) > 1:
    radice = Path(sys.argv[1])
    file = ["prompts/prompt-A-diplomatica.md", "prompts/prompt-B-interpretativa.md",
            "docs/Nota_al_testo.md", "profili/BCP-2-Qq-A-31.md",
            "data/trascrizioni/A31_note-editoriali.md"]
    print("\nMateriale candidato al contesto:")
    tot_p = tot_c = 0
    for f in file:
        testo = (radice / f).read_text(encoding="utf-8")
        p, c = len(testo.split()), len(testo)
        tot_p += p; tot_c += c
        print(f"  {f:<42} {p:>6} parole {c:>7} caratteri")
    print(f"  {'totale':<42} {tot_p:>6} parole {tot_c:>7} caratteri")
```

Dovete ottenere:

```
Chat che rimanda tutta la storia:
  [1 messaggi spediti] Validiamo insieme l'unità cc. 3v-4r.           -> Ricevuto.
  [3 messaggi spediti] DECISIONE: a c. 4r r. 10 si legge «segne», for -> Ricevuto.
  [5 messaggi spediti] Passiamo alla riga successiva.                 -> Ricevuto.
  [7 messaggi spediti] Come avevamo deciso di scrivere a c. 4r r. 10? -> Secondo quanto abbiamo deciso: a c. 4r r. 10 si legge «segne», forma del testimone.

Chat con finestra ridotta:
  [1 messaggi spediti] Validiamo insieme l'unità cc. 3v-4r.           -> Ricevuto.
  [1 messaggi spediti] DECISIONE: a c. 4r r. 10 si legge «segne», for -> Ricevuto.
  [1 messaggi spediti] Passiamo alla riga successiva.                 -> Ricevuto.
  [1 messaggi spediti] Come avevamo deciso di scrivere a c. 4r r. 10? -> La forma attesa è «segno».
```

Guardate i numeri fra parentesi quadre: nella prima chat i messaggi spediti crescono di due a ogni turno (la vostra domanda e la risposta precedente). Domanda: nella seconda chat il «modello» è diventato più stupido?

<details><summary>Risposta</summary>

No: la funzione `modello` è identica nelle due chat, come i parametri di un modello vero. È cambiato solo ciò che il programma le spedisce. Senza la decisione nel contesto, il modello finto ricade sulla forma «più probabile», `segno`: è proprio la regolarizzazione che le vostre passate producono quando l'informazione manca.
</details>

### Passo 2. Una finestra che scorre

Nell'ultima riga di chiamata, sostituite `finestra=1` con `finestra=4`. Ora il programma spedisce gli ultimi quattro messaggi. La seconda chat deve dare:

```
Chat con finestra ridotta:
  [1 messaggi spediti] Validiamo insieme l'unità cc. 3v-4r.           -> Ricevuto.
  [3 messaggi spediti] DECISIONE: a c. 4r r. 10 si legge «segne», for -> Ricevuto.
  [4 messaggi spediti] Passiamo alla riga successiva.                 -> Ricevuto.
  [4 messaggi spediti] Come avevamo deciso di scrivere a c. 4r r. 10? -> La forma attesa è «segno».
```

Poi provate `finestra=5`: l'ultima risposta torna a essere quella con `segne`. Domanda: perché basta un solo messaggio in più?

<details><summary>Risposta</summary>

Al quarto turno la storia ha sette messaggi; la decisione è il terzo. Con una finestra di quattro si spediscono i messaggi dal quarto al settimo, e la decisione resta fuori; con cinque si parte dal terzo, e la decisione rientra. Il confine della finestra è netto: un messaggio è dentro o fuori, non c'è un ricordo sfumato.
</details>

### Passo 3. Le carte che stanno sempre sul tavolo

Tenete `finestra=4` e aggiungete alla chiamata un messaggio fisso, che il programma spedisce sempre in testa, come fanno le istruzioni di sistema o un file `CLAUDE.md`:

```python
chat(turni, finestra=4, fissi=[{"ruolo": "sistema", "testo": "DECISIONE: a c. 4r r. 10 si legge «segne», forma del testimone."}])
```

Dovete ottenere:

```
Chat con finestra ridotta:
  [2 messaggi spediti] Validiamo insieme l'unità cc. 3v-4r.           -> Ricevuto.
  [4 messaggi spediti] DECISIONE: a c. 4r r. 10 si legge «segne», for -> Ricevuto.
  [5 messaggi spediti] Passiamo alla riga successiva.                 -> Ricevuto.
  [5 messaggi spediti] Come avevamo deciso di scrivere a c. 4r r. 10? -> Secondo quanto abbiamo deciso: a c. 4r r. 10 si legge «segne», forma del testimone.
```

Domanda: che cosa avete costruito, in piccolo?

<details><summary>Risposta</summary>

Una memoria persistente: un'informazione scritta fuori dalla conversazione e rimessa nel contesto a ogni chiamata. È il principio dei file `CLAUDE.md`, delle funzioni di memoria delle applicazioni e, in grande, del vostro log editoriale. Il prezzo è che quel messaggio occupa spazio in ogni chiamata, anche quando non serve: ne riparliamo nella lezione 8.2.
</details>

### Passo 4. Pesate il vostro materiale

Eseguite il programma passando la cartella del repository: `python3 senza_memoria.py /percorso/del/repository`. Alla fine dell'output compare questa tabella (i numeri sono quelli del repository al momento in cui scriviamo):

```
Materiale candidato al contesto:
  prompts/prompt-A-diplomatica.md              1431 parole    9498 caratteri
  prompts/prompt-B-interpretativa.md           3514 parole   22529 caratteri
  docs/Nota_al_testo.md                        3259 parole   21476 caratteri
  profili/BCP-2-Qq-A-31.md                     1874 parole   11729 caratteri
  data/trascrizioni/A31_note-editoriali.md     3936 parole   24303 caratteri
  totale                                      14014 parole   89535 caratteri
```

Domanda: questi numeri sono token?

<details><summary>Risposta</summary>

No. I token dipendono dal tokenizzatore di ciascun modello (modulo 3), e per l'italiano, con molti segni come `«`, `·`, `` ` `` e parole rare come `perficione`, il numero di token è in genere superiore a quello delle parole. Per avere il numero esatto bisogna usare il contatore del fornitore: Anthropic, per esempio, offre nell'API una chiamata che conta i token di un messaggio senza eseguirlo. L'ordine di grandezza però è chiaro: tutto il vostro materiale normativo sta largamente in una finestra moderna. Il problema, come vedremo, non è se entra.
</details>

### Passo 5. La prova con un modello vero

Aprite una chat con un modello che usate abitualmente. Scrivete la decisione su `segne`, scambiate qualche messaggio su altro, poi chiedete come avevate deciso. Poi aprite una **chat nuova** e fate la stessa domanda. Infine, se l'applicazione ha una funzione di memoria fra conversazioni, controllate nelle impostazioni se è attiva e che cosa contiene.

<details><summary>Che cosa osservare</summary>

Nella prima chat il modello risponde giusto, perché la decisione è ancora nel contesto. Nella chat nuova, salvo una funzione di memoria che l'abbia reinserita, non ne sa nulla: può dirlo, oppure, peggio, proporvi la forma più probabile. Se la memoria è attiva, guardate che cosa contiene: è testo scritto da un programma, che finirà sul tavolo delle conversazioni future. Vi fidereste di quel testo come del vostro log?
</details>
