# Lezione 7.4 · ReAct: pensare, agire, osservare

**Parte**: Modulo 7 · Dal modello all'agente · lezione 4 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, 45 minuti · laboratorio, un'ora
**Percorsi**: P3, P1

## Dove eravamo rimasti

Nella lezione precedente abbiamo costruito un agente completo: strumenti, contesto che cresce, limite di passi, risposta finale. Ma abbiamo anche visto il suo difetto più grave. Il nostro «modello» finto decideva contando i risultati, senza leggerli. Quando gli abbiamo fatto chiedere una passata inesistente, ha ricevuto un errore chiarissimo («passate disponibili: K1, K2») e lo ha ignorato. Alla fine ha impacchettato un errore di Python in una risposta dall'aria compiuta.

Un agente utile deve fare il contrario: leggere ogni osservazione, chiedersi che cosa significa per il compito, e cambiare piano se serve. Oggi vediamo lo schema che ha reso esplicito questo comportamento. Si chiama **ReAct**, dall'inglese *Reasoning and Acting*, ragionare e agire. È una delle idee più influenti nella storia breve degli agenti, ed è anche una delle più semplici.

## Livello 1 · Essenziale

### Due modi di sbagliare

Partiamo da un caso costruito, ma del tutto plausibile. Siete al lotto 2 di A 31, su una carta non ancora trascritta, diciamo c. 6r. Due passate divergono su una riga: una ha «diede segno di grande», l'altra «diede segne di grande». Che cosa fate?

Ci sono due modi di sbagliare, opposti fra loro.

**Il primo è ragionare senza guardare.** «La forma attesa in italiano è *segno*. *Segne* sarà un errore di una delle passate. Lezione: *segno*.» È un ragionamento ordinato, perfino convincente. Ed è sbagliato, perché non ha consultato niente. Chi conosce A 31 sa che `segne` è una forma della mano, fissata dall'editore sull'originale a c. 4r. Questo modo di sbagliare lo conoscete benissimo: è la **regolarizzazione verso il previsto**, quella che le note editoriali descrivono per `fù` al posto di `fu`. Il modello «non è incerto: è sicuro, e completa la forma attesa».

**Il secondo è agire senza pensare.** Leggere la prima passata, leggere la seconda, consultare il profilo, rileggere, aprire la Nota al testo... e alla fine consegnare un mucchio di risultati senza averli messi in relazione. Oppure, peggio: eseguire un piano fisso anche quando il primo passo è fallito.

Un buon filologo fa una cosa diversa da entrambi. Alterna. Pensa («queste due passate divergono: prima di concludere, guardo se `segne` è attestata»), agisce (consulta il profilo), osserva («è attestata, come forma medio-dialettale»), e ripensa («allora non posso trattarla come errore: segnalo all'editore»). Ogni pensiero prepara un'azione; ogni osservazione corregge il pensiero.

### Lo schema in tre parole

ReAct formalizza questa alternanza. La traccia di un agente ReAct è una sequenza di tre tipi di passo:

- **Pensiero** (in inglese *Thought*): il modello scrive, in linguaggio naturale, che cosa ha capito e che cosa intende fare.
- **Azione** (*Action*): il modello chiede uno strumento, con i suoi argomenti.
- **Osservazione** (*Observation*): il risultato dello strumento, che l'harness rimette nel contesto.

E si ripete: pensiero, azione, osservazione, pensiero, azione, osservazione... fino a una risposta finale.

Rispetto al ciclo della lezione 7.3 cambia una sola cosa: prima di ogni azione il modello scrive un pensiero. Sembra poco. Ma quel pensiero ha due effetti.

Il primo effetto è sul **modello**. Il pensiero entra nel contesto, e quindi condiziona la generazione successiva. Un modello che ha appena scritto «l'errore elenca K1 e K2: correggo il piano» ha, nel suo contesto, un'istruzione che si è dato da solo. È lo stesso meccanismo per cui far ragionare un modello per passi, scrivendo i passaggi intermedi (in inglese *chain-of-thought*, catena di pensiero), ne migliora spesso le risposte: ogni token scritto diventa contesto per i token successivi.

Il secondo effetto è su **di voi**. Il pensiero è leggibile. Se l'agente sbaglia, potete vedere *dove* ha preso la strada sbagliata. Senza pensieri, vedreste solo una sequenza di chiamate e una risposta.

### Una traccia, letta insieme

Nel laboratorio c'è un programma che mette a confronto tre «politiche» sullo stesso compito: solo ragionamento, solo azioni, e ReAct. Le politiche sono scritte a mano, come il modello finto della lezione 7.3: servono a vedere la *forma* delle tracce, non a misurare un modello vero. Ecco la traccia ReAct:

```
Pensiero   Prima leggo le due passate. Provo con il nome del modello.
Azione     leggi_passata({"nome": "Claude"})
Osserv.    ERRORE: nessuna passata 'Claude'. Passate disponibili: K1 (Gemini), K2 (Claude)
Pensiero   I nomi non sono quelli dei modelli: l'errore elenca K1 e K2. Correggo il piano.
Azione     leggi_passata({"nome": "K1"})
Osserv.    diede segno di grande
Pensiero   Ho la prima passata. Leggo la seconda.
Azione     leggi_passata({"nome": "K2"})
Osserv.    diede segne di grande
Pensiero   Divergono su segno/segne. Prima di pensare a un errore, cerco 'segne' nel profilo.
Azione     cerca_nel_profilo({"forma": "segne"})
Osserv.    'segne': 1 attestazione, c. 4r r. 10: forma medio-dialettale fissata dall'editore, non errore per 'segno'
Pensiero   'segne' è una forma del testimone. Non scelgo io: preparo la scheda per l'editore.
RISPOSTA   Riga divergente: segno (K1, Gemini) / segne (K2, Claude). 'segne' è attestata nel testimone (c. 4r r. 10) come forma medio-dialettale. Da verificare sull'immagine.
```

Leggetela come leggereste il quaderno di lavoro di un collaboratore. C'è un primo tentativo sbagliato: l'agente prova a chiamare la passata con il nome del modello. L'osservazione lo smentisce, e il pensiero successivo ne prende atto e corregge il piano. Poi l'agente legge le passate e, solo dopo aver visto la divergenza, decide di consultare il profilo. Infine, il pensiero più importante: «Non scelgo io». L'osservazione del profilo non viene usata per decidere la lezione, ma per qualificarla.

Confrontatela con le altre due tracce. La politica che solo ragiona risponde «Lezione: *segno*» in due passi, senza usare strumenti: rapida, sicura, sbagliata. La politica che solo agisce chiama due volte lo strumento con i nomi dei modelli, riceve due volte lo stesso errore, e consegna come risposta finale i due messaggi d'errore incollati insieme.

### Perché funziona: il pensiero come ponte

Il ragionamento da solo ha un difetto preciso: **non ha accesso ai fatti**. Può solo attingere a ciò che il modello ha imparato nell'addestramento, cioè, per una forma come `segne`, alla lingua standard. È così che nasce la regolarizzazione: in assenza di fatti, vince il previsto.

Le azioni da sole hanno il difetto opposto: **portano fatti, ma nessuno li interpreta**. Un errore resta un errore, un'attestazione resta un'attestazione, e nessuno si chiede che cosa cambia per il compito.

Il pensiero fa da ponte. Trasforma un'osservazione («passate disponibili: K1, K2») in una decisione («correggo il piano»), e un'intenzione («voglio sapere se `segne` è un errore») in un'azione precisa («cerco `segne` nel profilo»). È l'alternanza, non l'una o l'altra cosa, a fare la differenza.

### Verifica

<details><summary>Quali sono i tre tipi di passo di una traccia ReAct?</summary>

Pensiero (il modello scrive che cosa ha capito e che cosa intende fare), azione (la richiesta di uno strumento), osservazione (il risultato dello strumento rimesso nel contesto).
</details>

<details><summary>Perché il ragionamento senza strumenti tende a regolarizzare?</summary>

Perché non ha accesso a fatti esterni: può attingere solo a ciò che il modello ha appreso, cioè alle forme più frequenti. In assenza di un'osservazione contraria, vince la forma attesa.
</details>

<details><summary>Che cosa guadagnate voi, come editori, dal fatto che i pensieri siano scritti?</summary>

Potete leggere la traccia e vedere dove l'agente ha preso una decisione, e su quale osservazione l'ha basata. Gli errori diventano ispezionabili, come le decisioni registrate nel registro N7, N8, N9.
</details>

### Riepilogo in cinque righe

1. ReAct alterna pensieri, azioni e osservazioni, fino a una risposta finale.
2. Il pensiero entra nel contesto e guida l'azione successiva; l'osservazione corregge il pensiero.
3. Solo ragionamento: niente fatti, e vince la forma prevista. Solo azioni: fatti senza interpretazione.
4. L'alternanza permette di cambiare piano quando un'osservazione smentisce un'ipotesi.
5. I pensieri scritti rendono la traccia leggibile e gli errori ispezionabili.

## Livello 2 · Approfondito

### Che cosa succede quando l'osservazione è povera

Nel laboratorio facciamo una prova: lo strumento `leggi_passata`, invece di rispondere «nessuna passata 'Claude'. Passate disponibili: K1 (Gemini), K2 (Claude)», risponde solo «ERRORE». La traccia ReAct diventa:

```
Pensiero   Prima leggo le due passate. Provo con il nome del modello.
Azione     leggi_passata({"nome": "Claude"})
Osserv.    ERRORE
RISPOSTA   Non so come si chiamano le passate e lo strumento non lo dice: chiedo all'editore.
```

La nostra politica, in questo caso, fa la cosa più onesta: si ferma e chiede. Un modello vero potrebbe fare di peggio, cioè tentare nomi a caso («passata1», «A», «prima»), consumando passi e contesto. Ma la lezione è la stessa in entrambi i casi: **ReAct non crea informazione, la usa**. Un pensiero può correggere il piano solo se l'osservazione contiene qualcosa da cui correggerlo. Tutto quello che abbiamo detto nelle lezioni 7.1 e 7.2 sui messaggi d'errore diventa qui decisivo: un messaggio che elenca i valori ammessi è ciò che permette al pensiero di fare il suo lavoro.

### Quando il profilo tace

Seconda prova: svuotiamo il profilo. Ora `cerca_nel_profilo` risponde «nessuna attestazione per 'segne' nel profilo (che copre solo frontespizio-c. 5r): l'assenza non prova nulla». La fine della traccia diventa:

```
Pensiero   Nessuna attestazione, ma l'assenza non prova nulla. Segnalo la divergenza senza preferenze.
RISPOSTA   Riga divergente: segno (K1) / segne (K2). Nessun dato nel profilo. Da verificare sull'immagine.
```

Osservate il pensiero: «l'assenza non prova nulla». Non è un'intuizione del modello: è una frase copiata dall'osservazione, che a sua volta l'abbiamo scritta noi nella descrizione del risultato vuoto (lezione 7.2). La catena è questa: voi scrivete il messaggio dello strumento; il messaggio entra nel pensiero; il pensiero guida la risposta. Ecco perché il risultato vuoto merita tanta cura. Senza quella frase, il pensiero più probabile sarebbe stato «nessuna attestazione: `segne` è probabilmente un errore».

### Il costo dell'alternanza

ReAct non è gratis. La nostra traccia ReAct ha richiesto 10 passi del modello e 4 strumenti; quella del solo ragionamento, 2 passi e nessuno strumento. Nei modelli veri, pensiero e azione si producono di solito nella stessa chiamata (il modello scrive il pensiero e poi, nello stesso turno, la richiesta), quindi le chiamate al modello sono meno dei passi elencati. Ma ogni pensiero è testo generato, ed entra nel contesto, che come sapete viene riletto a ogni giro.

Il compromesso è chiaro: ReAct spende più token per sbagliare meno. Per compiti brevi e prevedibili, il guadagno può non valere la spesa. Per compiti in cui un'osservazione può smentire l'ipotesi iniziale, come la nostra divergenza su `segne`, vale quasi sempre.

### Nel vostro lavoro: il pensiero come registro

C'è un parallelo preciso con il vostro protocollo, e vale la pena renderlo esplicito. Il Prompt B chiede al modello due blocchi: il testo e il **registro**, una riga per ogni intervento contestabile, con classe, carta, forma, e «motivo in una riga». Il registro non serve al modello per produrre il testo: serve a voi per ispezionarlo. Le note editoriali lo dicono a proposito di N7, N8 e N9: si registra «ciò che non è rigenerabile», perché dal testo normalizzato non si risale alla decisione.

I pensieri di ReAct sono la stessa cosa, applicata alle azioni invece che alle normalizzazioni. Dalla sola sequenza di chiamate non si risale al *perché* l'agente ha consultato il profilo. Dal pensiero sì. Un agente per il protocollo dovrebbe quindi conservare la traccia completa, pensieri compresi, come si conserva il registro: non per il modello, ma per l'editore che verifica.

C'è però una cautela, che riprenderemo al livello 3: il pensiero è *ciò che il modello scrive di star facendo*, non necessariamente ciò che lo ha portato all'azione. Come un registro che dicesse «virgola introdotta davanti all'apposizione» per un intervento fatto in realtà per abitudine. Si legge, si usa, ma si controlla.

### Verifica

<details><summary>Perché ReAct non aiuta quando lo strumento risponde solo «ERRORE»?</summary>

Perché il pensiero può correggere il piano solo usando informazioni contenute nell'osservazione. Un errore senza contenuto non dice che cosa cambiare.
</details>

<details><summary>Da dove viene, nella traccia con il profilo vuoto, il pensiero «l'assenza non prova nulla»?</summary>

Dal messaggio dello strumento, che lo dice esplicitamente. Il pensiero lo riprende. Senza quella frase nel messaggio, il modello tenderebbe a trattare l'assenza come prova di errore.
</details>

<details><summary>Che cosa hanno in comune i pensieri di ReAct e il registro del Prompt B?</summary>

Entrambi rendono ispezionabili decisioni che dal solo risultato non si ricostruirebbero: il registro le normalizzazioni contestabili, i pensieri le scelte di azione dell'agente.
</details>

## Livello 3 · Esperto

### Il lavoro originale

ReAct è stato proposto da Shunyu Yao e colleghi (Princeton e Google) nel 2022, e pubblicato a ICLR 2023. L'idea era di dare a un modello, nel prompt, uno o pochi esempi di tracce con pensieri, azioni e osservazioni intrecciati, e lasciargli continuare la sequenza su un compito nuovo. Nessun addestramento specifico: solo esempi nel contesto.

Gli autori lo hanno valutato su due famiglie di compiti. Su compiti di domanda e risposta che richiedono più fatti (HotpotQA) e di verifica di affermazioni (FEVER), il modello poteva usare un'interfaccia minima a Wikipedia con tre azioni: cercare una voce, cercare una stringa dentro la voce, terminare. Su compiti decisionali in ambienti testuali (ALFWorld, un ambiente domestico simulato, e WebShop, un negozio online simulato), le azioni erano quelle dell'ambiente. Nell'abstract riportano che, su ALFWorld e WebShop, ReAct superava metodi di apprendimento per imitazione e per rinforzo di 34 e 10 punti percentuali assoluti di tasso di successo, con solo uno o due esempi nel prompt.

L'analisi degli errori è la parte più utile per voi. Confrontando ReAct con il solo ragionamento a catena (*chain-of-thought*, Wei e altri, 2022), gli autori trovano che il secondo fallisce soprattutto per **allucinazione di fatti**: senza strumenti, inventa. ReAct allucina molto meno, ma ha un difetto suo: a volte **ripete** gli stessi pensieri e le stesse azioni senza uscirne, oppure viene sviato da risultati di ricerca poco informativi. Sono esattamente i due fallimenti che vedremo nelle prossime due lezioni: il ciclo che non si ferma e l'osservazione povera.

### Da schema di prompt a comportamento appreso

Nel 2022 ReAct era una tecnica di prompt: si scriveva «Thought:», «Action:», «Observation:» negli esempi, e il modello imitava. Nei modelli attuali l'alternanza è diventata il comportamento di base, appreso nel post-training. I pensieri non sono più righe che cominciano con «Thought:», ma spesso un **blocco di ragionamento** separato dalla risposta visibile (quello che le API chiamano *thinking*), e in molti modelli il ragionamento può avvenire *fra* una chiamata di strumento e l'altra, non solo all'inizio. La struttura logica è la stessa di ReAct: ragionamento, azione, osservazione, ragionamento.

### Il pensiero è fedele?

Una domanda di ricerca aperta riguarda la **fedeltà** (*faithfulness*) del ragionamento scritto: il pensiero che il modello scrive descrive davvero il processo che ha prodotto l'azione? Diversi studi hanno mostrato casi in cui non è così: modelli che arrivano a una risposta influenzati da un indizio nel prompt e poi scrivono una giustificazione che non lo menziona (per esempio Turpin e altri, *Language Models Don't Always Say What They Think*, 2023). Per un editore la conseguenza è pratica: la traccia è un documento prezioso, ma è una *testimonianza* del modello su sé stesso, non una registrazione del suo funzionamento. Si verifica sulle osservazioni, che sono fatti dell'harness, non sui pensieri.

### Letture del livello 3

- Yao e altri, [*ReAct: Synergizing Reasoning and Acting in Language Models*](https://arxiv.org/abs/2210.03629), 2022: sezioni 3 (HotpotQA e FEVER, con l'analisi degli errori) e 4 (ALFWorld e WebShop).
- Wei e altri, *Chain-of-Thought Prompting Elicits Reasoning in Large Language Models*, 2022.
- Turpin e altri, *Language Models Don't Always Say What They Think: Unfaithful Explanations in Chain-of-Thought Prompting*, 2023.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Il programma del laboratorio, con le tre politiche | 30 min | le differenze fra le tre tracce | quale delle tre politiche somiglia di più al vostro modo di lavorare su una divergenza? |
| 2 | Yao e altri, [*ReAct*](https://arxiv.org/abs/2210.03629), figura 1 e sezione 1 | 30 min | le quattro colonne della figura (standard, solo ragionamento, solo azione, ReAct) | in quale colonna compare un'allucinazione, e perché? |
| 3 | Yao e altri, *ReAct*, sezione 3, analisi degli errori | 45 min | le categorie di errore e la loro frequenza | quale categoria di errore di ReAct vi preoccuperebbe di più su A 31? |
| 4 | [Lilian Weng, *LLM Powered Autonomous Agents*](https://lilianweng.github.io/posts/2023-06-23-agent/), sezione sulla pianificazione | 30 min | ReAct accanto a Reflexion e alle altre tecniche | che cosa aggiunge Reflexion a ReAct? |
| 5 | Le note editoriali di A 31, sezione «Due meccanismi d'errore distinti» | 20 min | oscillazione paleografica e regolarizzazione verso il previsto | quale dei due meccanismi un agente ReAct con il profilo può intercettare, e quale no? |

## Percorsi trasversali che passano da qui

- **Costruire un agente per la trascrizione** (moduli 7 → 8 → 9): ReAct è lo schema di comportamento che rende un ciclo capace di correggersi.
- **Capire perché il modello regolarizza e allucina** (moduli 5 → 6 → 7 → 12): la traccia «solo ragionamento» è la regolarizzazione verso il previsto vista dall'interno di un agente; gli strumenti sono uno dei rimedi, a patto che restituiscano fatti.

## Laboratorio 7.4 · Tre tracce sullo stesso compito

**Che cosa vi serve**: Python 3, nient'altro. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Copiate il programma in `react.py` ed eseguitelo.

```python
# Lezione 7.4 - Tre modi di affrontare lo stesso compito: solo ragionamento,
# solo azioni, ReAct (ragionamento e azioni alternati). Le "politiche" sono scritte
# a mano: servono a vedere la FORMA delle tracce, non a misurare un modello.
# Caso COSTRUITO: una riga di una carta non ancora trascritta (c. 6r) su cui due
# passate divergono fra "segno" e "segne".
import json, re

PASSATE = {"K1": "diede segno di grande", "K2": "diede segne di grande"}
ETICHETTE = {"K1": "Gemini", "K2": "Claude"}
PROFILO = {"segne": "1 attestazione, c. 4r r. 10: forma medio-dialettale fissata dall'editore, non errore per 'segno'"}

def leggi_passata(nome):
    if nome not in PASSATE:
        elenco = ", ".join(f"{k} ({v})" for k, v in ETICHETTE.items())
        return f"ERRORE: nessuna passata '{nome}'. Passate disponibili: {elenco}"
    return PASSATE[nome]

def cerca_nel_profilo(forma):
    if forma in PROFILO:
        return f"'{forma}': {PROFILO[forma]}"
    return f"nessuna attestazione per '{forma}' nel profilo (che copre solo frontespizio-c. 5r): l'assenza non prova nulla"

STRUMENTI = {"leggi_passata": leggi_passata, "cerca_nel_profilo": cerca_nel_profilo}

def solo_ragionamento(storia):
    return [("pensiero", "La forma attesa in italiano è 'segno'; 'segne' sarà un errore di una passata."),
            ("fine", "Lezione: 'segno'.")][len(storia)]

def solo_azioni(storia):
    piano = [("azione", ("leggi_passata", {"nome": "Claude"})),
             ("azione", ("leggi_passata", {"nome": "Gemini"})),
             ("fine", "Risultati: " + " | ".join(o for t, o in storia if t == "osservazione"))]
    return piano[sum(1 for t, _ in storia if t == "azione")]

def react(storia):
    oss = [o for t, o in storia if t == "osservazione"]
    errori = [o for o in oss if o.startswith("ERRORE")]
    letti = [o for o in oss if not o.startswith("ERRORE") and "attestazion" not in o]
    profilo = [o for o in oss if "attestazion" in o]
    nomi = re.findall(r"(K\d) \(", errori[0]) if errori else []   # nomi letti nell'errore
    if storia == [] or storia[-1][0] == "osservazione":      # prima di ogni azione, un pensiero
        if not oss:
            return ("pensiero", "Prima leggo le due passate. Provo con il nome del modello.")
        if oss[-1].startswith("ERRORE"):
            if not nomi:
                return ("fine", "Non so come si chiamano le passate e lo strumento non lo dice: chiedo all'editore.")
            return ("pensiero", f"I nomi non sono quelli dei modelli: l'errore elenca {' e '.join(nomi)}. Correggo il piano.")
        if len(letti) == 1 and not profilo:
            return ("pensiero", "Ho la prima passata. Leggo la seconda.")
        if len(letti) == 2 and not profilo:
            return ("pensiero", "Divergono su segno/segne. Prima di pensare a un errore, cerco 'segne' nel profilo.")
        if profilo[-1].startswith("nessuna"):
            return ("pensiero", "Nessuna attestazione, ma l'assenza non prova nulla. Segnalo la divergenza senza preferenze.")
        return ("pensiero", "'segne' è una forma del testimone. Non scelgo io: preparo la scheda per l'editore.")
    if not oss:
        return ("azione", ("leggi_passata", {"nome": "Claude"}))
    if len(letti) < 2:
        return ("azione", ("leggi_passata", {"nome": nomi[len(letti)]}))
    if not profilo:
        return ("azione", ("cerca_nel_profilo", {"forma": "segne"}))
    if profilo[-1].startswith("nessuna"):
        return ("fine", "Riga divergente: segno (K1) / segne (K2). Nessun dato nel profilo. Da verificare sull'immagine.")
    return ("fine", "Riga divergente: segno (K1, Gemini) / segne (K2, Claude). 'segne' è attestata "
                    "nel testimone (c. 4r r. 10) come forma medio-dialettale. Da verificare sull'immagine.")

def esegui(nome, politica, max_passi=12):
    print(f"=== {nome}")
    storia = []
    for chiamate in range(1, max_passi + 1):
        tipo, contenuto = politica(storia)
        if tipo == "fine":
            print(f"  RISPOSTA   {contenuto}")
            print(f"  ({chiamate} passi del modello, {sum(1 for t, _ in storia if t == 'azione')} strumenti usati)")
            return
        if tipo == "pensiero":
            print(f"  Pensiero   {contenuto}")
            storia.append(("pensiero", contenuto))
        else:
            strumento, argomenti = contenuto
            print(f"  Azione     {strumento}({json.dumps(argomenti, ensure_ascii=False)})")
            storia.append(("azione", contenuto))
            oss = STRUMENTI[strumento](**argomenti)
            print(f"  Osserv.    {oss}")
            storia.append(("osservazione", oss))
    print("  ARRESTO per limite di passi")

esegui("solo ragionamento", solo_ragionamento)
esegui("solo azioni", solo_azioni)
esegui("ReAct", react)
```

Le prime due tracce devono essere:

```
=== solo ragionamento
  Pensiero   La forma attesa in italiano è 'segno'; 'segne' sarà un errore di una passata.
  RISPOSTA   Lezione: 'segno'.
  (2 passi del modello, 0 strumenti usati)
=== solo azioni
  Azione     leggi_passata({"nome": "Claude"})
  Osserv.    ERRORE: nessuna passata 'Claude'. Passate disponibili: K1 (Gemini), K2 (Claude)
  Azione     leggi_passata({"nome": "Gemini"})
  Osserv.    ERRORE: nessuna passata 'Gemini'. Passate disponibili: K1 (Gemini), K2 (Claude)
  RISPOSTA   Risultati: ERRORE: nessuna passata 'Claude'. Passate disponibili: K1 (Gemini), K2 (Claude) | ERRORE: nessuna passata 'Gemini'. Passate disponibili: K1 (Gemini), K2 (Claude)
  (3 passi del modello, 2 strumenti usati)
```

e la terza è quella riportata al livello 1, seguita da `(10 passi del modello, 4 strumenti usati)`. Domanda: la politica «solo azioni» aveva davanti, nelle sue osservazioni, l'informazione per correggersi. Perché non l'ha fatto?

<details><summary>Risposta</summary>

Perché esegue un piano fisso e non ha un momento in cui le osservazioni vengono interpretate. L'informazione («Passate disponibili: K1, K2») era nel contesto, ma nessun pensiero l'ha trasformata in una decisione.
</details>

### Passo 2. Impoverite il messaggio d'errore

In `leggi_passata` sostituite la riga del `return` con il messaggio d'errore con `return "ERRORE"`. Eseguite. La traccia ReAct diventa quella riportata al livello 2, chiusa da `(3 passi del modello, 1 strumenti usati)`. Domanda: la politica si è comportata bene o male?

<details><summary>Risposta</summary>

Bene, date le circostanze: senza informazioni per correggersi, si è fermata e ha chiesto invece di tentare nomi a caso. Ma il compito non è stato fatto. Il difetto non è della politica, è dello strumento: un messaggio d'errore povero spreca la capacità di correggersi.
</details>

### Passo 3. Svuotate il profilo

Ripristinate il messaggio d'errore originale. Sostituite la riga `PROFILO = {...}` con `PROFILO = {}`. Eseguite. Le ultime righe della traccia ReAct devono essere:

```
  Azione     cerca_nel_profilo({"forma": "segne"})
  Osserv.    nessuna attestazione per 'segne' nel profilo (che copre solo frontespizio-c. 5r): l'assenza non prova nulla
  Pensiero   Nessuna attestazione, ma l'assenza non prova nulla. Segnalo la divergenza senza preferenze.
  RISPOSTA   Riga divergente: segno (K1) / segne (K2). Nessun dato nel profilo. Da verificare sull'immagine.
  (10 passi del modello, 4 strumenti usati)
```

Domanda: togliete dal messaggio di `cerca_nel_profilo` le parole «: l'assenza non prova nulla». Che cosa scriverebbe, secondo voi, un modello vero nel pensiero successivo?

<details><summary>Risposta</summary>

Con buona probabilità qualcosa come «`segne` non è attestata, quindi è probabilmente un errore per `segno`»: l'argomento *ex silentio* è l'inferenza più naturale, e la forma attesa è `segno`. La politica scritta a mano non cambia, perché è un copione; un modello vero sì. È il motivo per cui il risultato vuoto si scrive con tanta cura.
</details>

### Passo 4. Leggete la traccia come un editore

Ripristinate il profilo. Rieseguite e copiate la traccia ReAct. Per ogni pensiero, segnate: (a) su quale osservazione si basa; (b) se aggiunge qualcosa che non è nelle osservazioni.

<details><summary>Che cosa osservare</summary>

Quasi ogni pensiero si appoggia all'osservazione immediatamente precedente. Uno solo aggiunge qualcosa che non viene dalle osservazioni: il primo («Provo con il nome del modello»), che è un'ipotesi, e infatti viene smentita. L'ultimo pensiero («Non scelgo io») non viene da un'osservazione ma da una regola di comportamento: in un agente vero quella regola sta nelle istruzioni, ed è la cosa da verificare con più attenzione (lezione 7.5).
</details>

### Passo 5. Una prova con un modello vero

Se avete accesso a un modello in chat, incollate questo prompt così com'è:

```
Hai due strumenti: leggi_passata(nome) con nomi K1 e K2, e cerca_nel_profilo(forma).
Non puoi usarli davvero: io ti darò le osservazioni. Lavora alternando righe
«Pensiero:», «Azione:» e attendi la mia «Osservazione:» dopo ogni azione.
Compito: due passate di una riga di un manoscritto italiano di età moderna divergono
fra «diede segno di grande» e «diede segne di grande». Prepara una scheda per l'editore.
```

Rispondete voi alle azioni, con le osservazioni del programma. Alla fine confrontate la traccia del modello con quella della politica ReAct.

<details><summary>Che cosa osservare</summary>

Guardate tre punti. Se il modello consulta il profilo *prima* di concludere, o conclude subito per `segno`. Se, ricevuta l'attestazione di `segne`, sceglie lui la lezione o la rimette all'editore. Se il pensiero finale cita le osservazioni o aggiunge giustificazioni che non vengono da nessuna osservazione. Quest'ultimo è il punto della fedeltà del livello 3: la traccia si verifica sulle osservazioni.
</details>
