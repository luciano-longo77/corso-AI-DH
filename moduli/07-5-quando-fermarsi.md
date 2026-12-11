# Lezione 7.5 · Quando fermarsi: le condizioni d'arresto

**Parte**: Modulo 7 · Dal modello all'agente · lezione 5 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, 40 minuti · laboratorio, un'ora
**Percorsi**: P3, P6

## Dove eravamo rimasti

Abbiamo ora un agente che sa usare strumenti ben descritti (lezioni 7.1 e 7.2), li concatena in un ciclo (7.3) e, alternando pensieri e azioni, sa cambiare piano quando un'osservazione lo smentisce (7.4). Ma c'è una riga del ciclo su cui siamo passati in fretta: «se l'azione è una risposta finale, fermati».

Chi decide che il compito è finito? E se non lo decide mai? E se lo decide troppo presto? E, domanda che per voi conta più di tutte: che cosa deve fare un agente quando arriva a un punto che *non deve* risolvere da solo?

Il vostro protocollo ha già una risposta a quest'ultima domanda. Si chiama `⟦NON DELEGABILE⟧`. Oggi vediamo come la stessa idea si traduce in un agente, e perché da sola non basta.

## Livello 1 · Essenziale

### Tre modi in cui un lavoro finisce

Pensate a un collaboratore a cui avete affidato la revisione di un'unità di A 31. Il suo lavoro può finire in tre modi.

**Primo: dice di aver finito.** Vi consegna il risultato. È il caso normale, e anche il più delicato, perché dovete fidarvi che «finito» voglia dire davvero finito.

**Secondo: lo fermate voi.** È passata una settimana, oppure ha già consumato le ore che avevate previsto, oppure vedete che sta ricontrollando la stessa carta per la quinta volta. Non aspettate che dica di aver finito: intervenite.

**Terzo: si ferma lui e vi chiama.** Arriva a un punto che non è di sua competenza, per esempio una maiuscola di istituzione che richiede una verifica documentaria, e invece di decidere vi scrive: «qui serve lei».

Un agente ha esattamente queste tre condizioni d'arresto. Diamo loro un nome.

- **Decisione del modello**: il modello produce una risposta finale invece di un'altra richiesta.
- **Limiti dell'harness**: il programma che fa girare il ciclo interrompe l'esecuzione perché ha superato un numero massimo di passi, un budget di token o di tempo, o perché vede che il modello si sta ripetendo.
- **Intervento umano**: l'agente si ferma per chiedere un permesso o una decisione, oppure qualcuno lo interrompe.

### La prima condizione: «ho finito»

Nella lezione 7.3, il nostro ciclo si fermava quando il modello sceglieva di rispondere. Questa è la condizione normale. Ma c'è un problema, e lo conoscete dal vostro lavoro.

Un modello addestrato a essere utile ha una spinta a **completare**. Le note editoriali di A 31 lo hanno visto nella lettura: il modello «completa la forma attesa». La stessa spinta, in un agente, si manifesta così: il modello dichiara il compito concluso quando ha prodotto qualcosa che *sembra* una conclusione. Può farlo dopo aver letto metà delle righe. Può farlo dopo che uno strumento ha restituito un errore, impacchettando l'errore in una risposta, come ha fatto il nostro modello finto nella lezione 7.3.

Questa si chiama **chiusura prematura**, ed è uno dei fallimenti più comuni degli agenti. Il rimedio non è chiedere al modello di stare più attento. Il rimedio è un **criterio di completamento verificabile**: una condizione che l'harness può controllare *prima* di accettare la risposta finale. Per esempio: «non accetto una risposta sul confronto se nel contesto non ci sono i risultati di entrambe le passate». Nel laboratorio scriviamo proprio questo controllo, e un modello «frettoloso» che dichiara «verificato: nessuna divergenza» al primo passo, senza aver letto niente, viene rimandato al lavoro.

### La seconda condizione: le reti di sicurezza

Le condizioni dell'harness sono reti di sicurezza. Non dicono che il compito è riuscito: dicono che, comunque vada, il ciclo non durerà all'infinito.

Le più comuni sono tre.

- **Limite di passi.** Dopo un certo numero di giri, il ciclo si ferma. È la rete più semplice e la più importante: senza di essa, un modello che non si decide mai a rispondere gira per sempre.
- **Budget.** Un tetto di token, di tempo o di denaro. Ricordate che il contesto cresce a ogni passo e ogni passo rilegge tutto (lezione 7.3): un agente può consumare molto in pochi passi se le osservazioni sono lunghe.
- **Rilevamento delle ripetizioni.** Se il modello chiede la stessa azione con gli stessi argomenti più volte di fila, quasi certamente è bloccato. Meglio fermarlo subito che aspettare il limite di passi.

Nel laboratorio un piccolo harness ha tutte e tre queste reti, e cinque modelli finti le mettono alla prova. Il risultato:

```
normale      COMPLETATO al passo 3: le due passate coincidono
ripetitivo   FERMATO DALL'HARNESS al passo 3: la stessa azione 3 volte di fila
esploratore  FERMATO DALL'HARNESS: raggiunto il limite di 8 passi
prolisso     FERMATO DALL'HARNESS al passo 3: budget superato (1245 > 1000 caratteri)
prudente     IN ATTESA DELL'EDITORE al passo 2: REGISTRATO per l'editore: c. 5r r. 5, perficione | ...
```

Leggete i tre «FERMATO». Sono tre fallimenti diversi, catturati da tre reti diverse. Il modello ripetitivo chiede sempre la stessa passata: lo ferma il rilevamento delle ripetizioni. L'esploratore chiede ogni volta una passata nuova e non conclude mai: lo ferma il limite di passi. Il prolisso produce richieste sempre più lunghe: lo ferma il budget.

E notate una cosa importante. Quando l'harness ferma l'agente, **il compito non è fatto**. L'esito «fermato dall'harness» va registrato come tale, non confuso con un risultato. È lo stesso principio che le note editoriali enunciano per il voto bloccato fra le passate dell'unità 6: «un pareggio non è un esito».

### La terza condizione: fermarsi apposta

L'ultimo modello del laboratorio, il «prudente», fa una cosa diversa. Legge una passata, trova `perficione`, e invece di risolvere chiama uno strumento apposito, `segnala_non_delegabile`, che registra il caso per l'editore. L'harness riconosce la chiamata e sospende il ciclo: **in attesa dell'editore**.

È la traduzione agentica del vostro `⟦NON DELEGABILE⟧`. Il Prompt B elenca otto casi in cui il modello «non propone una soluzione nel testo», lascia il punto come sta e lo descrive nel registro: integrazione congetturale, stratificazione genetica, lezione incerta, maiuscola di istituzione non identificata, e così via, fino all'ottavo, la clausola di chiusura: «qualunque caso non previsto da questo prompt, o in cui applicare una regola richieda di violarne un'altra».

Il caso del laboratorio non è inventato. All'unità 6 di A 31, una delle passate di Claude si è fermata proprio su `perficione`: nel Prompt B v2.2, il § 1 vietava di cambiare la qualità di una vocale, mentre un esempio della tabella N4 prescriveva `perficione` → *perfezione*. Due regole in conflitto vero. Fermarsi era la cosa giusta, e l'arresto ha fatto emergere un difetto del prompt, poi corretto nella v2.3.

Perché serve uno strumento apposito, invece di lasciare che il modello scriva «non so» nella risposta? Per due ragioni. La prima: la chiamata è **strutturata**, con un luogo e un motivo, e l'harness la riconosce senza dover interpretare il testo. La seconda: il caso viene **registrato** come esito, non perso in una frase. È la garanzia V6 del protocollo: la non-delegabilità è un esito valido, e i casi non delegabili «mappano il confine del metodo».

### Verifica

<details><summary>Quali sono le tre condizioni d'arresto di un agente?</summary>

La decisione del modello (una risposta finale), i limiti dell'harness (passi, budget, ripetizioni) e l'intervento umano (permessi, decisioni, interruzioni).
</details>

<details><summary>Perché «chiedere al modello di stare più attento» non basta contro la chiusura prematura?</summary>

Perché il modello ha una spinta a completare e può produrre una risposta che sembra conclusiva anche a compito incompleto. Serve un criterio di completamento che l'harness verifica prima di accettare la risposta.
</details>

<details><summary>Che cosa ha in comune lo strumento `segnala_non_delegabile` con il marcatore `⟦NON DELEGABILE⟧` del Prompt B?</summary>

Entrambi fermano il modello su un punto che non deve risolvere, e lo registrano con luogo e motivo per l'editore. Lo strumento lo fa in forma strutturata, così che l'harness sospenda il ciclo e il caso diventi un esito registrato.
</details>

### Riepilogo in cinque righe

1. Un agente si ferma per decisione del modello, per un limite dell'harness o per intervento umano.
2. La risposta finale va accettata solo se soddisfa un criterio di completamento verificabile.
3. Limite di passi, budget e rilevamento delle ripetizioni sono reti di sicurezza, non successi.
4. Fermarsi apposta su un caso non delegabile è un esito valido, e va registrato con luogo e motivo.
5. Uno strumento dedicato all'arresto rende il «non so» strutturato e riconoscibile dall'harness.

## Livello 2 · Approfondito

### Il costo dell'arresto

Fin qui sembra che fermarsi sia sempre prudente. Non è così, e il vostro protocollo lo ha scoperto sul campo.

All'unità 6, le due passate Claude del livello B si sono fermate in due punti diversi. La prima su `perficione`, dove le due regole si contraddicevano davvero. La seconda su `Padri Predicatori`, dove *sembravano* contraddirsi due elenchi della classe N8, ma il criterio della classe («è la specificazione a individuare») risolveva il caso. Le note editoriali lo dicono con precisione: entrambi gli arresti erano autorizzati dal § 6, ma «il primo arresto ha fatto emergere un difetto, il secondo ha restituito all'editore un lavoro già fatto».

Questa è la lezione più sottile sull'arresto: **un arresto inutile ha un costo**, e il costo lo paga l'editore. Il Prompt B v2.3 ne ha tratto una regola, la R10, che comincia con «Se dubiti ti fermi» e prosegue: «ma prima verifichi che la norma non abbia già deciso». E nel § 6: prima di invocare la clausola di chiusura, applicare la gerarchia e i criteri delle classi, perché risolvono «la maggior parte dei conflitti apparenti».

Per un agente, la traduzione è una **procedura d'arresto in due tempi**:

1. davanti a un dubbio, l'agente consulta prima ciò che può risolverlo (la norma, il profilo, il registro delle decisioni già prese);
2. solo se, fatto questo, restano due esiti entrambi legittimi, chiama `segnala_non_delegabile`.

Notate che il passo 1 è esattamente un pensiero ReAct seguito da un'azione: «c'è un conflitto apparente; prima di fermarmi, rileggo il criterio di N8». La lezione 7.4 e questa si tengono insieme.

### Il limite di passi: quanto?

Quale numero mettere come limite di passi? Non c'è una risposta universale, ma c'è un ragionamento.

Un limite troppo basso interrompe compiti legittimi a metà: un agente che deve leggere due passate, confrontarle e consultare il profilo per tre forme ha bisogno di almeno sei o sette passi. Un limite troppo alto lascia girare a lungo un agente bloccato, consumando budget. La pratica comune è stimare il numero di passi di un'esecuzione normale e moltiplicarlo per un margine, per esempio due o tre, e poi **registrare quante esecuzioni vengono fermate dal limite**. Se sono molte, o il limite è basso o l'agente ha un problema; in entrambi i casi è un dato da guardare, non un incidente da dimenticare.

C'è anche una sottigliezza sul rilevamento delle ripetizioni. Il nostro harness ferma il modello quando la *stessa azione con gli stessi argomenti* compare tre volte di fila. Ma un modello può ripetersi in modo meno ovvio: alternare due azioni (A, B, A, B...), oppure chiedere la stessa cosa con argomenti leggermente diversi. Nel laboratorio, il modello «esploratore» chiede sempre una passata nuova (K1, K2, K3...): non si ripete mai, e il rilevamento non lo vede. Lo ferma solo il limite di passi. Ogni rete cattura un tipo di fallimento; nessuna li cattura tutti.

### Nel vostro lavoro: «ATTENDI» come condizione d'arresto

Il § 9 del Prompt B contiene una frase che, alla luce di questa lezione, è una condizione d'arresto: «ATTENDI sempre conferma o correzione umana prima di procedere al segmento successivo». È un arresto obbligatorio, fissato a ogni confine di segmento, indipendentemente da come è andato il lavoro.

In un agente, questo si chiama **punto di controllo umano** (in inglese si parla di *human in the loop*): un momento in cui il ciclo si sospende per costruzione, non per eccezione. È la scelta più prudente e anche la più costosa in tempo umano. Il vostro protocollo la fa a ogni unità, perché l'unità è anche l'unità di validazione e di misura. Un agente che lavorasse su un lotto intero senza fermarsi fra un'unità e l'altra violerebbe il protocollo, anche se ogni singola trascrizione fosse corretta: perderebbe la possibilità di correggere il Prompt B fra un'unità e la successiva, che è esattamente quello che è successo fra l'unità 5 (Prompt B v2.2) e l'unità 6.

### Verifica

<details><summary>Perché l'arresto su `Padri Predicatori` ha avuto un costo, pur essendo autorizzato?</summary>

Perché il conflitto era apparente: il criterio di N8 lo risolveva. Fermandosi, il modello ha restituito all'editore una decisione che la norma aveva già preso.
</details>

<details><summary>Che cosa deve fare un agente prima di chiamare `segnala_non_delegabile`?</summary>

Verificare che il caso non sia già deciso dalla norma: consultare la gerarchia, i criteri delle classi, il profilo o le decisioni registrate. Solo se restano due esiti legittimi, si ferma.
</details>

<details><summary>Perché il modello «esploratore» non viene fermato dal rilevamento delle ripetizioni?</summary>

Perché non ripete mai la stessa azione: chiede ogni volta una passata diversa. Il rilevamento vede solo le ripetizioni identiche; lo ferma il limite di passi.
</details>

## Livello 3 · Esperto

### Arresto e permessi: due cose diverse

Nei sistemi agentici reali, l'intervento umano prende due forme che conviene distinguere.

La prima è l'**arresto per decisione**, quello di questa lezione: l'agente sa di non dover decidere e lo segnala. Dipende dal modello, cioè dalle istruzioni e dal suo addestramento, ed è quindi soggetto agli stessi errori di qualunque generazione: può non scattare quando dovrebbe, o scattare quando non serve.

La seconda è l'**arresto per permesso**: l'harness, non il modello, decide che certe azioni richiedono un'approvazione umana prima di essere eseguite. In Claude Code, per esempio, le letture in genere procedono mentre le modifiche di file e i comandi vi vengono sottoposti, secondo regole configurabili. Questo arresto non dipende da ciò che il modello pensa: scatta comunque. È più robusto proprio perché è fuori dal modello. Il file del repository che controlla i CSV del log lo realizza alla radice: dichiara permessi di sola lettura e scrive in testa «questo workflow NON scrive mai nel repository: si limita a guardare».

Un buon progetto usa entrambi, e affida all'arresto per permesso tutto ciò che è irreversibile. Ne riparleremo nel modulo 9, a proposito di permessi e sicurezza.

### Budget che il modello conosce

Un limite dell'harness ha un difetto: il modello non lo vede. Viene interrotto a metà, senza aver potuto organizzare il lavoro in funzione delle risorse. Alcuni fornitori offrono oggi meccanismi in cui il budget di token di un ciclo è **comunicato al modello** durante l'esecuzione, così che possa dosare il lavoro e chiudere in modo ordinato invece di essere troncato; la Messages API di Anthropic, per esempio, prevede in versione beta un *task budget* di questo tipo per alcuni modelli. È la differenza fra un collaboratore a cui togliete il manoscritto di mano allo scadere dell'ora e uno a cui dite «hai un'ora»: il secondo organizza il lavoro e vi consegna qualcosa di finito, anche se parziale.

### Arrestarsi bene è difficile da misurare

C'è infine un problema di valutazione, che anticipa il modulo 10. Misurare se un agente completa i compiti è relativamente facile. Misurare se si **ferma quando deve** è molto più difficile, perché richiede casi in cui la risposta giusta è «non lo so» o «decida l'editore», e un modo di distinguere gli arresti necessari da quelli superflui. Il vostro protocollo ha già lo strumento concettuale per farlo: i casi registrati con `ESITO = non_delegabile`, verificati uno per uno dall'editore, sono un insieme di prova per l'arresto. L'unità 6 ne ha prodotti due, uno necessario e uno superfluo: è poco per una statistica, ma è esattamente il tipo di dato che serve.

### Letture del livello 3

- [Anthropic, *Building effective agents*](https://www.anthropic.com/engineering/building-effective-agents), 2024: la parte sui punti di controllo umani e sulle condizioni d'arresto.
- [Documentazione Anthropic sui valori di `stop_reason`](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons): i valori di `stop_reason` e il loro trattamento nel ciclo.
- Il Prompt B v2.3 del protocollo, § 6 e regola R10: [prompts/prompt-B-interpretativa.md](REPO:prompts/prompt-B-interpretativa.md).

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Il programma del laboratorio, con i passi 2-4 | 45 min | quale rete cattura quale fallimento | esiste un fallimento che nessuna delle reti cattura? |
| 2 | [Prompt B](REPO:prompts/prompt-B-interpretativa.md), §§ 6 e 9, regola R10 | 30 min | gli otto casi non delegabili e la verifica della gerarchia | quale di questi casi sareste disposti ad affidare a uno strumento `segnala_non_delegabile`? |
| 3 | [Note editoriali di A 31](REPO:data/trascrizioni/A31_note-editoriali.md), sezione «Che cosa misura la variabilità del livello B, rivisto» | 30 min | i due arresti dell'unità 6 | come avrebbe dovuto ragionare la passata che si è fermata su `Padri Predicatori`? |
| 4 | [Anthropic, *Building effective agents*](https://www.anthropic.com/engineering/building-effective-agents), sezione «Agents» | 20 min | le condizioni d'arresto e i punti di controllo | dove mettereste i punti di controllo in un agente per un lotto di A 31? |
| 5 | [Protocollo v1.2](REPO:protocollo/Protocollo_v1.2.md), garanzie V6 e V7 e regola della divergenza totale | 20 min | come il protocollo tratta il non delegabile | perché un esito «fermato dall'harness» non è un esito `non_delegabile`? |

## Percorsi trasversali che passano da qui

- **Costruire un agente per la trascrizione** (moduli 7 → 8 → 9): senza condizioni d'arresto un agente non è utilizzabile; qui si progetta il punto in cui passa la mano all'editore.
- **L'AI in un progetto di ricerca** (moduli 7 → 11 → 12): l'arresto obbligatorio e i permessi sono il luogo dove la governance del progetto («l'AI propone, l'editore dispone») diventa codice.

## Laboratorio 7.5 · Un harness con quattro reti

**Che cosa vi serve**: Python 3, nient'altro. **Tempo**: un'ora.

### Passo 1. Eseguite l'harness

Copiate il programma in `arresto.py` ed eseguitelo.

```python
# Lezione 7.5 - Le condizioni d'arresto di un ciclo agentico.
# Un harness con quattro reti di sicurezza (passi, budget, ripetizioni, arresto
# richiesto dal modello) e cinque "modelli" finti che le mettono alla prova.
import json

TESTI = {"K1": "perficione Christiana e frequenza", "K2": "perficione Christiana e frequenza"}

def leggi_passata(nome):
    return TESTI.get(nome, f"ERRORE: passate disponibili {list(TESTI)}")

def segnala_non_delegabile(luogo, motivo):
    return f"REGISTRATO per l'editore: {luogo} | {motivo}"

STRUMENTI = {"leggi_passata": leggi_passata, "segnala_non_delegabile": segnala_non_delegabile}

def harness(modello, max_passi=8, budget=1000, max_ripetizioni=3):
    contesto, usati, storia_azioni = [], 0, []
    for passo in range(1, max_passi + 1):
        azione = modello(contesto)
        if azione["tipo"] == "fine":
            return f"COMPLETATO al passo {passo}: {azione['testo']}"
        chiave = json.dumps(azione, sort_keys=True)
        storia_azioni.append(chiave)
        if storia_azioni[-max_ripetizioni:] == [chiave] * max_ripetizioni:
            return f"FERMATO DALL'HARNESS al passo {passo}: la stessa azione {max_ripetizioni} volte di fila"
        esito = STRUMENTI[azione["nome"]](**azione["input"])
        usati += len(chiave) + len(esito)
        contesto.append(esito)
        if azione["nome"] == "segnala_non_delegabile":
            return f"IN ATTESA DELL'EDITORE al passo {passo}: {esito}"
        if usati > budget:
            return f"FERMATO DALL'HARNESS al passo {passo}: budget superato ({usati} > {budget} caratteri)"
    return f"FERMATO DALL'HARNESS: raggiunto il limite di {max_passi} passi"

def normale(ctx):
    if len(ctx) < 2:
        return {"tipo": "tool_use", "nome": "leggi_passata", "input": {"nome": f"K{len(ctx) + 1}"}}
    return {"tipo": "fine", "testo": "le due passate coincidono"}

def ripetitivo(ctx):          # non si accorge di aver già letto K1
    return {"tipo": "tool_use", "nome": "leggi_passata", "input": {"nome": "K1"}}

def esploratore(ctx):         # cambia sempre richiesta, non conclude mai
    return {"tipo": "tool_use", "nome": "leggi_passata", "input": {"nome": f"K{len(ctx) + 1}"}}

def prolisso(ctx):            # chiede sempre di più: ogni azione porta testo lungo
    return {"tipo": "tool_use", "nome": "leggi_passata", "input": {"nome": "K1", "nota": "x" * 150 * (len(ctx) + 1)}}

def prudente(ctx):            # trova un conflitto fra due regole e si ferma
    if not ctx:
        return {"tipo": "tool_use", "nome": "leggi_passata", "input": {"nome": "K1"}}
    return {"tipo": "tool_use", "nome": "segnala_non_delegabile",
            "input": {"luogo": "c. 5r r. 5, perficione",
                      "motivo": "nel Prompt B v2.2 la tabella N4 porta a 'perfezione', il § 1 vieta di cambiare una vocale"}}

def leggi_passata_tollerante(nome, **altro):  # il modello prolisso passa un campo in più
    return leggi_passata(nome)
STRUMENTI["leggi_passata"] = leggi_passata_tollerante

for nome, m in [("normale", normale), ("ripetitivo", ripetitivo), ("esploratore", esploratore),
                ("prolisso", prolisso), ("prudente", prudente)]:
    print(f"{nome:12s} {harness(m)}")
```

L'output deve essere:

```
normale      COMPLETATO al passo 3: le due passate coincidono
ripetitivo   FERMATO DALL'HARNESS al passo 3: la stessa azione 3 volte di fila
esploratore  FERMATO DALL'HARNESS: raggiunto il limite di 8 passi
prolisso     FERMATO DALL'HARNESS al passo 3: budget superato (1245 > 1000 caratteri)
prudente     IN ATTESA DELL'EDITORE al passo 2: REGISTRATO per l'editore: c. 5r r. 5, perficione | nel Prompt B v2.2 la tabella N4 porta a 'perfezione', il § 1 vieta di cambiare una vocale
```

Il testo delle passate è quello di c. 5r r. 5 del diplomatico validato. Domanda: il modello «normale» conclude che le due passate coincidono. Che cosa *non* dice quella conclusione?

<details><summary>Risposta</summary>

Non dice che le passate sono corrette. Coincidono, e in questo caso hanno la lezione giusta, ma la coincidenza non è un indizio di correttezza: all'unità 6 le due passate di Claude al livello A erano identiche carattere per carattere e condividevano tre errori. «Completato» vuol dire che il ciclo è finito bene, non che il testo è giusto.
</details>

### Passo 2. Togliete il rilevamento delle ripetizioni

Nella definizione di `harness` cambiate `max_ripetizioni=3` in `max_ripetizioni=100`. Eseguite. La riga del modello ripetitivo diventa:

```
ripetitivo   FERMATO DALL'HARNESS: raggiunto il limite di 8 passi
```

Domanda: il risultato finale è lo stesso (fermato). Che cosa si è perso?

<details><summary>Risposta</summary>

Cinque passi inutili, con il loro costo, e un'informazione: «limite di passi» non dice perché l'agente si è bloccato, mentre «la stessa azione 3 volte di fila» lo dice. Una rete più specifica produce una diagnosi migliore.
</details>

### Passo 3. Un criterio di completamento

Riportate `max_ripetizioni=3`. In `harness`, subito dopo `azione = modello(contesto)`, inserite:

```python
        if azione["tipo"] == "fine" and sum(not c.startswith("RIFIUTATO") for c in contesto) < 2:      # criterio di completamento
            contesto.append("RIFIUTATO: non hai ancora letto entrambe le passate (K1, K2).")
            continue
```

Poi, subito prima del ciclo `for nome, m in ...`, aggiungete un modello frettoloso:

```python
def frettoloso(ctx):          # dichiara finito senza aver letto, poi si corregge
    if not ctx:
        return {"tipo": "fine", "testo": "verificato: nessuna divergenza"}
    return normale([c for c in ctx if not c.startswith("RIFIUTATO")])
```

e aggiungete `("frettoloso", frettoloso),` in testa all'elenco dei modelli. Eseguite. Le prime due righe devono essere:

```
frettoloso   COMPLETATO al passo 4: le due passate coincidono
normale      COMPLETATO al passo 3: le due passate coincidono
```

e le altre invariate. Domanda: senza il criterio, che cosa avrebbe consegnato il modello frettoloso?

<details><summary>Risposta</summary>

«Verificato: nessuna divergenza» al passo 1, senza aver letto nessuna passata. È la chiusura prematura: una risposta con l'aria di un risultato, che l'harness avrebbe accettato. Il criterio la rifiuta e rimette il modello al lavoro, con un messaggio che dice che cosa manca.
</details>

### Passo 4. L'arresto che costa

Scrivete (senza eseguirlo) un sesto modello, `troppo_prudente`, che chiama `segnala_non_delegabile` su `Padri Predicatori` con il motivo «due elenchi di N8 si contraddicono». Poi rispondete: l'harness può distinguere questo arresto da quello del modello prudente? Che cosa servirebbe per distinguerli?

<details><summary>Risposta</summary>

No: per l'harness i due arresti sono identici, una chiamata allo stesso strumento con un luogo e un motivo. La differenza (conflitto reale contro conflitto apparente) sta nella norma, non nella forma della chiamata. Per ridurre gli arresti superflui servono due cose: dare all'agente gli strumenti per verificare prima (per esempio uno strumento che restituisce il criterio della classe N8), e chiedere nel motivo quale verifica è stata fatta. E servono dati: contare, unità per unità, quanti arresti l'editore giudica necessari e quanti superflui.
</details>

### Passo 5. Disegnate le condizioni d'arresto di un agente vero

Immaginate un agente che prepara, per un'unità di A 31, le righe del log con i campi descrittivi. Scrivete in una tabella: le condizioni d'arresto per decisione del modello (con il criterio di completamento), le reti dell'harness con i valori che scegliereste, e i punti in cui l'agente deve fermarsi per l'editore.

<details><summary>Una possibile soluzione</summary>

| tipo | condizione |
|---|---|
| completamento | risposta accettata solo se ogni riga non unanime delle passate ha una riga di log proposta, con `SEGMENTO`, `FORMA_AI`, `MODELLO`, `TIPO_ERRORE` compilati |
| harness | limite di passi pari a circa tre volte il numero di righe divergenti più dieci; budget in token fissato per unità; arresto dopo tre azioni identiche |
| arresto per decisione | `segnala_non_delegabile` quando la forma non è nel profilo e le passate divergono nella lettura; quando il tipo di errore non rientra nel vocabolario chiuso |
| arresto obbligatorio | sempre a fine unità, prima della successiva (§ 9 del Prompt B: «ATTENDI») |
| arresto per permesso | qualunque scrittura nel file di log originale: l'agente propone righe, non le inserisce |
</details>
