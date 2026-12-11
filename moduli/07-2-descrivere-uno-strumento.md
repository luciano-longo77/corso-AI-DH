# Lezione 7.2 · Descrivere uno strumento: nome, descrizione, JSON Schema

**Parte**: Modulo 7 · Dal modello all'agente · lezione 2 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, 45 minuti · laboratorio, un'ora
**Percorsi**: P3, P4

## Dove eravamo rimasti

Nella lezione precedente abbiamo visto che il modello non esegue nulla. Scrive una richiesta, con un nome e degli argomenti, e un programma, l'harness, la esegue e gli rimette il risultato nel contesto. Abbiamo anche visto, quasi di passaggio, che prima di tutto questo c'è un momento di **dichiarazione**: chi scrive l'applicazione descrive al modello gli strumenti disponibili.

Oggi ci fermiamo su quel momento. È il più sottovalutato, ed è quello su cui voi, che di mestiere scrivete norme, avete più da dire. Perché descrivere uno strumento a un modello assomiglia moltissimo a scrivere una norma editoriale per un collaboratore che non vi può fare domande.

## Livello 1 · Essenziale

### Il collaboratore che non può chiedere

Immaginate di affidare a un collaboratore nuovo la revisione di una passata. Gli date un elenco di strumenti: il profilo del testimone, la Nota al testo, il registro delle decisioni. Ma il collaboratore ha una particolarità: non vi può fare domande. Mai. Può solo leggere quello che gli avete scritto, e poi agire.

Che cosa dovete scrivergli, per ciascuno strumento? Almeno tre cose.

- **Come si chiama.** Un nome che dica già qualcosa: `cerca_nel_profilo` è meglio di `strumento_2`.
- **A che cosa serve, e quando usarlo.** Non solo «cerca una forma nel profilo», ma anche «usalo quando una forma ti sembra irregolare, *prima* di proporre di correggerla». E, cosa che si dimentica sempre, **quando non usarlo**: «non usarlo per decidere la lezione».
- **Che cosa gli devi dare.** «Dammi la forma esattamente come compare nella passata, con accenti e maiuscole.»

Queste tre cose, per un modello, si chiamano **nome**, **descrizione** e **schema dei parametri**. Sono tutto ciò che il modello vede dello strumento. Il codice che c'è dietro, la funzione vera, il modello non lo vede mai.

### Perché la descrizione è un prompt

Rileggete la seconda conseguenza della lezione 7.1: il modello decide se usare uno strumento, e come, solo dalla descrizione. Ne segue una cosa che a prima vista sorprende: **la descrizione di uno strumento conta quanto il suo codice**. Uno strumento perfetto, descritto male, sarà usato male.

Pensate al Prompt B. Le note editoriali di A 31 lo dicono con una frase che potreste appendere al muro: «La variabilità al livello B non misura il modello: misura i buchi del prompt». Dove la norma è scritta, i modelli convergono; dove tace, divergono anche da sé stessi. Con gli strumenti vale lo stesso. Dove la descrizione dice quando usare lo strumento, il modello lo usa in modo prevedibile. Dove tace, il modello indovina.

E guardate un caso preciso. All'unità 6, il Prompt B v2.2 conteneva due elenchi in cui `Padri Predicatori` compariva sia fra i nomi comuni da minuscolare sia fra le denominazioni istituzionali. Il criterio della classe risolveva il conflitto, ma gli elenchi, letti da soli, no. Una delle passate di Claude si è fermata lì. Una descrizione di strumento con due frasi che si contraddicono produce esattamente lo stesso effetto: un modello che esita, o che sceglie a caso una delle due.

### Lo schema: il modulo prestampato

Passiamo alla terza parte, lo schema dei parametri. Qui c'è un'analogia che conoscete bene: il foglio di log.

Il vostro `LOG_editoriale_AI.xlsx` ha colonne con nomi fissi (`ID_ERRORE`, `LIVELLO`, `SEGMENTO`, `TIPO_ERRORE`, `FORMA_AI`...) e alcune colonne hanno un menu a tendina: non potete scrivere qualunque cosa in `LIVELLO`, solo `A` o `B`. Il file del repository che controlla i CSV lo dice espressamente: l'xlsx «conserva i menu a tendina che vincolano i campi a vocabolario chiuso».

Lo schema di uno strumento è la stessa cosa. Dice:

- quali campi ci sono (`forma`, `livello`);
- di che tipo è ciascuno (testo, numero intero, vero/falso);
- quali sono obbligatori (`forma` sì, `livello` no);
- se un campo ha un vocabolario chiuso (`livello` può essere solo `A` o `B`);
- se sono ammessi campi non previsti (di solito no).

Lo schema si scrive in un linguaggio standard che si chiama **JSON Schema**. JSON (JavaScript Object Notation) è un formato di testo per dati strutturati, con parentesi graffe e coppie «nome: valore»; JSON Schema è un modo, scritto anch'esso in JSON, di descrivere come deve essere fatto un oggetto JSON valido. Ecco lo schema del nostro strumento:

```json
{
  "type": "object",
  "properties": {
    "forma":   {"type": "string", "minLength": 1,
                "description": "La forma esattamente come compare nella passata, con accenti e maiuscole."},
    "livello": {"type": "string", "enum": ["A", "B"],
                "description": "A = diplomatico, B = interpretativo."}
  },
  "required": ["forma"],
  "additionalProperties": false
}
```

Leggetelo come leggereste l'intestazione di un foglio di log. «È un oggetto. Ha due campi: `forma`, testo non vuoto, e `livello`, che può valere solo `A` o `B`. `forma` è obbligatorio. Nient'altro è ammesso.»

Notate che anche ogni campo ha la sua piccola descrizione. Anche quella è prompt. «Con accenti e maiuscole» è un'istruzione: dice al modello di non scrivere `Fu` quando la passata ha `fù`.

### Lo schema serve due volte

Lo schema ha due destinatari, e conviene tenerli distinti.

Il primo è il **modello**. Lo schema gli dice come scrivere la richiesta. Un modello ben addestrato, vedendo `"enum": ["A", "B"]`, scriverà `"A"` e non `"diplomatico"`.

Il secondo è l'**harness**. Prima di eseguire, l'harness può controllare che la richiesta rispetti lo schema, e se non lo rispetta rifiutarla con un messaggio che spiega il perché. È come la validazione di un file TEI con `xmllint`: lo schema non impedisce di scrivere male, ma permette di accorgersene subito, prima che l'errore si propaghi.

Questo secondo uso è importante perché il modello, lo ricordate, genera gli argomenti token per token. Può sbagliare. Può scrivere `"parola"` invece di `"forma"`, perché la vostra domanda parlava di «parole». Uno schema rigoroso trasforma questi sbagli in errori visibili e correggibili.

### Verifica

<details><summary>Quali sono le tre cose che il modello vede di uno strumento?</summary>

Il nome, la descrizione in linguaggio naturale e lo schema dei parametri. Il codice della funzione non lo vede mai.
</details>

<details><summary>Perché una buona descrizione deve dire anche quando *non* usare lo strumento?</summary>

Perché il modello decide l'uso solo dalla descrizione. Senza un limite esplicito, tende a usare lo strumento anche dove non serve o dove è dannoso: per esempio a usare il profilo del testimone per decidere una lezione invece che per allargare le forme accettabili.
</details>

<details><summary>A che cosa corrisponde `"enum": ["A", "B"]` nel vostro foglio di log?</summary>

Ai menu a tendina che vincolano un campo a un vocabolario chiuso, come la colonna `LIVELLO`.
</details>

### Riepilogo in cinque righe

1. Di uno strumento il modello vede solo nome, descrizione e schema dei parametri.
2. La descrizione è un prompt: deve dire che cosa fa lo strumento, quando usarlo e quando no.
3. Lo schema, scritto in JSON Schema, fissa campi, tipi, obbligatorietà e vocabolari chiusi.
4. Lo schema guida il modello mentre scrive la richiesta e permette all'harness di validarla prima di eseguire.
5. Una descrizione ambigua o contraddittoria produce chiamate divergenti, come una norma ambigua produce normalizzazioni divergenti.

## Livello 2 · Approfondito

### Sei chiamate, un validatore

Nel laboratorio c'è un piccolo validatore scritto in Python, che capisce solo le parole chiave del nostro schema. Gli diamo sei chiamate, come potrebbe generarle un modello. Ecco che cosa risponde:

```
{"forma": "segne"}                         OK
{"forma": "segne", "livello": "A"}         OK
{"parola": "segne"}                        RIFIUTATA
                                            input: manca il campo obbligatorio 'forma'
                                            input: campo 'parola' non previsto; campi ammessi: ['forma', 'livello']
{"forma": "segne", "livello": "diplomatico"} RIFIUTATA
                                            input.livello: valore 'diplomatico' non ammesso; valori ammessi: ['A', 'B']
{"forma": ""}                              RIFIUTATA
                                            input.forma: stringa vuota
{"forma": 4}                               RIFIUTATA
                                            input.forma: atteso string, ricevuto int
```

Guardate i messaggi d'errore. Non dicono solo «errore». Dicono *che cosa* è sbagliato e *che cosa* sarebbe giusto: «campi ammessi: forma, livello», «valori ammessi: A, B». È la lezione del livello 2 di 7.1 applicata alla validazione. Un modello che riceve «valore 'diplomatico' non ammesso; valori ammessi: A, B» al passo successivo scrive `"A"`. Un modello che riceve solo «input non valido» deve indovinare.

### Che cosa succede senza `additionalProperties: false`

Nel laboratorio togliamo dallo schema la riga `"additionalProperties": false` e aggiungiamo una settima chiamata: `{"forma": "segne", "carta": "4r"}`. Il validatore la accetta. Con la riga al suo posto, la rifiuta: «campo 'carta' non previsto».

Sembra un dettaglio, ma pensateci. Il modello ha aggiunto `carta` perché pensava che servisse: forse voleva cercare `segne` *solo* a c. 4r. Lo strumento ignora silenziosamente il campo e cerca in tutto il profilo. Il modello riceve un risultato che crede filtrato per carta, e non lo è. Nessun errore, nessun segnale. È il tipo di sbaglio più pericoloso: quello che non si vede.

Uno schema chiuso trasforma questo sbaglio silenzioso in un errore esplicito. È la stessa logica per cui il diplomatico di A 31 marca `[?]` le lettere dubbie invece di sceglierne una: meglio un dubbio dichiarato che una certezza falsa.

### Il risultato vuoto: la frase più importante

Adesso il caso che, per un filologo, conta di più. Lo strumento `cerca_nel_profilo` contiene alcune voci prese dal profilo di A 31: `segne`, `mesa`, `Colleggio`, `perficione`, `fù` (15 attestazioni), `fu` (una sola, a c. 4r r. 15). Che cosa deve rispondere quando gli chiedete una forma che non c'è?

La risposta ingenua sarebbe: «nessun risultato». Ma provate a leggerla con gli occhi del modello. Ha trovato `segno` in una passata, cerca `segno` nel profilo, riceve «nessun risultato». Che cosa ne conclude? Con ogni probabilità, che la forma è insolita, o sbagliata. Esattamente il contrario di quello che il profilo vuole: il profilo dice di sé che «allarga ciò che accetti, non restringe ciò che leggi».

Per questo il nostro strumento risponde così:

```
Nessuna attestazione nel profilo per 'segno'. Il profilo copre solo frontespizio-c. 5r: l'assenza non indica che la forma sia un errore.
```

La seconda frase è essenziale. Dice al modello il perimetro dello strumento, e gli vieta l'inferenza più probabile e più sbagliata. In filologia lo chiamereste un argomento *ex silentio*: un modello, senza questa frase, lo farebbe spontaneamente.

C'è un altro dettaglio che il laboratorio fa emergere. Chiedete `Fù` con la maiuscola: la risposta è «nessuna attestazione». Lo strumento confronta le forme esattamente, come dice la descrizione del campo («con accenti e maiuscole»). È giusto o sbagliato? Dipende: per il livello A, dove le maiuscole del testimone si conservano, è giusto; per una ricerca di forme lessicali, sarebbe meglio ignorare le maiuscole. Non c'è una risposta unica, ma c'è un obbligo: **la descrizione deve dire quale scelta fa lo strumento**, perché il modello non può scoprirlo da solo.

### Nel vostro lavoro: tre strumenti per il protocollo

Proviamo a pensare a quali strumenti servirebbero a un agente che prepara il lavoro dell'editore su un'unità di A 31. Ne bastano tre per vedere i problemi.

| strumento | parametri | che cosa la descrizione deve dire |
|---|---|---|
| `leggi_passata` | `unita`, `passata` (enum: K1, K2) | che restituisce il testo così come il modello l'ha prodotto, non validato |
| `cerca_nel_profilo` | `forma` | che allarga le forme accettabili e non decide la lezione; che l'assenza non prova nulla |
| `proponi_riga_log` | `segmento`, `forma_ai`, `modello`, `tipo_errore` (enum del log) | che compila solo i campi descrittivi; che `CORREZIONE_UMANA`, `DECISIONE_EDITORIALE` ed `ESITO` non sono parametri |

Guardate l'ultima riga. Il modo più sicuro per impedire a un agente di compilare la decisione editoriale non è scrivergli «non compilare la decisione editoriale». È **non dargli un campo per farlo**. Lo schema non solo descrive che cosa lo strumento accetta: delimita che cosa l'agente *può* fare. È il principio P3 del protocollo («l'AI propone, l'editore dispone») tradotto in un JSON Schema.

### Verifica

<details><summary>Perché un validatore che risponde solo «input non valido» è peggio di uno che elenca i valori ammessi?</summary>

Perché il modello, al passo successivo, ha solo quel messaggio per correggersi. Se il messaggio elenca i campi e i valori ammessi, la correzione è immediata; altrimenti il modello deve indovinare, e può ripetere lo stesso errore.
</details>

<details><summary>Che cosa rischia uno strumento che ignora in silenzio un campo non previsto?</summary>

Di produrre un risultato diverso da quello che il modello crede di aver chiesto (per esempio non filtrato per carta), senza alcun segnale. Il modello ragiona su un'ipotesi falsa.
</details>

<details><summary>Come si impedisce, nel modo più robusto, che un agente compili `DECISIONE_EDITORIALE`?</summary>

Non mettendo quel campo fra i parametri dello strumento che scrive le righe del log. Un campo che non esiste nello schema non si può compilare.
</details>

## Livello 3 · Esperto

### JSON Schema in breve

JSON Schema è una specifica pubblica, sviluppata in versioni successive chiamate *draft*; la più recente di uso comune è nota come 2020-12. Le parole chiave che contano per gli strumenti sono poche:

- `type`: `object`, `string`, `integer`, `number`, `boolean`, `array`, `null`;
- `properties` e `required` per gli oggetti; `additionalProperties` per chiuderli;
- `enum` per i vocabolari chiusi, `const` per un valore unico;
- `minLength`, `maxLength`, `pattern` (un'espressione regolare) per le stringhe;
- `minimum`, `maximum` per i numeri; `items` per gli elenchi;
- `description` su ogni campo, che la specifica tratta come annotazione e i modelli trattano come istruzione.

Non tutte le API accettano tutte le parole chiave, e i vincoli complessi (per esempio `pattern` con espressioni elaborate) sono supportati in misura diversa dai diversi fornitori. Conviene schemi semplici e piatti: pochi campi, tipi elementari, vocabolari chiusi dove possibile.

### Due modi di garantire lo schema

Abbiamo visto al livello 3 di 7.1 che ci sono due strategie per avere argomenti validi. Riprendiamole con più precisione.

**Validare dopo.** Il modello genera liberamente; l'harness valida; se la richiesta non è valida, restituisce un errore e il modello riprova. È semplice e funziona con qualunque modello, ma costa un passo in più a ogni errore, e il passo in più rilegge tutto il contesto.

**Vincolare durante.** Lo schema viene tradotto in una grammatica, e a ogni passo di generazione i token che porterebbero a un JSON non conforme ricevono probabilità zero prima del campionamento. È la *generazione guidata* (in inglese *constrained decoding* o *guided generation*); un lavoro di riferimento è Willard e Louf, *Efficient Guided Generation for Large Language Models*, 2023, che mostra come compilare un'espressione regolare o uno schema in un automa che indica, per ogni stato, i token ammessi. Diversi fornitori offrono oggi una modalità rigorosa basata su questo principio, che garantisce argomenti conformi allo schema.

Attenzione però a che cosa garantisce la generazione guidata: la **forma**, non il **contenuto**. Garantisce che `livello` valga `A` o `B`; non garantisce che sia quello giusto. Garantisce che `forma` sia una stringa; non garantisce che sia la forma che compare davvero nella passata, con l'accento giusto. Per una disciplina come la vostra, dove l'errore tipico è proprio `fù` per `fu`, questa distinzione è tutto.

### Le descrizioni si progettano come interfacce

Nel resoconto di Anthropic *Building effective agents* (dicembre 2024), gli autori raccontano che, costruendo un agente per un banco di prova di programmazione, hanno speso più tempo a ottimizzare gli strumenti che il prompt generale. Un esempio: il modello sbagliava con percorsi di file relativi dopo essersi spostato di cartella, e il rimedio fu cambiare lo strumento perché richiedesse sempre percorsi assoluti. Lo chiamano, con un termine preso dall'ingegneria giapponese, *poka-yoke*: progettare l'interfaccia in modo che l'errore sia difficile da commettere. Il lavoro su SWE-agent (Yang e altri, 2024) ha dato a questa idea un nome, **interfaccia agente-computer** (*agent-computer interface*), e ha mostrato che cambiare solo gli strumenti, a parità di modello, cambia in modo sensibile i risultati.

Per voi la traduzione è immediata: la scelta di `enum: ["K1", "K2"]` invece di un campo libero, il messaggio d'errore che elenca i valori ammessi, il campo `DECISIONE_EDITORIALE` assente dallo schema, sono tutti dispositivi *poka-yoke*.

### Letture del livello 3

- [JSON Schema, *JSON Schema reference*](https://json-schema.org/understanding-json-schema/reference) (la guida un tempo intitolata *Understanding JSON Schema*), pagine sui tipi e sugli oggetti.
- [Anthropic, *Building effective agents*](https://www.anthropic.com/engineering/building-effective-agents), 2024, appendice 2 sulla progettazione degli strumenti.
- Yang e altri, *SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering*, 2024.
- Willard e Louf, *Efficient Guided Generation for Large Language Models*, 2023.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | [*JSON Schema reference*](https://json-schema.org/understanding-json-schema/reference), pagine «Type-specific keywords», «object», «Enumerated and constant values» | 45 min | gli esempi di oggetti validi e non validi | come scrivereste lo schema di una riga del vostro log? |
| 2 | [Anthropic, *Building effective agents*](https://www.anthropic.com/engineering/building-effective-agents), appendice 2 | 30 min | i consigli sulle descrizioni e l'esempio dei percorsi assoluti | quale strumento del protocollo ha più bisogno di un dispositivo *poka-yoke*? |
| 3 | [Documentazione Anthropic sulla definizione degli strumenti](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools), sezione «Best practices for tool definitions» | 30 min | che cosa raccomanda di mettere nella descrizione | la vostra descrizione di `cerca_nel_profilo` rispetta quelle raccomandazioni? |
| 4 | Yang e altri, *SWE-agent*, 2024, sezione sull'interfaccia | 60 min | come sono stati riprogettati i comandi per leggere e modificare file | quali scelte di progetto riducono gli errori dell'agente senza cambiare il modello? |
| 5 | Il profilo del testimone di A 31, sezione «Come si usa questo profilo» | 20 min | la regola d'uso | come tradurreste quella regola nella descrizione di uno strumento? |

## Percorsi trasversali che passano da qui

- **Costruire un agente per la trascrizione** (moduli 7 → 8 → 9): gli strumenti sono la superficie con cui l'agente tocca il vostro materiale; qui si impara a progettarli.
- **Misurare e fidarsi** (moduli 7 → 10): uno schema rigoroso è il primo controllo automatico su ciò che l'agente fa, e i messaggi di validazione sono dati misurabili (quante chiamate rifiutate, di che tipo).

## Laboratorio 7.2 · Uno schema, un validatore, un risultato vuoto

**Che cosa vi serve**: Python 3, nient'altro. **Tempo**: un'ora.

### Passo 1. Eseguite il validatore

Copiate il programma in `schema.py` ed eseguitelo.

```python
# Lezione 7.2 - Uno strumento descritto con JSON Schema, e un validatore minimo.
# Il validatore copre solo le parole chiave usate qui (type, properties, required,
# enum, minLength, additionalProperties): i validatori veri coprono tutto lo standard.
import json

SCHEMA = {
    "type": "object",
    "properties": {
        "forma": {"type": "string", "minLength": 1,
                  "description": "La forma esattamente come compare nella passata, con accenti e maiuscole."},
        "livello": {"type": "string", "enum": ["A", "B"],
                    "description": "A = diplomatico, B = interpretativo."},
    },
    "required": ["forma"],
    "additionalProperties": False,
}

TIPI = {"string": str, "integer": int, "object": dict, "boolean": bool}

def valida(dati, schema, percorso="input"):
    """Restituisce una lista di errori in italiano; lista vuota = chiamata valida."""
    errori = []
    tipo = TIPI[schema["type"]]
    if not isinstance(dati, tipo) or (tipo is int and isinstance(dati, bool)):
        return [f"{percorso}: atteso {schema['type']}, ricevuto {type(dati).__name__}"]
    if "enum" in schema and dati not in schema["enum"]:
        errori.append(f"{percorso}: valore {dati!r} non ammesso; valori ammessi: {schema['enum']}")
    if "minLength" in schema and len(dati) < schema["minLength"]:
        errori.append(f"{percorso}: stringa vuota")
    if tipo is dict:
        for campo in schema.get("required", []):
            if campo not in dati:
                errori.append(f"{percorso}: manca il campo obbligatorio '{campo}'")
        for campo, valore in dati.items():
            if campo in schema["properties"]:
                errori += valida(valore, schema["properties"][campo], f"{percorso}.{campo}")
            elif schema.get("additionalProperties") is False:
                errori.append(f"{percorso}: campo '{campo}' non previsto; campi ammessi: {list(schema['properties'])}")
    return errori

# Alcune chiamate, come potrebbe generarle un modello.
CHIAMATE = [
    {"forma": "segne"},
    {"forma": "segne", "livello": "A"},
    {"parola": "segne"},
    {"forma": "segne", "livello": "diplomatico"},
    {"forma": ""},
    {"forma": 4},
]
for c in CHIAMATE:
    errori = valida(c, SCHEMA)
    print(json.dumps(c, ensure_ascii=False).ljust(42), "OK" if not errori else "RIFIUTATA")
    for e in errori:
        print(" " * 44 + e)
```

L'output deve essere quello riportato al livello 2 (due chiamate accettate, quattro rifiutate). Domanda: la terza chiamata riceve due errori. Sono entrambi utili al modello?

<details><summary>Risposta</summary>

Sì, e si completano. Il primo dice che manca `forma`; il secondo dice che `parola` non è previsto ed elenca i campi ammessi. Insieme suggeriscono la correzione esatta: rinominare `parola` in `forma`.
</details>

### Passo 2. Aprite lo schema

Togliete la riga `"additionalProperties": False,` e aggiungete in fondo a `CHIAMATE` la riga `{"forma": "segne", "carta": "4r"},`. Eseguite: l'ultima chiamata risulta `OK`. Rimettete `"additionalProperties": False,` e rieseguite: ora è

```
{"forma": "segne", "carta": "4r"}          RIFIUTATA
                                            input: campo 'carta' non previsto; campi ammessi: ['forma', 'livello']
```

Domanda: con lo schema aperto, che cosa avrebbe creduto il modello del risultato?

<details><summary>Risposta</summary>

Di aver ottenuto le attestazioni di `segne` filtrate per c. 4r, mentre lo strumento, ignorando `carta`, avrebbe cercato in tutto il profilo. Un errore silenzioso, che lo schema chiuso rende esplicito.
</details>

### Passo 3. Aggiungete lo strumento vero

In fondo al programma (lasciando la chiamata con `carta` in `CHIAMATE`) aggiungete:

```python
# --- Passo 3: lo strumento vero, con dati presi dal profilo del testimone.
PROFILO = {  # estratto da profili/BCP-2-Qq-A-31.md
    "fù": "15 attestazioni, ricorrente in tutto il tratto",
    "fu": "1 attestazione, c. 4r r. 15",
    "segne": "1 attestazione, c. 4r r. 10: forma medio-dialettale fissata dall'editore, non errore per 'segno'",
    "mesa": "1 attestazione, c. 4r r. 17: scempia per geminata",
    "Colleggio": "1 attestazione, c. 5r r. 1: geminata",
    "perficione": "1 attestazione, c. 5r r. 5: conservata anche al livello B",
}

def cerca_nel_profilo(forma, livello="A"):
    if forma in PROFILO:
        return f"'{forma}': {PROFILO[forma]}."
    return (f"Nessuna attestazione nel profilo per '{forma}'. Il profilo copre solo "
            f"frontespizio-c. 5r: l'assenza non indica che la forma sia un errore.")

print()
for c in CHIAMATE:
    if not valida(c, SCHEMA):
        print(f"cerca_nel_profilo({c}) -> {cerca_nel_profilo(**c)}")
for forma in ["segno", "Fù"]:
    print(f"cerca_nel_profilo({{'forma': '{forma}'}}) -> {cerca_nel_profilo(forma)}")
```

Le ultime quattro righe dell'output devono essere:

```
cerca_nel_profilo({'forma': 'segne'}) -> 'segne': 1 attestazione, c. 4r r. 10: forma medio-dialettale fissata dall'editore, non errore per 'segno'.
cerca_nel_profilo({'forma': 'segne', 'livello': 'A'}) -> 'segne': 1 attestazione, c. 4r r. 10: forma medio-dialettale fissata dall'editore, non errore per 'segno'.
cerca_nel_profilo({'forma': 'segno'}) -> Nessuna attestazione nel profilo per 'segno'. Il profilo copre solo frontespizio-c. 5r: l'assenza non indica che la forma sia un errore.
cerca_nel_profilo({'forma': 'Fù'}) -> Nessuna attestazione nel profilo per 'Fù'. Il profilo copre solo frontespizio-c. 5r: l'assenza non indica che la forma sia un errore.
```

Notate che la chiamata con `carta` non viene eseguita: lo schema l'ha fermata prima. Domanda: perché è importante che la validazione venga *prima* dell'esecuzione?

<details><summary>Risposta</summary>

Perché una chiamata non valida, eseguita lo stesso, può produrre un risultato fuorviante (come quello non filtrato per carta) o, con strumenti che modificano dati, un danno. La validazione preventiva ferma l'errore quando costa ancora poco.
</details>

### Passo 4. Il caso `Fù`

Il profilo registra `fù`, minuscolo. La chiamata con `Fù` maiuscolo riceve «nessuna attestazione». Decidete voi: lo strumento deve ignorare le maiuscole? Scrivete, in una frase, come cambiereste la descrizione del campo `forma` per rendere esplicita la vostra scelta.

<details><summary>Una possibile soluzione</summary>

Se lo strumento serve al livello A, dove le maiuscole del testimone si conservano, il confronto esatto è giusto, e la descrizione può dire: «Il confronto è esatto: `Fù` e `fù` sono forme diverse; per cercare entrambe, fai due chiamate». Se invece lo strumento serve a riconoscere forme lessicali, si confronta in minuscolo e la descrizione lo dichiara. L'errore sarebbe non dirlo.
</details>

### Passo 5. Scrivete la descrizione completa

Scrivete, in JSON, la definizione completa di `cerca_nel_profilo` (nome, descrizione, `input_schema`) per un agente che lavora su A 31. La descrizione deve dire in non più di tre frasi: che cosa fa lo strumento, quando usarlo, quando non usarlo. Confrontatela poi con la regola d'uso del profilo.

<details><summary>Una possibile soluzione</summary>

```json
{
  "name": "cerca_nel_profilo",
  "description": "Cerca una forma grafica nel profilo del testimone BCP 2 Qq A 31 e restituisce le attestazioni con carta e riga. Usalo quando una forma di una passata ti sembra irregolare, prima di proporre di correggerla. Non usarlo per decidere la lezione: il profilo allarga ciò che accetti, non sostituisce la lettura dell'immagine.",
  "input_schema": {
    "type": "object",
    "properties": {
      "forma": {"type": "string", "minLength": 1,
                "description": "La forma esattamente come compare nella passata, con accenti e maiuscole. Il confronto è esatto."}
    },
    "required": ["forma"],
    "additionalProperties": false
  }
}
```

La terza frase della descrizione è la regola d'uso del profilo, quasi alla lettera: «allarga ciò che accetti, non restringe ciò che leggi».
</details>
