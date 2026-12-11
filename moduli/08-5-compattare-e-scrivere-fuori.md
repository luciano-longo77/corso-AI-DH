# Lezione 8.5 · Compattare e scrivere fuori: che cosa deve sopravvivere

**Parte**: Modulo 8 · Contesto e memoria · lezione 5 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, un'ora · laboratorio, un'ora
**Percorsi**: P3, P4

## Dove eravamo rimasti

Nelle prime quattro lezioni abbiamo fatto la diagnosi. Il modello non ricorda e rilegge tutto (8.1); rileggere costa, e in un agente il costo cresce con il quadrato dei passi (8.2); un contesto lungo si legge male, per diluizione, posizione, distrazione, conflitto e avvelenamento (8.3); e il contesto, oltre a informare, orienta le attese (8.4).

Da qui passiamo alla terapia. Le ultime due lezioni del modulo presentano le tecniche di gestione del contesto. Oggi le due che rispondono alla domanda «che cosa tengo?»: la **compattazione**, che riduce il contesto quando diventa troppo lungo, e la **memoria su file**, che porta fuori dal contesto ciò che deve durare. Nella lezione 8.6 vedremo quelle che rispondono alla domanda complementare, «che cosa carico, e quando?».

E vedrete che il vostro protocollo ha già risposto, con strumenti da filologo, a buona parte di queste domande.

## Livello 1 · Essenziale

### Il problema del verbale

Immaginate di dover scrivere il verbale di una riunione di due ore fra editori. Non potete trascrivere tutto: il verbale sarebbe lungo come la riunione e nessuno lo leggerebbe. Dovete scegliere. Che cosa tenete?

Probabilmente non le frasi di cortesia, né le lunghe discussioni su letture poi scartate, né i «vediamo un po'». Tenete le **decisioni** prese, le **questioni rimaste aperte**, chi deve fare **che cosa**, e i **documenti** citati o modificati. Il resto lo riassumete in una riga, o lo lasciate cadere.

Compattare un contesto è esattamente questo. Quando la conversazione con un modello, o la storia di un agente, si avvicina al limite della finestra, la parte vecchia viene sostituita da un riassunto. Il lavoro può continuare, con un contesto più corto. Claude Code, per esempio, lo fa da solo quando la finestra si sta riempiendo, e permette di chiederlo esplicitamente con il comando `/compact`, a cui si possono dare istruzioni su che cosa conservare.

Il punto delicato è tutto nella scelta. Un buon verbale e un cattivo verbale possono avere la stessa lunghezza.

### Il riassunto ingenuo

Facciamo un esperimento, che trovate nel laboratorio. Prendiamo una sessione di validazione dell'unità cc. 3v-4r, ricostruita per l'esercizio, in dodici turni. Ci sono turni di routine («validate righe 1-5 di c. 3v»), proposte dei modelli («Gemini legge `segno` a c. 4r r. 10»), decisioni dell'editore («c. 4r r. 10: si conserva `segne`»), un problema aperto (il Prompt B v2.2 non descrive il richiamo che anticipa una parola intera), un file aggiornato.

Primo tentativo: un riassunto «generico», che conserva le prime quattro parole di ogni turno vecchio, e gli ultimi tre turni per intero. Sembra ragionevole: un po' di tutto. Ecco che cosa rimane della parte vecchia:

```
RIASSUNTO: validate righe 1-5 di / Gemini legge «segno» a / validate righe 6-12 di /
c. 4r r. 10: / validate righe 13-18 di / c. 4r r. 15: / tutte le passate leggono /
il Prompt B v2.2 / validate righe 1-9 di
```

Guardatelo bene, perché è istruttivo in due modi. Primo: le decisioni sono sparite. «c. 4r r. 10:» è rimasto, ma senza la decisione. Secondo, ed è peggio: la **proposta sbagliata** è sopravvissuta. «Gemini legge `segno`» è nel riassunto; «si conserva `segne`» no. Il riassunto non ha solo perso informazione: ha **avvelenato** il contesto, nel senso della lezione 8.3. Chi riprende il lavoro da qui trova `segno` scritto, e nessuna traccia della correzione.

### Il riassunto strutturato

Secondo tentativo: un riassunto con delle **voci obbligatorie**. Per ogni turno vecchio ci si chiede di che tipo è: se è una decisione, un problema aperto o un file modificato, entra; se è routine o una proposta poi superata, cade. Ecco il risultato:

```
RIASSUNTO di 9 turni. DECISIONE: c. 4r r. 10: si conserva «segne», forma del testimone;
c. 4r r. 15: «fu» senza accento, si conserva accanto a «fù». APERTO: il Prompt B v2.2
non descrive il richiamo che anticipa una parola intera. FILE: -.
```

La lunghezza è quasi la stessa del riassunto ingenuo (62 parole contro 64). Ma tutti i fatti che dovevano sopravvivere sono sopravvissuti, e le proposte superate non ci sono più.

La lezione è semplice: **la qualità di una compattazione non dipende da quanto riassume, ma da che cosa sceglie di conservare.** E la scelta va fatta con un criterio, non lasciata al caso o al gusto del momento.

### Il vostro criterio c'è già

Quale criterio? Le vostre note editoriali ne enunciano uno che si adatta perfettamente, anche se è nato per un altro scopo. Nella sezione sul registro delle decisioni di lettura, a proposito delle classi N7, N8 e N9, si legge: delle nove classi, sette «si rigenerano dal diplomatico applicando la Nota», e non si registrano; tre no, perché comportano una decisione di lettura, e «dal testo normalizzato non si risale a ciò che l'editore ha deciso». E la conclusione: «si scrive ciò che non è rigenerabile».

È il criterio di una buona compattazione. Ciò che si può ricostruire, rileggendo un file, rifacendo un calcolo, riapplicando una norma, può cadere dal contesto. Ciò che non si può ricostruire, una decisione presa guardando l'originale, un dubbio aperto, deve sopravvivere. Le righe «validate righe 1-5, nessuna divergenza» sono rigenerabili: il diplomatico validato le documenta. «Si conserva `segne`» non lo è: dal testo, `segne` potrebbe sembrare un errore non corretto.

### Scrivere fuori dal contesto

La compattazione ha però un limite strutturale: il riassunto vive **dentro** il contesto, e quindi dentro una sessione. Quando la sessione finisce, finisce anche lui. Per ciò che deve durare oltre la sessione serve un'altra tecnica: scriverlo **fuori**, su un file, e rileggerlo quando serve.

È la tecnica che nei lavori sugli agenti si chiama **memoria esterna** o presa di appunti strutturata. L'agente tiene un file di note, un piano, un registro delle decisioni; lo aggiorna mentre lavora; e una sessione nuova, invece di partire dalla conversazione precedente, parte dal file. Nel laboratorio fate esattamente questo: le decisioni della sessione vengono scritte in un piccolo file, la sessione «finisce», e una sessione nuova le rilegge.

Non vi sembra di conoscerla già, questa tecnica? Il vostro **log editoriale** è una memoria esterna. Ogni decisione è scritta in un file strutturato, con campi fissi e vocabolari controllati, e non dipende da ciò che un modello ricorda. Le **note editoriali**, il foglio **NORME_EMERGENTI**, il **profilo del testimone** e il **CHANGELOG** sono altre memorie esterne, ciascuna con il suo scopo. Avete costruito la memoria di un agente prima ancora di costruire l'agente.

### Verifica

<details><summary>Che cosa è andato storto nel riassunto ingenuo dell'esempio?</summary>

Due cose: ha perso le decisioni (è rimasto «c. 4r r. 10:» senza il contenuto) e ha conservato una proposta sbagliata («Gemini legge `segno`»). Chi riparte da quel riassunto trova la lettura scartata e non la correzione.
</details>

<details><summary>Qual è il criterio «delle note editoriali» per decidere che cosa conservare?</summary>

Si scrive ciò che non è rigenerabile. Ciò che si può ricostruire dai file o rifacendo un'operazione può cadere; ciò che richiede una decisione, in particolare sull'originale, deve sopravvivere.
</details>

<details><summary>Perché la compattazione non basta, e serve anche una memoria su file?</summary>

Perché il riassunto vive nel contesto e finisce con la sessione. Ciò che deve durare oltre la sessione va scritto fuori, su un file che le sessioni successive rileggono.
</details>

### Riepilogo in cinque righe

1. Compattare è sostituire la parte vecchia del contesto con un riassunto, quando la finestra si riempie.
2. Un riassunto generico può perdere le decisioni e conservare gli errori: avvelena il contesto.
3. Un riassunto con voci obbligatorie (decisioni, problemi aperti, file, prossimo passo) conserva ciò che conta.
4. Il criterio: si conserva ciò che non è rigenerabile.
5. Ciò che deve durare oltre la sessione si scrive su file; il vostro log è già una memoria esterna.

## Livello 2 · Approfondito

### Le voci di un buon riassunto

Proviamo a rendere esplicito il modello di riassunto per una sessione di validazione. Le voci che non devono mai mancare, ricavate dal criterio di non rigenerabilità, sono:

| voce | perché non è rigenerabile | esempio da A 31 |
|---|---|---|
| unità, versioni dei prompt e della norma | senza, non si sa sotto quale regime è stato prodotto il testo | Prompt A v1.5, Prompt B v2.2, *Nota al testo* 1.0 |
| letture fissate sull'originale, con il luogo | decise guardando il manoscritto | `segne`, c. 4r r. 10; `fu` senza accento, c. 4r r. 15 |
| decisioni normative nuove, e dove sono registrate | non si deducono dal testo | il richiamo cade anche quando anticipa una parola intera |
| difetti del prompt individuati | sono il materiale della versione successiva | il Prompt B v2.2 tace sul richiamo di parola intera |
| punti aperti | altrimenti si chiudono per inerzia | `Laurea` / `Lauria`, ancora da decidere |
| file modificati | per sapere dove guardare | il log, le note editoriali |
| prossimo passo | il lavoro deve poter riprendere | unità cc. 4v-5r, stessa procedura |

E ciò che si può scartare: le letture proposte e poi respinte, i tentativi intermedi, le righe validate senza divergenze. Notate che la colonna di mezzo giustifica ogni voce: è il modo per non trasformare il modello di riassunto in un elenco di abitudini.

### Lunghezza contro fedeltà

Il laboratorio fa vedere anche il rovescio. Se il riassunto ingenuo, invece delle prime quattro parole, conserva le prime otto di ogni turno, i fatti salvati diventano quattro su quattro. Problema risolto? No: il riassunto è lungo 94 parole, contro le 98 della sessione intera. Non si è risparmiato quasi niente. E soprattutto contiene, una accanto all'altra, «Gemini legge `segno`» e «si conserva `segne`», «tutte le passate leggono `fù`» e «`fu` senza accento». Le proposte sbagliate e le decisioni, con lo stesso peso: il conflitto della lezione 8.3, ricreato dal riassunto.

È il compromesso che avevamo visto in forma numerica nella lezione 8.2: un riassunto deve essere corto per far risparmiare e completo per non perdere informazione. Il riassunto strutturato esce dal compromesso perché non accorcia tutto in proporzione: **seleziona**.

### Chi scrive il riassunto?

C'è una domanda che nel laboratorio non si pone, perché lì il riassunto lo scrive un programma che conosce il tipo di ogni turno. In un sistema vero, il riassunto lo scrive in genere **il modello stesso**. E il modello, come sappiamo, può sbagliare: può regolarizzare `segne` in `segno` anche dentro un riassunto, per la stessa attesa della lezione 8.4.

Per questo i sistemi più robusti non affidano le decisioni importanti al riassunto. Le scrivono **subito**, nel momento in cui vengono prese, in un posto strutturato: un file, un registro. Il riassunto si limita poi a rimandare al file. È esattamente il rapporto fra la vostra sessione di validazione e il log: le decisioni non aspettano la fine della sessione per essere scritte, entrano nel log una per una, con il loro identificativo.

### Nel vostro lavoro: la memoria ha già un ciclo

Il vostro progetto ha anche qualcosa di più raro di una memoria esterna: un **ciclo di consolidamento**. Il profilo del testimone, nella sezione «Come si aggiorna», prescrive che alla chiusura di ogni lotto si aggiorni da tre fonti, in quest'ordine: il log, il foglio NORME_EMERGENTI, le note editoriali. Ogni voce porta la sua attestazione e il suo luogo.

È lo stesso schema che i sistemi di memoria per agenti cercano di riprodurre: una memoria di lavoro, che cambia di continuo (la sessione); una memoria episodica, dettagliata e datata (il log, riga per riga); una memoria consolidata, più astratta e stabile (il profilo, le norme). Il passaggio dall'una all'altra avviene a momenti fissi e con regole scritte, non quando capita.

Due suggerimenti concreti, che vengono da questa lezione:

- **chiudere la sessione di validazione a ogni unità.** La sessione successiva parte dai file (il diplomatico validato, il log aggiornato, il profilo), non dalla conversazione precedente. Così le letture discusse e scartate non sopravvivono come rumore, o come veleno.
- **scrivere un modello di riassunto per le sessioni lunghe** che non si possono chiudere, con le voci della tabella qui sopra, e darlo al modello come istruzione di compattazione.

### Verifica

<details><summary>Perché conservare più parole di ogni turno non risolve il problema del riassunto ingenuo?</summary>

Perché non si risparmia quasi nulla (94 parole contro 98) e perché proposte sbagliate e decisioni restano affiancate con lo stesso peso, ricreando un conflitto nel contesto. Il riassunto strutturato funziona perché seleziona, non perché è più lungo.
</details>

<details><summary>Perché le decisioni importanti non dovrebbero dipendere dal riassunto?</summary>

Perché il riassunto lo scrive in genere il modello, che può sbagliare anche lì, per esempio regolarizzando una forma. Le decisioni vanno scritte subito in un registro strutturato, e il riassunto vi rimanda.
</details>

<details><summary>Che cosa corrisponde, nel vostro progetto, alla memoria di lavoro, a quella episodica e a quella consolidata?</summary>

La sessione in corso è la memoria di lavoro; il log, riga per riga, è la memoria episodica; il profilo del testimone e le norme emergenti sono la memoria consolidata, aggiornata a ogni chiusura di lotto secondo regole scritte.
</details>

## Livello 3 · Esperto

### Architetture di memoria nella ricerca

Due lavori del 2023 hanno dato forma alle idee di questa lezione.

**Generative Agents** (Park e altri, 2023) ha simulato una piccola comunità di personaggi guidati da modelli linguistici. Ogni personaggio ha un «flusso di memoria»: un registro di tutto ciò che osserva, in linguaggio naturale, con data. Quando deve agire, il sistema recupera dal registro le memorie più utili combinando tre punteggi: **recenza** (quanto è recente), **importanza** (quanto il modello l'ha giudicata importante al momento di scriverla) e **pertinenza** (quanto somiglia alla situazione attuale). In più, periodicamente, il personaggio produce delle **riflessioni**: sintesi di più alto livello, scritte anch'esse nel registro. È un ciclo di consolidamento, come quello del vostro profilo.

**MemGPT** (Packer e altri, 2023), che abbiamo citato nella lezione 8.1, tratta il contesto come la memoria principale di un sistema operativo, e gli archivi esterni come la memoria di massa. Il modello stesso decide, con chiamate a strumenti, che cosa spostare fuori dal contesto, che cosa richiamare, che cosa riassumere. È l'idea di questa lezione portata fino in fondo: la gestione della memoria diventa una delle azioni dell'agente.

### Le tecniche nei sistemi attuali

Nei sistemi in uso le stesse idee compaiono in forma più semplice. Claude Code legge all'avvio i file di memoria del progetto (`CLAUDE.md`), compatta automaticamente la conversazione quando la finestra si riempie, e permette di indicare al comando `/compact` che cosa conservare. Anthropic ha descritto pubblicamente, nel 2025, un approccio alla gestione del contesto degli agenti che combina la cancellazione automatica dei risultati di strumenti ormai vecchi e uno strumento di memoria basato su file, con cui l'agente scrive e rilegge le proprie note fra una sessione e l'altra. La cancellazione dei vecchi risultati è la forma più leggera di compattazione: un file letto venti passi fa, se serve ancora, si può rileggere, cioè è rigenerabile.

### Che cosa può andare storto

Una memoria esterna non è automaticamente affidabile. Tre rischi, che conoscete già dal vostro lavoro in un'altra forma.

- **Deriva del riassunto.** Un riassunto di un riassunto di un riassunto perde dettagli a ogni passaggio, e a ogni passaggio può introdurre regolarizzazioni. È il problema della copia di copia, che un filologo conosce bene.
- **Memoria che si contraddice.** Se il file di note contiene una decisione vecchia e una nuova senza indicazione di quale prevalga, si torna al conflitto della lezione 8.3. Il vostro sistema di versioni (Prompt B v2.2, v2.3; *Nota al testo* 1.0) è la difesa: ogni voce dice sotto quale regime vale.
- **Memoria che orienta.** Una memoria esterna rimessa nel contesto è contesto, e quindi sposta l'attesa (lezione 8.4). Il vostro profilo lo sa, e per questo dichiara di non essere «un'autorità sul testo».

### Letture del livello 3

- Park e altri, *Generative Agents: Interactive Simulacra of Human Behavior*, 2023: la sezione sull'architettura della memoria.
- Packer e altri, *MemGPT: Towards LLMs as Operating Systems*, 2023.
- [Anthropic, *Effective context engineering for AI agents*](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), 2025: le sezioni su compattazione e presa di appunti strutturata.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | [Anthropic, *Effective context engineering for AI agents*](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), 2025, sezioni su compattazione e note strutturate | 30 min | che cosa l'articolo consiglia di conservare in una compattazione | coincide con la tabella del livello 2? |
| 2 | [Documentazione di Claude Code](https://code.claude.com/docs), pagine sulla memoria e sulla gestione della conversazione | 30 min | come funzionano `CLAUDE.md`, `/compact` e `/clear` | quale dei tre usereste alla fine di un'unità? |
| 3 | Note editoriali, «Registro delle decisioni di lettura (N7, N8, N9)» ([A31_note-editoriali.md](REPO:data/trascrizioni/A31_note-editoriali.md)) | 20 min | il criterio di reversibilità | quali altre voci del vostro lavoro non sono rigenerabili? |
| 4 | Profilo del testimone, «Come si aggiorna» ([BCP-2-Qq-A-31.md](REPO:profili/BCP-2-Qq-A-31.md)) | 15 min | le tre fonti e il loro ordine | perché il log viene per primo? |
| 5 | Park e altri, 2023, sezione 4 | 45 min | recenza, importanza, pertinenza e riflessioni | a quale dei tre punteggi corrisponde, nel vostro log, il campo `ESITO`? |

## Percorsi trasversali che passano da qui

- **Costruire un agente per la trascrizione** (moduli 7 → 8 → 9): un agente che lavora per più unità deve sapere che cosa conservare fra un'unità e l'altra; qui si progetta la sua memoria, e si scopre che il log ne è già il nucleo.
- **Misurare e fidarsi** (moduli 8 → 10): una misura vale quanto la memoria che la registra; una decisione che vive solo in una conversazione non è verificabile, una riga di log sì.

## Laboratorio 8.5 · Il verbale di una sessione

**Che cosa vi serve**: Python 3; facoltativamente Claude Code. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Copiate il programma in `compattazione.py` ed eseguitelo. La sessione è ricostruita per l'esercizio sui fatti delle note editoriali; il numero di riga del log è lasciato generico.

```python
# Compattare una sessione senza perdere le decisioni, e scriverle su file.
import json, tempfile
from pathlib import Path

# Una sessione di validazione dell'unità cc. 3v-4r (ricostruita per l'esercizio).
# Ogni turno ha un tipo: routine, proposta, DECISIONE, APERTO, FILE.
sessione = [
    ("routine",   "validate righe 1-5 di c. 3v, nessuna divergenza"),
    ("proposta",  "Gemini legge «segno» a c. 4r r. 10"),
    ("routine",   "validate righe 6-12 di c. 3v"),
    ("DECISIONE", "c. 4r r. 10: si conserva «segne», forma del testimone"),
    ("routine",   "validate righe 13-18 di c. 3v"),
    ("DECISIONE", "c. 4r r. 15: «fu» senza accento, si conserva accanto a «fù»"),
    ("proposta",  "tutte le passate leggono «fù» a c. 4r r. 15"),
    ("APERTO",    "il Prompt B v2.2 non descrive il richiamo che anticipa una parola intera"),
    ("routine",   "validate righe 1-9 di c. 4r"),
    ("FILE",      "aggiornato LOG_editoriale_AI.xlsx, righe A-0xx"),
    ("routine",   "validate righe 10-18 di c. 4r"),
    ("routine",   "prossimo passo: unità cc. 4v-5r con la stessa procedura"),
]
FATTI = ["segne", "fu» senza accento", "richiamo", "LOG_editoriale"]   # ciò che deve sopravvivere

def parole(testi):
    return sum(len(t.split()) for t in testi)

def compatta_ingenua(turni, tieni=3):
    """Riassunto 'generico': le prime quattro parole di ogni turno vecchio."""
    vecchi, recenti = turni[:-tieni], turni[-tieni:]
    riassunto = "RIASSUNTO: " + " / ".join(" ".join(t.split()[:4]) for _, t in vecchi)
    return [riassunto] + [t for _, t in recenti]

def compatta_strutturata(turni, tieni=3):
    """Riassunto con voci obbligatorie: le decisioni non si riassumono via."""
    vecchi, recenti = turni[:-tieni], turni[-tieni:]
    voci = {"DECISIONE": [], "APERTO": [], "FILE": []}
    for tipo, testo in vecchi:
        if tipo in voci:
            voci[tipo].append(testo)
    riassunto = (f"RIASSUNTO di {len(vecchi)} turni. "
                 + " ".join(f"{k}: {'; '.join(v) or '-'}." for k, v in voci.items()))
    return [riassunto] + [t for _, t in recenti]

print(f"sessione intera: {len(sessione)} turni, {parole(t for _, t in sessione)} parole")
for nome, f in [("ingenua", compatta_ingenua), ("strutturata", compatta_strutturata)]:
    c = f(sessione)
    testo = " ".join(c)
    salvi = [x for x in FATTI if x in testo]
    print(f"\ncompattazione {nome}: {parole(c)} parole, fatti salvati {len(salvi)}/{len(FATTI)}")
    print("  " + c[0])

# Memoria su file: ciò che deve durare oltre la sessione si scrive fuori dal contesto.
cartella = Path(tempfile.mkdtemp())
memoria = cartella / "memoria_unita_cc3v-4r.json"
voci = {"DECISIONE": [], "APERTO": [], "FILE": []}
for tipo, testo in sessione:
    if tipo in voci:
        voci[tipo].append(testo)
memoria.write_text(json.dumps(voci, ensure_ascii=False, indent=1), encoding="utf-8")

# ... la sessione finisce. Una sessione NUOVA parte dal file, non dalla conversazione.
riletta = json.loads(memoria.read_text(encoding="utf-8"))
print(f"\nnuova sessione: letto {memoria.name} ({len(memoria.read_text(encoding='utf-8'))} caratteri)")
for d in riletta["DECISIONE"]:
    print("  DECISIONE:", d)
```

Dovete ottenere:

```
sessione intera: 12 turni, 98 parole

compattazione ingenua: 64 parole, fatti salvati 1/4
  RIASSUNTO: validate righe 1-5 di / Gemini legge «segno» a / validate righe 6-12 di / c. 4r r. 10: / validate righe 13-18 di / c. 4r r. 15: / tutte le passate leggono / il Prompt B v2.2 / validate righe 1-9 di

compattazione strutturata: 62 parole, fatti salvati 4/4
  RIASSUNTO di 9 turni. DECISIONE: c. 4r r. 10: si conserva «segne», forma del testimone; c. 4r r. 15: «fu» senza accento, si conserva accanto a «fù». APERTO: il Prompt B v2.2 non descrive il richiamo che anticipa una parola intera. FILE: -.

nuova sessione: letto memoria_unita_cc3v-4r.json (305 caratteri)
  DECISIONE: c. 4r r. 10: si conserva «segne», forma del testimone
  DECISIONE: c. 4r r. 15: «fu» senza accento, si conserva accanto a «fù»
```

Domanda: la compattazione strutturata scrive `FILE: -`, eppure conta il fatto «LOG_editoriale» fra i salvati. Come mai?

<details><summary>Risposta</summary>

Il turno sul file aggiornato è il decimo di dodici, e quindi sta fra gli ultimi tre, che si conservano per intero. Fra i turni vecchi non c'è nessun file modificato, e la voce resta vuota. Il controllo dei fatti salvati guarda tutto il contesto compattato, riassunto più turni recenti.
</details>

### Passo 2. Una finestra più stretta

Cambiate `tieni=3` in `tieni=1` in entrambe le funzioni. Le righe della compattazione devono diventare:

```
compattazione ingenua: 64 parole, fatti salvati 1/4
  RIASSUNTO: validate righe 1-5 di / Gemini legge «segno» a / validate righe 6-12 di / c. 4r r. 10: / validate righe 13-18 di / c. 4r r. 15: / tutte le passate leggono / il Prompt B v2.2 / validate righe 1-9 di / aggiornato LOG_editoriale_AI.xlsx, righe A-0xx / validate righe 10-18 di

compattazione strutturata: 55 parole, fatti salvati 4/4
  RIASSUNTO di 11 turni. DECISIONE: c. 4r r. 10: si conserva «segne», forma del testimone; c. 4r r. 15: «fu» senza accento, si conserva accanto a «fù». APERTO: il Prompt B v2.2 non descrive il richiamo che anticipa una parola intera. FILE: aggiornato LOG_editoriale_AI.xlsx, righe A-0xx.
```

Domanda: quale delle due compattazioni dipende dal numero di turni recenti conservati?

<details><summary>Risposta</summary>

Nessuna delle due cambia il numero di fatti salvati, ma per ragioni diverse. La strutturata salva tutto per costruzione: ora il file aggiornato è fra i turni vecchi e finisce nella voce FILE. L'ingenua salva un solo fatto in entrambi i casi, e per caso: il nome del file cade nelle prime quattro parole del suo turno. Una compattazione affidabile non deve dipendere da coincidenze di questo tipo.
</details>

### Passo 3. Una decisione in più

Rimettete `tieni=3`. Aggiungete, subito dopo il primo turno della sessione, una nuova decisione:

```python
    ("DECISIONE", "c. 4r r. 17: «mesa», scempia del testimone, si conserva"),
```

e aggiungete `"mesa"` in testa alla lista `FATTI`. Dovete ottenere, fra l'altro:

```
sessione intera: 13 turni, 108 parole

compattazione ingenua: 69 parole, fatti salvati 1/5
...
compattazione strutturata: 72 parole, fatti salvati 5/5
```

e la nuova sessione deve rileggere tre decisioni, a cominciare da `c. 4r r. 17: «mesa», scempia del testimone, si conserva`. Domanda: che cosa succede alla lunghezza del riassunto strutturato man mano che le decisioni aumentano?

<details><summary>Risposta</summary>

Cresce con le decisioni: da 62 a 72 parole. È giusto così, perché le decisioni non sono rigenerabili. Ma significa anche che in una sessione molto lunga il riassunto strutturato diventa a sua volta pesante. È il momento di spostare le decisioni su file e lasciare nel riassunto solo il rimando: è ciò che fa il log.
</details>

### Passo 4. Allungare il riassunto ingenuo

Togliete la modifica del passo 3. Nella funzione `compatta_ingenua`, cambiate `t.split()[:4]` in `t.split()[:8]`. Dovete ottenere:

```
compattazione ingenua: 94 parole, fatti salvati 4/4
  RIASSUNTO: validate righe 1-5 di c. 3v, nessuna divergenza / Gemini legge «segno» a c. 4r r. 10 / validate righe 6-12 di c. 3v / c. 4r r. 10: si conserva «segne», forma / validate righe 13-18 di c. 3v / c. 4r r. 15: «fu» senza accento, si / tutte le passate leggono «fù» a c. 4r / il Prompt B v2.2 non descrive il richiamo / validate righe 1-9 di c. 4r
```

Domanda: quattro fatti su quattro. Perché non è una buona compattazione?

<details><summary>Risposta</summary>

Perché quasi non accorcia (94 parole contro 98) e perché mette sullo stesso piano le proposte sbagliate e le decisioni: `segno` accanto a `segne`, `fù` accanto a `fu`. Chi legge il riassunto deve capire da sé quale prevale. Il controllo «fatti salvati» non vede questo problema: misura la presenza, non l'assenza degli errori.
</details>

### Passo 5. Una compattazione vera

Se usate Claude Code, aprite una sessione nel repository del protocollo e lavorate per un po' su un'unità (per esempio, chiedete di confrontare le righe di due trascrizioni). Poi usate il comando `/compact` con un'istruzione costruita sulla tabella del livello 2, per esempio: «conserva unità e versioni, letture fissate con il luogo, decisioni normative, difetti del prompt, punti aperti, file modificati, prossimo passo; scarta le letture respinte». Confrontate il riassunto con quello che ottenete con un `/compact` senza istruzioni. Se non usate Claude Code, fate lo stesso in una chat: chiedete al modello di riassumere la conversazione, prima liberamente, poi con le vostre voci.

<details><summary>Che cosa osservare</summary>

Il riassunto senza istruzioni tende a raccontare la conversazione in ordine; quello con le voci tende a elencare i risultati. Controllate in entrambi se c'è qualche forma regolarizzata (`segno`, `fù`, `Collegio`) che nella conversazione era stata corretta: è il rischio del livello 2, il riassunto scritto da un modello che ha le sue attese. Se ne trovate una, avete la prova pratica del perché le decisioni devono stare nel log e non nel riassunto.
</details>
