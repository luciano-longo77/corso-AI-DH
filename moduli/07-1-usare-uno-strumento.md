# Lezione 7.1 · Il modello non esegue nulla: che cosa vuol dire «usare uno strumento»

**Parte**: Modulo 7 · Dal modello all'agente · lezione 1 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, 45 minuti · laboratorio, un'ora
**Percorsi**: P3, P2

## Dove eravamo rimasti

Con il modulo 6 abbiamo chiuso la prima parte del corso. Sapete ormai che cosa fa un modello linguistico, dall'inizio alla fine: riceve una sequenza di token, la trasforma in vettori, la fa passare per decine di strati di attenzione, e alla fine produce una distribuzione di probabilità sul token successivo. Ne sceglie uno, lo aggiunge in coda, e ricomincia. Tutto qui. Anche quando «guarda» un'immagine di A 31, alla fine produce testo, un token alla volta.

Eppure, nel vostro lavoro, avete visto fare ai modelli cose che sembrano molto diverse. Le note editoriali di A 31 dicono che le passate delle unità 1-4 sono state eseguite «in contesti indipendenti (sub-agenti)». In Claude Code avete visto il modello aprire file, lanciare comandi, confrontare risultati. Come si passa da «prevedo il token successivo» a «leggo un file»?

Questa lezione risponde a questa domanda, e la risposta è più semplice di quanto sembri. Il modello non legge nessun file. Scrive una richiesta. Qualcun altro la esegue. Tutto il modulo 7 è costruito su questa distinzione.

## Livello 1 · Essenziale

### Un esperimento mentale: l'editore al telefono

Immaginate di essere a casa, senza il manoscritto. Un collega è in Biblioteca Comunale, con A 31 aperto davanti. Voi state rivedendo una passata e trovate a c. 4r, riga 10, la parola `segne`. Vi viene un dubbio: è davvero `segne`, o la passata ha sbagliato?

Che cosa fate? Telefonate al collega e gli dite: «Guardami c. 4r, riga 10, e dimmi come è scritta la parola dopo *diede*». Il collega guarda, e vi risponde: «`segne`, con la *e*».

Fermiamoci su questa scena, perché contiene tutto il meccanismo dell'uso di strumenti.

- **Voi non avete toccato il manoscritto.** Avete solo formulato una richiesta, in un formato preciso: carta, riga, che cosa cercare.
- **Il collega ha eseguito.** È lui che ha le mani sul codice.
- **Voi sapete solo quello che il collega vi ha detto.** Se il collega si sbaglia, o capisce male la domanda, voi ragionerete su un'informazione sbagliata, senza poterlo sapere.
- **Dopo la risposta, decidete voi che cosa fare.** Magari richiamate per chiedere la riga 15. Magari chiudete il dubbio.

Un modello che «usa uno strumento» è esattamente voi al telefono. Non tocca niente. Scrive una richiesta. Il programma che lo ospita, il collega in biblioteca, la esegue e gli riporta il risultato.

### Il modello sa solo scrivere

Torniamo per un momento al modulo 6. Un modello genera token. Fra questi token ci sono parole, punteggiatura, pezzi di codice. Ma ci sono anche token speciali, che nessun essere umano scrive mai: segnano l'inizio di un messaggio, la fine di un turno, il passaggio da un ruolo all'altro.

Durante l'affinamento, quello che nel modulo 5 abbiamo chiamato *post-training*, il modello viene addestrato su migliaia di esempi in cui, a un certo punto della conversazione, invece di rispondere con del testo, produce un **blocco strutturato**: il nome di uno strumento e, accanto, gli argomenti, scritti in un formato rigido che si chiama JSON. Per esempio:

```
leggi_riga  {"carta": "4r", "riga": 10}
```

Il modello impara due cose insieme. Primo, *quando* conviene produrre un blocco del genere invece di rispondere. Secondo, *come* scriverlo correttamente. E impara anche che, dopo averlo scritto, deve fermarsi. La generazione si interrompe lì, come si interrompe una telefonata quando avete fatto la domanda e aspettate la risposta.

Ecco il punto da tenere a mente per tutto il modulo: **un modello che chiama uno strumento sta ancora soltanto generando testo**. Testo con una forma particolare, che un programma sa riconoscere.

### I cinque momenti

Mettiamo in fila che cosa succede, dall'inizio alla fine. Lo chiameremo il **protocollo di chiamata**.

1. **Dichiarazione.** Chi scrive l'applicazione descrive al modello gli strumenti disponibili. Per ciascuno: un nome, una descrizione in italiano o in inglese, e l'elenco dei parametri con il loro tipo. Questa descrizione entra nel contesto, insieme alle istruzioni. Il modello la «legge» come legge tutto il resto.
2. **Richiesta.** Il modello, leggendo la vostra domanda e la descrizione degli strumenti, genera il blocco strutturato: nome dello strumento e argomenti. Poi si ferma.
3. **Esecuzione.** Il programma che ospita il modello, che in inglese si chiama **harness** (letteralmente la «bardatura», l'imbracatura che tiene il cavallo), riconosce il blocco, controlla che la richiesta sia permessa, ed esegue la funzione vera: legge il file, lancia il comando, interroga il database.
4. **Risultato.** L'output della funzione viene rimesso nel contesto come un nuovo messaggio, collegato alla richiesta che l'ha prodotto.
5. **Ripresa.** Il modello viene chiamato di nuovo, con il contesto allungato. Rilegge tutto, compresa la risposta dello strumento, e decide che cosa fare: un'altra richiesta, oppure una risposta finale a voi.

Notate una cosa nel punto 5. Il modello non «ricorda» di aver fatto la richiesta. Non ha memoria fra una chiamata e l'altra. Semplicemente, la richiesta e il risultato sono ora scritti nel contesto, e il modello li rilegge da capo, come rilegge tutto ogni volta. È quello che avete visto nel modulo 4: il contesto è l'unica memoria che il modello ha.

### Due conseguenze che contano per voi

Da questo meccanismo discendono due conseguenze, e sono le più importanti della lezione.

**Prima conseguenza: il modello sa del mondo solo quello che gli strumenti gli scrivono.** Tornate al collega in biblioteca. Se il collega, per fretta, vi dice «non trovo la riga 12», voi non potete sapere se la riga 12 non esiste, se il collega ha sbagliato carta, o se non ha voglia di cercare. Ragionerete su «non trovo la riga 12». Allo stesso modo, se uno strumento restituisce un messaggio ambiguo, il modello ragiona su quel messaggio ambiguo. Non ha altra finestra sul mondo.

**Seconda conseguenza: la descrizione dello strumento è un prompt.** Il modello decide se usare uno strumento, e come, solo dalla sua descrizione. Se la descrizione dice «Cerca una forma nel profilo», il modello la userà per cercare forme; se non dice *quando* usarlo, il modello lo userà a caso, o non lo userà mai. Pensate al Prompt B: una norma ambigua produce normalizzazioni divergenti. Una descrizione di strumento ambigua produce chiamate divergenti. È la stessa cosa, e la vedremo in dettaglio nella lezione 7.2.

### Che cos'è, allora, un agente

Adesso possiamo dare la definizione che useremo in tutto il modulo. Un **agente** è un modello linguistico messo dentro un ciclo, con degli strumenti a disposizione e un ambiente su cui agire, che decide da sé quale passo fare dopo, finché ritiene il compito concluso.

In una formula da tenere a mente: **agente = modello + strumenti + ciclo + ambiente**.

Nessuno di questi pezzi è misterioso. Il modello lo conoscete dalla prima parte del corso. Gli strumenti sono funzioni scritte da qualcuno, descritte al modello. Il ciclo è un programma di poche righe, che vedremo nella lezione 7.3. L'ambiente è quello su cui gli strumenti agiscono: una cartella di file, un repository, un database, il web.

E ora potete rileggere le note editoriali di A 31 con occhi diversi. «Passate in contesti indipendenti (sub-agenti)» vuol dire: un programma ha lanciato più copie del modello, ciascuna con il proprio contesto vuoto, ciascuna con il compito di trascrivere l'unità, e ha raccolto i risultati. Nessuna copia vedeva le altre. È un uso agentico, nel senso preciso di questa lezione.

### Verifica

<details><summary>Quando un modello «legge un file», chi lo legge davvero?</summary>

Il programma che ospita il modello, l'harness. Il modello genera solo una richiesta strutturata (nome dello strumento e argomenti); l'harness la riconosce, esegue la lettura e rimette il contenuto nel contesto.
</details>

<details><summary>Perché un messaggio d'errore poco chiaro restituito da uno strumento è un problema serio?</summary>

Perché il modello sa del mondo esterno solo quello che gli strumenti scrivono nel contesto. Se il messaggio è ambiguo, il modello ragiona su un'informazione ambigua, senza poter controllare altrimenti.
</details>

<details><summary>Il modello «ricorda» di aver chiamato uno strumento al passo precedente?</summary>

No. La richiesta e il risultato sono scritti nel contesto, e a ogni chiamata il modello rilegge tutto il contesto da capo. Il contesto è la sua unica memoria.
</details>

### Riepilogo in cinque righe

1. Un modello genera solo testo; usare uno strumento vuol dire generare un blocco strutturato con nome e argomenti.
2. L'esecuzione la fa l'harness, il programma che ospita il modello, dopo aver controllato i permessi.
3. Il risultato torna nel contesto come un nuovo messaggio, e il modello lo rilegge alla chiamata successiva.
4. Il modello sa del mondo solo ciò che gli strumenti scrivono; la descrizione dello strumento è un prompt.
5. Agente = modello + strumenti + ciclo + ambiente.

## Livello 2 · Approfondito

### Dentro i messaggi, carattere per carattere

Al livello 1 abbiamo parlato di «blocchi strutturati». Adesso guardiamoli davvero. Il programma del laboratorio ricostruisce a mano lo scambio fra un programma e un modello, nel formato usato dalla Messages API di Anthropic, in forma semplificata. Non c'è nessuna rete neurale e nessuna chiamata in rete: solo i messaggi, così come viaggiano.

La prima cosa che il programma manda al modello è questa (418 caratteri):

```
{"tools": [{"name": "leggi_riga", "description": "Restituisce il testo diplomatico validato di una riga di A 31. Usalo quando ti serve la lezione accolta dall'editore per una riga precisa.", "input_schema": {"type": "object", "properties": {"carta": {"type": "string"}, "riga": {"type": "integer"}}, "required": ["carta", "riga"]}}], "messages": [{"role": "user", "content": "Che cosa c'è scritto a c. 4r, riga 10?"}]}
```

Ci sono due parti. In `tools` c'è la dichiarazione dello strumento: nome, descrizione, e uno **schema** dei parametri, che dice che servono una `carta` (testo) e una `riga` (numero intero), entrambe obbligatorie. In `messages` c'è la vostra domanda.

Il modello risponde così:

```
{"role": "assistant", "stop_reason": "tool_use", "content": [{"type": "tool_use", "id": "toolu_01", "name": "leggi_riga", "input": {"carta": "4r", "riga": 10}}]}
```

Guardate il campo `stop_reason`, la ragione per cui la generazione si è fermata: `tool_use`. Il modello si è fermato perché ha chiesto uno strumento, non perché ha finito di rispondere. Quando invece ha finito, la ragione è un'altra (nella stessa API si chiama `end_turn`). Il programma guarda questo campo per sapere che cosa fare.

Guardate poi l'`id`: `toolu_01`. Ogni richiesta ha un'etichetta. Il programma esegue la funzione e rimanda il risultato con la stessa etichetta:

```
{"role": "user", "content": [{"type": "tool_result", "tool_use_id": "toolu_01", "content": "diede segne della futura Santità"}]}
```

L'etichetta serve perché un modello può chiedere più strumenti nello stesso turno, per esempio leggere tre righe in parallelo, e ogni risultato deve tornare attaccato alla sua richiesta. È come numerare le domande quando ne fate tre al telefono di seguito.

Notate infine una curiosità: il risultato torna con il ruolo `user`. Per il modello, la risposta dello strumento arriva dalla stessa parte da cui arrivano le vostre domande. È un dettaglio del formato, ma ha una conseguenza che vedremo nella lezione 7.6: il modello deve imparare a distinguere fra istruzioni vostre e testo che arriva dagli strumenti.

### Quanto costa uno strumento

Alla seconda chiamata, il modello riceve tre messaggi per un totale di 684 caratteri. Di questi, 320 servono solo a descrivere lo strumento. Quasi la metà.

Questo è un fatto generale, non un'esagerazione del nostro esempio. **Le descrizioni degli strumenti viaggiano a ogni chiamata.** Un agente con trenta strumenti, ciascuno con una descrizione accurata, porta con sé migliaia di token di descrizioni a ogni singolo passo, anche quando ne usa uno solo. Nel laboratorio, allungando la descrizione di una sola frase, la si vede passare da 320 a 417 caratteri. Moltiplicate per ogni passo di ogni unità di ogni lotto.

È un primo esempio di un compromesso che tornerà spesso: una descrizione più ricca rende le chiamate più precise, ma costa contesto. Nel modulo 8 vedremo come si gestisce; nel modulo 9 vedremo meccanismi che caricano le descrizioni solo quando servono.

### Il messaggio d'errore è un'informazione

Facciamo una prova. Chiediamo la riga 12 invece della 10. Il nostro strumento, che per semplicità contiene solo tre righe, risponde:

```
nessuna riga 12 a c. 4r nel tratto trascritto
```

Leggetelo con gli occhi del modello. Dice che la riga 12 di c. 4r non è nel tratto trascritto. Ma è falso: c. 4r è trascritta per intero, e la riga 12 è «in quella età molto deuota humile,». Lo strumento contiene solo tre righe di prova, e ha prodotto un messaggio che descrive il *manoscritto* quando avrebbe dovuto descrivere *sé stesso*. Un modello che riceve questa risposta potrebbe concludere, del tutto ragionevolmente, che a c. 4r ci sono meno di dodici righe.

Nel laboratorio riscriviamo il messaggio così:

```
ERRORE: questo strumento non contiene c. 4r r. 12. Righe disponibili: c. 4r r. 10, c. 4r r. 15, c. 4r r. 17. L'assenza non dice nulla sul manoscritto.
```

Ora il modello sa tre cose: che si tratta di un errore, che cosa può chiedere invece, e che non deve trarre conclusioni sul manoscritto. Nella Messages API esiste anche un campo apposito, `is_error`, che il programma può mettere a vero per marcare il risultato come errore.

È lo stesso principio del profilo del testimone, che dice di sé: «allarga ciò che accetti, non restringe ciò che leggi». Uno strumento deve dire con precisione che cosa sa e che cosa non sa.

### Nel vostro lavoro: dove sta il confine fra modello e harness

Pensate ora alla vostra pratica con i due modelli. Quando caricate un'immagine di A 31 in una chat e incollate il Prompt A, non c'è nessuno strumento: il modello vede l'immagine nel contesto e genera la trascrizione. Quando invece lavorate in Claude Code, ogni lettura di file, ogni esecuzione di script, ogni ricerca è una richiesta del modello eseguita dall'harness, e l'harness vi chiede il permesso prima delle azioni che possono modificare qualcosa.

La distinzione ha una conseguenza pratica per il protocollo. La garanzia V1 chiede di dichiarare l'ambiente: modello, versione, prompt, parametri. In un uso agentico, l'ambiente comprende anche gli strumenti e le loro descrizioni. Due esecuzioni con lo stesso modello e lo stesso prompt ma con strumenti descritti diversamente non sono la stessa esecuzione. Se un giorno un agente preparerà le righe del log, le descrizioni dei suoi strumenti andranno versionate come si versionano il Prompt A e il Prompt B.

### Verifica

<details><summary>A che cosa serve l'etichetta `id` di una richiesta di strumento?</summary>

A collegare ogni risultato alla richiesta che l'ha prodotto. Il modello può chiedere più strumenti nello stesso turno, e il programma deve rimandare ciascun risultato con l'etichetta giusta.
</details>

<details><summary>Perché le descrizioni degli strumenti hanno un costo anche quando lo strumento non viene usato?</summary>

Perché entrano nel contesto a ogni chiamata del modello, insieme alle istruzioni. Occupano token, e quindi tempo e denaro, a ogni passo.
</details>

<details><summary>Che cosa c'era di sbagliato nel messaggio «nessuna riga 12 a c. 4r nel tratto trascritto»?</summary>

Descriveva il manoscritto invece di descrivere lo strumento. Un modello poteva concluderne che c. 4r ha meno di dodici righe. Il messaggio corretto dice che lo strumento non contiene quella riga, elenca le righe disponibili e avverte che l'assenza non dice nulla sul manoscritto.
</details>

## Livello 3 · Esperto

### Da dove viene la capacità di chiamare strumenti

L'idea di far usare strumenti a un modello linguistico è più vecchia delle API che usate oggi. Fra i lavori che l'hanno resa concreta, tre sono utili da conoscere.

**WebGPT** (Nakano e altri, OpenAI, 2021) addestrò un modello a usare un browser testuale con comandi come «cerca», «clicca», «cita», per rispondere a domande con fonti. I comandi erano testo generato dal modello ed eseguito da un ambiente esterno: esattamente lo schema richiesta, esecuzione, risultato.

**Toolformer** (Schick e altri, Meta, 2023) mostrò che un modello poteva imparare *da sé* dove inserire chiamate a strumenti (una calcolatrice, un motore di ricerca, un sistema di traduzione, un calendario, un sistema di domande e risposte). Il criterio era semplice: si teneva una chiamata nei dati di addestramento solo se il suo risultato rendeva più probabile il testo che seguiva. In altre parole, lo strumento veniva tenuto se riduceva la perdita del modello.

**ReAct** (Yao e altri, 2022), che vedremo nella lezione 7.4, mostrò che bastavano pochi esempi nel prompt per far alternare a un modello ragionamento e azioni.

Nei modelli attuali la capacità è appresa nel post-training, su grandi quantità di esempi di chiamate, e il formato è fissato dal fornitore. Il formato esatto, cioè quali token speciali delimitano la richiesta, non è documentato pubblicamente in tutti i suoi dettagli: quello che vedete nell'API è una rappresentazione JSON che il fornitore traduce da e verso il formato interno.

### Il formato come contratto

Dal punto di vista di chi scrive l'harness, il protocollo di chiamata è un **contratto** a quattro clausole:

1. la richiesta ha un nome che corrisponde a uno strumento dichiarato;
2. gli argomenti rispettano lo schema;
3. ogni richiesta riceve esattamente un risultato, con la stessa etichetta;
4. il risultato è testo (o, in alcune API, immagini e documenti) che il modello leggerà come qualunque altro testo.

La clausola 2 è la più fragile. Il modello genera gli argomenti token per token, come genera tutto il resto, e quindi può sbagliarli: un campo con il nome sbagliato, un numero scritto come stringa, un valore fuori elenco. Esistono due rimedi, che vedremo nella prossima lezione. Il primo è **validare** gli argomenti prima di eseguire, e restituire un errore chiaro. Il secondo, offerto da alcuni fornitori come modalità «rigorosa» (in inglese *strict*), è **vincolare la generazione**: a ogni passo si escludono i token che renderebbero l'output non conforme allo schema, così che la richiesta sia valida per costruzione. È la stessa idea dei filtri sulla distribuzione che avete visto nel modulo 6 con top-k e top-p, solo che qui il filtro è una grammatica.

### Il costo nascosto: ogni passo è una chiamata intera

C'è infine un aspetto quantitativo da fissare. Ogni ripresa, il momento 5, è una chiamata completa al modello con tutto il contesto. Se un compito richiede dieci strumenti in sequenza, il modello viene chiamato undici volte, e ogni volta rilegge l'intero contesto, che intanto è cresciuto. Nella lezione 4.6 avete visto che la KV cache evita di ricalcolare i token già elaborati *dentro* una generazione; fra una chiamata e l'altra, i fornitori offrono meccanismi analoghi (il *prompt caching*) che riutilizzano il prefisso comune del contesto. Ma il prefisso deve essere identico byte per byte: è uno dei motivi per cui le descrizioni degli strumenti si mettono all'inizio e non si cambiano durante il ciclo.

### Letture del livello 3

- Nakano e altri, *WebGPT: Browser-assisted question-answering with human feedback*, 2021.
- Schick e altri, *Toolformer: Language Models Can Teach Themselves to Use Tools*, 2023: sezione 2, il criterio di filtraggio delle chiamate.
- [Documentazione Anthropic sull'uso degli strumenti](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview): il formato reale di `tool_use` e `tool_result`.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Il programma del laboratorio, eseguito e letto riga per riga | 30 min | i cinque momenti nel codice | in quale riga avviene l'esecuzione, e chi la fa? |
| 2 | [Documentazione Anthropic sull'uso degli strumenti](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview), panoramica | 40 min | l'esempio con `tool_use`, `tool_result`, `stop_reason` | che cosa deve fare il programma quando `stop_reason` vale `tool_use`? |
| 3 | [Lilian Weng, *LLM Powered Autonomous Agents*](https://lilianweng.github.io/posts/2023-06-23-agent/), 2023, sezione «Tool Use» | 40 min | la rassegna di sistemi che usano strumenti | quali di questi sistemi hanno imparato a usare strumenti nell'addestramento, e quali solo con il prompt? |
| 4 | Schick e altri, *Toolformer*, 2023, sezioni 1 e 2 | 60 min | la figura con le chiamate inserite nel testo | perché tenere una chiamata solo se riduce la perdita è un criterio sensato? |
| 5 | Una sessione di Claude Code su una copia della cartella del protocollo | 30 min | ogni volta che l'harness vi chiede un permesso | quali richieste del modello l'harness esegue senza chiedere, e quali no? |

## Percorsi trasversali che passano da qui

- **Costruire un agente per la trascrizione** (moduli 4 → 7 → 8 → 9): è la lezione di partenza del percorso; senza il protocollo di chiamata non si capisce che cosa faccia un agente.
- **Dal manoscritto al modello** (moduli 3 → 4 → 6 → 7): chiude la catena dal token al testo generato mostrando che anche un'«azione» è testo generato, con una forma che un programma sa leggere.

## Laboratorio 7.1 · Lo scambio di messaggi, a mano

**Che cosa vi serve**: Python 3, nient'altro. Per il passo 5, Claude Code o un'altra applicazione che mostri le chiamate di strumenti. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Copiate il programma in `messaggi.py` ed eseguitelo con `python3 messaggi.py`.

```python
# Lezione 7.1 - Che cosa passa davvero fra il programma e il modello.
# Nessuna rete neurale e nessuna chiamata in rete: ricostruiamo a mano i messaggi
# nel formato della Messages API di Anthropic (forma semplificata) e li stampiamo.
import json

def mostra(titolo, oggetto):
    testo = json.dumps(oggetto, ensure_ascii=False)
    print(f"--- {titolo} ({len(testo)} caratteri)")
    print(testo)

# 1. DICHIARAZIONE: lo strumento come lo descrive chi scrive l'applicazione.
strumento = {
    "name": "leggi_riga",
    "description": "Restituisce il testo diplomatico validato di una riga di A 31. "
                   "Usalo quando ti serve la lezione accolta dall'editore per una riga precisa.",
    "input_schema": {
        "type": "object",
        "properties": {"carta": {"type": "string"}, "riga": {"type": "integer"}},
        "required": ["carta", "riga"],
    },
}

# La "funzione vera", che vive nel programma e che il modello non vede mai.
TESTO = {("4r", 10): "diede segne della futura Santità",
         ("4r", 15): "cose di deuotione, fu sempre diuotis",
         ("4r", 17): "dieci fù mesa di suo Padre nel"}
def leggi_riga(carta, riga):
    return TESTO.get((carta, riga), f"nessuna riga {riga} a c. {carta} nel tratto trascritto")

richiesta = {"tools": [strumento],
             "messages": [{"role": "user", "content": "Che cosa c'è scritto a c. 4r, riga 10?"}]}
mostra("1. richiesta del programma al modello", richiesta)

# 2. RICHIESTA DI STRUMENTO: ciò che il modello genera (qui scritto a mano).
risposta_modello = {"role": "assistant", "stop_reason": "tool_use",
                    "content": [{"type": "tool_use", "id": "toolu_01",
                                 "name": "leggi_riga", "input": {"carta": "4r", "riga": 10}}]}
mostra("2. risposta del modello: una richiesta, non un'azione", risposta_modello)

# 3. ESECUZIONE: la fa il programma (l'harness), non il modello.
blocco = risposta_modello["content"][0]
esito = leggi_riga(**blocco["input"])

# 4. RISULTATO: torna nel contesto come un nuovo messaggio, legato all'id della richiesta.
risultato = {"role": "user", "content": [{"type": "tool_result",
                                          "tool_use_id": blocco["id"], "content": esito}]}
mostra("3-4. risultato rimesso nel contesto", risultato)

# 5. RIPRESA: alla chiamata successiva il modello rilegge TUTTO.
contesto = richiesta["messages"] + [{"role": "assistant", "content": risposta_modello["content"]}, risultato]
totale = len(json.dumps({"tools": [strumento], "messages": contesto}, ensure_ascii=False))
print(f"--- 5. alla seconda chiamata il modello riceve {len(contesto)} messaggi, {totale} caratteri")
print(f"    di cui {len(json.dumps(strumento, ensure_ascii=False))} solo per descrivere lo strumento")
```

Le ultime righe dell'output devono essere:

```
--- 3-4. risultato rimesso nel contesto (128 caratteri)
{"role": "user", "content": [{"type": "tool_result", "tool_use_id": "toolu_01", "content": "diede segne della futura Santità"}]}
--- 5. alla seconda chiamata il modello riceve 3 messaggi, 684 caratteri
    di cui 320 solo per descrivere lo strumento
```

Le tre righe di `TESTO` sono quelle del diplomatico validato di c. 4r (righe 10, 15 e 17). Domanda: in quale riga del programma avviene davvero la «lettura», e chi la esegue?

<details><summary>Risposta</summary>

Nella riga `esito = leggi_riga(**blocco["input"])`. La esegue il programma, cioè l'harness. Il modello ha prodotto solo il dizionario `risposta_modello`, che nel nostro caso è scritto a mano.
</details>

### Passo 2. Chiedete una riga che lo strumento non ha

Nella risposta del modello cambiate `"riga": 10` in `"riga": 12`. Eseguite. Il risultato diventa:

```
{"role": "user", "content": [{"type": "tool_result", "tool_use_id": "toolu_01", "content": "nessuna riga 12 a c. 4r nel tratto trascritto"}]}
--- 5. alla seconda chiamata il modello riceve 3 messaggi, 697 caratteri
```

Domanda: aprite il diplomatico di A 31. La riga 12 di c. 4r esiste? Che cosa potrebbe concludere un modello da questo messaggio?

<details><summary>Risposta</summary>

Esiste: è «in quella età molto deuota humile,». Il messaggio è falso sul manoscritto, perché parla del «tratto trascritto» quando dovrebbe parlare del contenuto dello strumento. Un modello potrebbe concluderne che c. 4r ha meno di dodici righe, o che la riga è perduta.
</details>

### Passo 3. Riscrivete il messaggio d'errore

Tenendo la riga 12, sostituite la funzione `leggi_riga` con questa:

```python
def leggi_riga(carta, riga):
    if (carta, riga) in TESTO:
        return TESTO[(carta, riga)]
    disponibili = ", ".join(f"c. {c} r. {r}" for c, r in sorted(TESTO))
    return (f"ERRORE: questo strumento non contiene c. {carta} r. {riga}. "
            f"Righe disponibili: {disponibili}. L'assenza non dice nulla sul manoscritto.")
```

L'output del risultato deve diventare:

```
--- 3-4. risultato rimesso nel contesto (246 caratteri)
{"role": "user", "content": [{"type": "tool_result", "tool_use_id": "toolu_01", "content": "ERRORE: questo strumento non contiene c. 4r r. 12. Righe disponibili: c. 4r r. 10, c. 4r r. 15, c. 4r r. 17. L'assenza non dice nulla sul manoscritto."}]}
--- 5. alla seconda chiamata il modello riceve 3 messaggi, 802 caratteri
```

Domanda: il messaggio è diventato più lungo di 118 caratteri. Ne vale la pena?

<details><summary>Risposta</summary>

Sì. Il messaggio è più lungo, ma permette al modello di correggersi al passo successivo (chiedendo una riga disponibile) e gli impedisce di trarre conclusioni false sul manoscritto. Un passo in più per un errore di interpretazione costa molto più di 118 caratteri.
</details>

### Passo 4. Il prezzo della descrizione

Riportate la funzione e la riga 10 come all'inizio. Nella descrizione dello strumento sostituite la riga che comincia con `"Usalo quando` con queste due:

```python
                   "Usalo quando ti serve la lezione accolta dall'editore per una riga precisa. "
                   "Non usarlo per righe che non sono ancora state validate: restituirebbe un rifiuto, non un testo.",
```

Eseguite. Le ultime due righe diventano:

```
--- 5. alla seconda chiamata il modello riceve 3 messaggi, 781 caratteri
    di cui 417 solo per descrivere lo strumento
```

Domanda: se un agente usa questo strumento in un ciclo di venti passi, quanti caratteri in più gli è costata la nuova frase?

<details><summary>Risposta</summary>

Circa 97 caratteri a chiamata (da 320 a 417), moltiplicati per ogni chiamata del modello: in venti passi, circa duemila caratteri. Non è molto per uno strumento; diventa molto con trenta strumenti. È il compromesso fra precisione delle descrizioni e costo del contesto.
</details>

### Passo 5. Osservate un harness vero

Aprite Claude Code in una **copia** della cartella del protocollo (non nell'originale). Chiedete: «Quante volte compare `fù` nel diplomatico di A 31, e quante `fu`?». Osservate, senza approvare nulla che modifichi file:

1. quali strumenti chiama il modello, e con quali argomenti;
2. quali chiamate l'harness esegue senza chiedere e quali vi sottopone;
3. se la risposta finale cita un numero che compare davvero nei risultati degli strumenti.

Confrontate poi la risposta con il profilo del testimone, che registra 15 `fù` e un solo `fu`.

<details><summary>Che cosa osservare</summary>

Vedrete richieste di ricerca o lettura, con argomenti espliciti, e i loro risultati. Le letture in genere procedono senza chiedere, mentre le modifiche richiedono un permesso: è l'harness, non il modello, a decidere. Se il conteggio del modello diverge da quello del profilo, cercate la causa nei risultati degli strumenti (per esempio una ricerca che non distingue `fù` da `Fù`, o che conta anche le note editoriali): il modello ragiona su quello che gli strumenti gli hanno scritto.
</details>
