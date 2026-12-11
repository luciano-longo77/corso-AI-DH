# Lezione 9.1 · Workflow o agente: chi decide il percorso

**Parte**: Modulo 9 · Architetture e protocolli · lezione 1 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, un'ora · laboratorio, un'ora
**Percorsi**: P3, P6

## Dove eravamo rimasti

Nel modulo 7 avete smontato un agente nei suoi quattro pezzi: un modello, degli strumenti, un ciclo, un ambiente su cui agire. Avete visto che il modello non esegue niente: scrive una richiesta, il programma che lo ospita la esegue, e il risultato torna nel contesto. Nel modulo 8 avete visto che quel contesto è l'unica memoria del modello, che costa, che si degrada quando è lungo, e che va progettato.

Adesso abbiamo tutti i pezzi. La domanda di questo modulo è come metterli insieme. E la prima domanda, quella da cui dipendono tutte le altre, è semplicissima da formulare: **chi decide che cosa si fa dopo?** Voi, scrivendolo in anticipo, oppure il modello, giro dopo giro? La risposta divide i sistemi in due famiglie, i workflow e gli agenti, e oggi impariamo a distinguerle e a scegliere.

## Livello 1 · Essenziale

### Partiamo da due istruzioni a un collaboratore

Immaginate di avere un borsista. Gli potete dare due tipi di istruzioni molto diversi.

Il primo tipo è una procedura. «Per ogni unità di A 31: prima il Prompt A su Gemini, poi il Prompt A su Claude, poi mi porti le due bozze e io valido; poi il Prompt B su tutti e due i modelli; poi di nuovo da me; poi registri gli interventi nel log.» Il borsista deve essere bravo in ogni passo, ma non decide quali passi fare né in che ordine. L'ordine l'avete deciso voi, e l'avete scritto.

Il secondo tipo è un obiettivo. «Trovami tutte le edizioni a stampa di vite di monache palermitane fra Cinque e Seicento.» Qui non potete scrivere la procedura, perché non la conoscete. Quanti cataloghi interrogare? Con quali parole? Se una scheda rimanda a una raccolta, la si apre? Se un titolo è in latino, si cerca anche la forma volgare? Il borsista decide strada facendo, in base a quello che trova.

Nessuno dei due modi è migliore in assoluto. Il primo è prevedibile e controllabile; il secondo è flessibile. E voi, senza pensarci, scegliete l'uno o l'altro secondo il compito.

### La stessa distinzione, per un sistema con un modello

Con i modelli linguistici succede esattamente la stessa cosa, e la letteratura le ha dato due nomi.

- In un **workflow** (letteralmente «flusso di lavoro») il percorso lo decide chi scrive il programma. Il codice stabilisce: prima il passo A, poi il passo B, poi, se una certa condizione è vera, il passo C. Il modello lavora dentro ciascun passo, ma non sceglie il percorso.
- In un **agente** il percorso lo decide il modello. Riceve un obiettivo e un insieme di strumenti, e a ogni giro del ciclo sceglie quale strumento usare, con quali argomenti, e quando fermarsi.

Questa formulazione viene da un testo che è diventato un riferimento per chi costruisce questi sistemi: *Building effective agents*, pubblicato da Anthropic nel dicembre 2024. Notate che la distinzione non dipende dal modello, che può essere lo stesso, né dagli strumenti, che possono essere gli stessi. Dipende da una sola cosa: **dove sta scritto il percorso**. Nel codice, o nelle scelte del modello.

### Il mattone comune: il modello «aumentato»

Prima di andare avanti, fissiamo il pezzo da cui partono entrambe le famiglie. Lo stesso testo lo chiama *augmented LLM*, il modello aumentato: un modello a cui si aggiungono tre capacità.

- Il **recupero** (*retrieval*): cercare informazioni fuori dai propri parametri, per esempio in un archivio di documenti. Ne parliamo nel modulo 11.
- Gli **strumenti** (*tools*): agire, cioè leggere file, eseguire programmi, interrogare servizi. Li avete visti nel modulo 7.
- La **memoria**: conservare informazioni fra un passo e l'altro, di solito su file. L'avete vista nel modulo 8.

Un workflow è fatto di più chiamate a modelli aumentati, collegate dal codice. Un agente è un modello aumentato lasciato libero di girare nel proprio ciclo. Il mattone è lo stesso; cambia chi lo muove.

### Il vostro protocollo è un workflow, e non per caso

Guardate il § 3 del [Protocollo](REPO:protocollo/Protocollo_v1.2.md), la procedura per ogni unità digitale: Prompt A su Gemini, registrazione; Prompt A su Claude, registrazione; validazione umana del livello A; Prompt B sui due modelli; validazione umana del livello B; arresto e marcatura `non_delegabile` nei casi previsti. Sono passi numerati, in ordine fisso. È un workflow.

E non è una scelta di comodo. Il README del repository dice che il modello opera come «acceleratore sotto supervisione, non come decisore», e il principio P3 dice: «l'AI propone, l'editore dispone». In un'edizione il percorso fa parte del metodo dichiarato. Se a ogni unità fosse il modello a decidere come procedere, quel percorso non sarebbe dichiarabile in anticipo né ripetibile. Il vostro protocollo, insomma, è un **workflow deliberato**, e questa lezione vi dà le parole per difendere la scelta.

### Perché non sempre un agente?

Viene spontaneo pensare che un agente sia «più intelligente» e quindi preferibile. La raccomandazione principale di *Building effective agents* va nella direzione opposta: **partire dalla soluzione più semplice**, e aggiungere autonomia solo quando serve davvero. Perché?

Facciamo un esperimento. Nel laboratorio c'è un piccolo programma che esegue lo stesso compito in quattro passi in due modi. Il workflow li esegue in ordine, sempre. L'«agente», il cui modello è simulato con una scelta casuale, decide da sé il passo successivo: di solito sceglie quello giusto, a volte ne ripete uno, a volte dichiara di aver finito troppo presto. Lo facciamo girare mille volte sullo stesso compito. Ecco che cosa succede:

| | workflow | agente simulato |
|---|---|---|
| percorsi diversi su 1000 esecuzioni | 1 | 138 |
| passi, minimo e massimo | 4 e 4 | 0 e 8 |
| compito completo | 100% | 70,3% |

Centotrentotto percorsi diversi per lo stesso compito. E quasi tre volte su dieci l'agente si ferma prima di aver fatto tutto. È un modello giocattolo, i numeri dipendono dalle probabilità che ho scelto io; ma i due fenomeni, la variabilità del percorso e la **chiusura prematura**, sono esattamente quelli che si osservano negli agenti veri, e che il modulo 7 elencava fra i loro fallimenti tipici.

Il workflow, al contrario, ha un solo percorso. Si può descrivere prima, si può valutare passo per passo, costa sempre lo stesso.

### Quando, allora, un agente?

Quando il percorso **non si può scrivere in anticipo**. Tornate al borsista e ai cataloghi: il numero e l'ordine dei passi dipendono da quello che si trova. Oppure: cercare un errore in un programma che non conoscete, esplorare un archivio digitale sconosciuto, ricostruire la storia di un fondo a partire da rimandi incrociati. In questi compiti un workflow dovrebbe prevedere tutte le strade possibili, e non può.

Per decidere, fatevi quattro domande.

1. **Conosco i passi?** Se sì, scriveteli: workflow.
2. **Mi serve che il percorso sia ripetibile e dichiarabile?** In un metodo editoriale quasi sempre sì: workflow.
3. **Quanto costa un errore, e chi se ne accorge?** Se un errore costa molto e si vede poco, meno autonomia.
4. **Posso verificare l'esito?** Un agente è accettabile se il suo risultato si controlla facilmente: un elenco di edizioni con segnature e link si verifica; una normalizzazione «fatta bene» no, se non rifacendola.

E una quinta domanda, che si dimentica spesso: **serve davvero un modello?** Controllare che ogni richiamo del diplomatico sia seguito da un cambio di carta è una regola: un programma di dieci righe lo fa sempre, gratis, senza sbagliare. Mettere un modello dove basta una regola aggiunge solo costo e incertezza.

### Uno spettro, non due caselle

Conviene allora pensare a una scala, dal meno al più autonomo:

1. un **programma** senza modello;
2. una **singola chiamata** al modello;
3. un **workflow**, cioè più chiamate in un percorso scritto;
4. un **agente** con limiti stretti (pochi strumenti, pochi passi, conferma umana);
5. un **agente** con ampia autonomia.

La regola pratica è salire di un gradino solo quando quello sotto non basta, e saper dire perché. Le prossime lezioni del modulo vi daranno gli schemi per costruire i gradini 3 e 4.

### Verifica

<details><summary>Qual è la differenza essenziale fra un workflow e un agente?</summary>

Chi decide la sequenza dei passi: nel workflow il codice, scritto in anticipo; nell'agente il modello, a ogni giro del ciclo. Modello e strumenti possono essere gli stessi.
</details>

<details><summary>Perché il protocollo di A 31 è un workflow e non un agente?</summary>

Perché la procedura del § 3 fissa i passi e il loro ordine, con la validazione umana fra un passo e l'altro. È una scelta di metodo: il percorso fa parte di ciò che si dichiara e deve essere ripetibile; il modello è un acceleratore sotto supervisione, non un decisore.
</details>

<details><summary>Che cosa vuol dire «chiusura prematura», e perché riguarda gli agenti più dei workflow?</summary>

È il caso in cui il sistema dichiara finito un compito a metà. In un agente la decisione di fermarsi la prende il modello; in un workflow il percorso finisce quando finiscono i passi scritti nel codice.
</details>

### Riepilogo in cinque righe

1. Workflow e agente si distinguono per chi decide il percorso: il codice o il modello.
2. Il mattone comune è il modello aumentato: recupero, strumenti, memoria.
3. Il workflow è prevedibile, valutabile, ripetibile; l'agente è flessibile e variabile.
4. Si sceglie l'agente solo quando i passi non si possono scrivere in anticipo, e l'esito si può verificare.
5. Il protocollo di A 31 è un workflow deliberato, coerente con il principio «l'AI propone, l'editore dispone».

## Livello 2 · Approfondito

### Il prezzo dell'autonomia, in tre voci

Al livello 1 abbiamo visto la variabilità. Ora mettiamo dei numeri sulle tre voci di costo di un agente.

**Affidabilità.** Se un compito richiede k passi, e ciascuno riesce con probabilità p, la probabilità che riescano tutti è p elevato alla k. Il programma del laboratorio la calcola:

| p di ogni passo | 4 passi | 10 passi | 20 passi |
|---|---|---|---|
| 0,99 | 0,96 | 0,90 | 0,82 |
| 0,95 | 0,81 | 0,60 | 0,36 |
| 0,90 | 0,66 | 0,35 | 0,12 |

Questa formula vale per entrambe le famiglie, ma pesa diversamente. In un workflow k è fissato e piccolo, e fra un passo e l'altro potete mettere un controllo che ferma la catena. In un agente k non si conosce in anticipo, e gli errori si sommano lungo il ciclo: un'osservazione fraintesa al passo 3 guida un'azione sbagliata al passo 4, il cui risultato sembra confermare l'errore.

**Costo.** Ricordate dal modulo 8: a ogni chiamata il modello rilegge tutto il contesto. Facciamo un esempio costruito. Un agente parte con 2.000 token di istruzioni e compito, e ogni giro aggiunge 1.000 token fra richiesta e risultato. In dieci giri il modello elabora in ingresso 2.000 + 3.000 + … + 11.000 token, cioè 65.000 token. Un workflow di quattro chiamate indipendenti da 3.000 token l'una ne elabora 12.000. Il costo dell'agente cresce più che linearmente con il numero di passi; quello del workflow cresce linearmente.

**Valutazione.** Un workflow si valuta passo per passo: sapete che cosa entra e che cosa deve uscire da ciascuna fase. Un agente si valuta sull'esito e sulla traiettoria, e due esecuzioni dello stesso compito possono avere traiettorie diverse e lo stesso esito, o la stessa traiettoria e esiti diversi. Il modulo 10 tornerà su questo.

### Dichiarare prima, registrare dopo

C'è un'altra differenza, che per voi pesa più delle altre. Un workflow si può **dichiarare prima** di eseguirlo. Guardate [PARAMETRI](REPO:docs/PARAMETRI.md): la procedura del lotto 2 è «dichiarata prima dell'esecuzione», con le fonti, il valore di K, l'ampiezza del lotto e perfino i criteri per chiuderlo in anticipo. È esattamente ciò che si può fare con un workflow.

Un agente, invece, si può solo **registrare dopo**. Potete dichiarare in anticipo il modello, gli strumenti, il limite di passi, ma non il percorso: quello lo saprete leggendo il registro dell'esecuzione. Per una garanzia come la V1 del protocollo, la dichiarazione dell'ambiente, non è un dettaglio. Un percorso che cambia a ogni esecuzione è una variabile in più da misurare.

### Il controllo che il laboratorio rivela

Nel laboratorio vedrete un dettaglio istruttivo. Togliendo all'agente simulato la possibilità di fermarsi presto, il compito risulta completo nel 100% dei casi. Ma «completo» vuol dire soltanto che tutti e quattro i passi sono stati eseguiti almeno una volta. Se si controlla anche che siano stati eseguiti **nell'ordine giusto**, per esempio che il log non sia stato scritto prima della normalizzazione, la percentuale scende al 66,8%.

La lezione è generale: il criterio con cui un agente decide di aver finito, e il criterio con cui voi controllate che abbia finito, devono essere espliciti e abbastanza stretti. Un controllo largo fa sembrare riuscito un lavoro fatto male.

### Nel vostro lavoro: dove un agente avrebbe senso

Allora nel vostro progetto gli agenti non servono? Non è così. Servono dove il percorso non si può scrivere. Guardate il registro delle decisioni di lettura nelle [note editoriali](REPO:data/trascrizioni/A31_note-editoriali.md): alcune voci sono segnate *(verifica documentaria)*, per esempio la denominazione **San Giovanni del Riglione** o la **Casa Professa**. Le note dicono che sono «le sole che restino aperte», perché identificare un'istituzione o un toponimo «richiede riscontri fuori dal testo».

Ecco un compito adatto a un agente: cercare in repertori e cataloghi le attestazioni di una denominazione, seguire i rimandi, raccogliere le fonti. Ma con tre condizioni. Un limite di passi. Strumenti di sola lettura. E soprattutto un risultato **verificabile**: un elenco di fonti con segnature, pagine e link, che voi controllate. Non «la maiuscola è giusta», ma «ecco dove l'ho trovata». La decisione N8 resta vostra.

E il passo che decide la forma a testo resta dentro il workflow. È un'architettura ibrida, che vedremo spesso: un workflow con, in un punto preciso e circoscritto, un passo agentico.

### Verifica

<details><summary>Un agente fa in media dieci passi, ciascuno riuscito con probabilità 0,95. Qual è la probabilità che riescano tutti?</summary>

0,95 elevato alla 10, circa 0,60. Quattro volte su dieci almeno un passo va storto, e in un agente gli errori tendono a propagarsi ai passi successivi.
</details>

<details><summary>Perché il costo in token di un agente cresce più che linearmente con il numero di passi?</summary>

Perché a ogni giro il modello rilegge tutto il contesto, che nel frattempo si è allungato con le richieste e i risultati dei giri precedenti. La somma dei contesti cresce circa con il quadrato del numero di giri.
</details>

<details><summary>Perché la verifica documentaria delle voci N8 si presta a un agente, e la decisione N8 no?</summary>

La ricerca delle attestazioni ha un percorso imprevedibile e produce un risultato verificabile (fonti, segnature, link). La decisione sulla maiuscola è una decisione editoriale che il protocollo riserva all'editore.
</details>

## Livello 3 · Esperto

### Due oggetti matematici diversi

Formalmente, un workflow è un **grafo fissato**: nodi che sono chiamate al modello o a programmi, archi che dicono che cosa segue a che cosa, eventualmente con condizioni. Il grafo esiste prima dell'esecuzione e si può disegnare.

Un agente è invece una **politica**: una funzione π che, dato il contesto c al passo t, sceglie l'azione a(t) = π(c(t)), dove a è una chiamata di strumento o la risposta finale. Il contesto al passo successivo è c(t+1) = c(t) + a(t) + o(t), dove o(t) è l'osservazione restituita dall'ambiente. Il grafo, qui, non esiste prima: è la traccia lasciata dall'esecuzione. È lo schema ReAct (Yao e altri, 2022) del modulo 7: ragionamento, azione, osservazione, ripetuti.

Da questa differenza seguono le proprietà che avete visto. Il numero di passi T di un agente è una variabile aleatoria, con una distribuzione che dipende dal compito e dalla politica. Il costo in ingresso è circa la somma dei contesti, cioè T · c0 + d · T(T−1)/2, dove c0 è il contesto iniziale e d la crescita per passo: quadratico in T. E la probabilità di successo, se gli errori fossero indipendenti, sarebbe il prodotto delle probabilità dei singoli passi; ma non lo sono, perché ogni azione dipende dalle osservazioni precedenti, e un errore cambia la distribuzione dei passi successivi.

### Che cosa dice la ricerca sul confronto

Due risultati da conoscere. Il primo viene da Kapoor e altri, *AI Agents That Matter* (2024): molti confronti pubblicati fra agenti trascuravano il costo, e linee di base semplici, come ripetere più volte una chiamata e scegliere, risultavano spesso competitive con architetture agentiche complesse a una frazione del costo. La loro raccomandazione è valutare sempre accuratezza e costo insieme.

Il secondo è il resoconto di Anthropic sul proprio sistema di ricerca multi-agente (*How we built our multi-agent research system*, 2025). Il sistema rendeva molto meglio di un agente singolo nei compiti di ricerca aperta, ma secondo quanto riportato un agente consuma circa quattro volte i token di una conversazione, e un sistema multi-agente circa quindici volte. Gli autori lo dicono esplicitamente: conviene solo quando il valore del compito giustifica il costo.

### Il determinismo, a due livelli

Un'ultima precisazione, perché è facile confondersi. Un workflow ha un **percorso** deterministico, ma le chiamate al modello dentro i passi non lo sono: è il motivo per cui il vostro protocollo ha il loop K e la garanzia V7. Un agente aggiunge una seconda fonte di variabilità, il percorso stesso. Nelle note editoriali la variabilità che misurate è solo la prima: le passate dello stesso modello divergono riga per riga, mentre i passi della procedura sono sempre gli stessi. Con un agente dovreste misurare anche la seconda.

### Letture del livello 3

- Anthropic (E. Schluntz, B. Zhang), *Building effective agents*, dicembre 2024: le definizioni e la raccomandazione di semplicità.
- Kapoor, Stroebl, Siegel, Nadgir, Narayanan, *AI Agents That Matter*, 2024: costo e accuratezza insieme.
- Anthropic, *How we built our multi-agent research system*, 2025: quando l'autonomia ripaga.
- Yao e altri, *ReAct: Synergizing Reasoning and Acting in Language Models*, 2022.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Anthropic, [*Building effective agents*](https://www.anthropic.com/engineering/building-effective-agents), fino a «Building block: The augmented LLM» compresa | 30 min | la definizione di workflow e agente; il «modello aumentato» | dove collochereste la procedura del § 3 del Protocollo? |
| 2 | Lo stesso testo, sezioni «When (and when not) to use agents» e «Agents» | 20 min | le condizioni in cui un agente conviene | quali delle quattro domande di questa lezione ritrovate nel testo? |
| 3 | Kapoor e altri, *AI Agents That Matter*, 2024, introduzione e conclusioni | 45 min | la critica ai confronti che ignorano il costo | che cosa sarebbe, nel vostro progetto, una «linea di base semplice»? |
| 4 | Anthropic, [*How we built our multi-agent research system*](https://www.anthropic.com/engineering/multi-agent-research-system) | 40 min | i dati sul consumo di token | per quale compito del vostro progetto il costo varrebbe la pena? |
| 5 | [Protocollo](REPO:protocollo/Protocollo_v1.2.md), § 3, e [PARAMETRI](REPO:docs/PARAMETRI.md), lotto 2 | 30 min | che cosa è dichiarato prima dell'esecuzione | che cosa non potreste dichiarare prima, se il lotto 2 lo facesse un agente? |

## Percorsi trasversali che passano da qui

- **Costruire un agente per la trascrizione** (moduli 4 → 7 → 8 → 9): questa è la lezione in cui si decide se costruirlo davvero, un agente, o un workflow. La risposta per il cuore del protocollo è un workflow, con eventuali passi agentici circoscritti.
- **L'AI in un progetto di ricerca** (moduli 9 → 10 → 11 → 12): la scelta fra workflow e agente è anche una scelta di costi, di dichiarabilità e di responsabilità, cioè di governance del progetto.

## Laboratorio 9.1 · Lo stesso compito, due architetture

**Che cosa vi serve**: Python 3, nient'altro. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Copiate il programma in un file `workflow_agente.py` ed eseguitelo con `python3 workflow_agente.py`.

```python
# Lo stesso compito eseguito da un workflow e da un "agente" simulato.
# Il modello è finto: una politica casuale scritta a mano al posto della rete
# neurale. Serve a vedere che cosa cambia quando il percorso lo sceglie il modello.
import random
from collections import Counter

PASSI = ["leggi_diplomatica", "applica_norma", "controlla_marcatori", "scrivi_log"]
P_GIUSTO = 0.75      # probabilità che l'agente scelga il passo che serve davvero
P_FINE = 0.08        # probabilità, a ogni giro, di dichiarare finito il compito
LIMITE = 12          # limite di passi imposto dall'harness

def workflow():
    return list(PASSI)                      # il percorso è scritto nel codice

def agente(rng):
    fatti, percorso = set(), []
    while len(percorso) < LIMITE:
        if rng.random() < P_FINE:           # chiusura (forse prematura)
            return percorso, "dichiarato finito"
        mancanti = [p for p in PASSI if p not in fatti]
        if not mancanti:
            return percorso, "dichiarato finito"
        if rng.random() < P_GIUSTO:
            azione = mancanti[0]
        else:
            azione = rng.choice(PASSI)      # passo inutile o ripetuto
        percorso.append(azione)
        fatti.add(azione)
    return percorso, "fermato dal limite"

def completo(percorso):
    return all(p in percorso for p in PASSI)

print("workflow:", " -> ".join(workflow()))
print()

rng = random.Random(42)
corse = [agente(rng) for _ in range(1000)]
lunghezze = [len(p) for p, _ in corse]
percorsi_distinti = Counter(tuple(p) for p, _ in corse)
print("agente, 1000 esecuzioni dello stesso compito")
print(f"  passi in media:          {sum(lunghezze) / len(lunghezze):.2f}")
print(f"  passi minimo / massimo:  {min(lunghezze)} / {max(lunghezze)}")
print(f"  percorsi diversi:        {len(percorsi_distinti)}")
print(f"  compito completo:        {sum(completo(p) for p, _ in corse) / 10:.1f}%")
print(f"  fermati dal limite:      {sum(m == 'fermato dal limite' for _, m in corse) / 10:.1f}%")
print("  i tre percorsi più frequenti:")
for perc, n in percorsi_distinti.most_common(3):
    print(f"    {n:4d} volte  {' -> '.join(perc) if perc else '(nessun passo)'}")
print()

print("affidabilità di una catena di k passi, ciascuno riuscito con probabilità p")
for p in (0.99, 0.95, 0.90):
    print(f"  p = {p:.2f}: " + "  ".join(f"k={k}: {p ** k:.2f}" for k in (4, 10, 20)))
```

Dovete ottenere esattamente questo:

```
workflow: leggi_diplomatica -> applica_norma -> controlla_marcatori -> scrivi_log

agente, 1000 esecuzioni dello stesso compito
  passi in media:          3.58
  passi minimo / massimo:  0 / 8
  percorsi diversi:        138
  compito completo:        70.3%
  fermati dal limite:      0.0%
  i tre percorsi più frequenti:
     310 volte  leggi_diplomatica -> applica_norma -> controlla_marcatori -> scrivi_log
      77 volte  (nessun passo)
      52 volte  leggi_diplomatica

affidabilità di una catena di k passi, ciascuno riuscito con probabilità p
  p = 0.99: k=4: 0.96  k=10: 0.90  k=20: 0.82
  p = 0.95: k=4: 0.81  k=10: 0.60  k=20: 0.36
  p = 0.90: k=4: 0.66  k=10: 0.35  k=20: 0.12
```

Domanda: il secondo percorso più frequente è «nessun passo». Che cosa è successo in quei 77 casi?

<details><summary>Risposta</summary>

L'agente ha dichiarato finito il compito al primo giro, prima di fare qualunque cosa: con probabilità 0,08 a ogni giro, su mille esecuzioni capita una settantina di volte. È la chiusura prematura nella sua forma estrema. Un agente vero può fare lo stesso, per esempio rispondendo subito con un testo plausibile invece di leggere il file.
</details>

### Passo 2. Togliete la chiusura prematura

Cambiate `P_FINE = 0.08` in `P_FINE = 0.0` ed eseguite di nuovo. Ora il compito risulta `100.0%` completo, i passi vanno da `4` a `8`, i percorsi diversi sono `123`. Domanda: il problema è risolto?

<details><summary>Risposta</summary>

Solo in parte. L'agente non si ferma più a metà, ma continua a scegliere percorsi diversi (123), con passi inutili o ripetuti: fino a otto passi per un compito che ne richiede quattro. Fra i percorsi più frequenti compare per esempio `controlla_marcatori -> leggi_diplomatica -> ...`, che controlla i marcatori prima di aver letto il testo.
</details>

### Passo 3. Controllate l'ordine

Lasciando `P_FINE = 0.0`, aggiungete subito prima della riga che stampa `fermati dal limite` queste righe:

```python
def in_ordine(percorso):
    prime = [p for i, p in enumerate(percorso) if p not in percorso[:i]]
    return prime == PASSI
print(f"  completo e in ordine:    {sum(in_ordine(p) for p, _ in corse) / 10:.1f}%")
```

Dovete leggere `completo e in ordine:    66.8%`. Domanda: che cosa vi dice la distanza fra 100% e 66,8%?

<details><summary>Risposta</summary>

Che il criterio «tutti i passi sono stati fatti» era troppo largo. Un terzo delle esecuzioni ha fatto i passi in un ordine che non ha senso, per esempio scrivere il log prima di normalizzare. Il criterio di completamento di un agente, e quello con cui lo si controlla, vanno scritti in modo stretto ed esplicito.
</details>

### Passo 4. Rendete l'agente «perfetto»

Rimettete `P_FINE = 0.08` e togliete le righe del passo 3. Poi cambiate `P_GIUSTO = 0.75` in `P_GIUSTO = 1.0`. Ora l'agente sceglie sempre il passo giusto. Dovete leggere `percorsi diversi: 5` e `compito completo: 72.6%`. Perché non uno solo, e perché non 100%?

<details><summary>Risposta</summary>

Perché la chiusura prematura è ancora attiva: i cinque percorsi sono quello completo e i quattro troncati (nessun passo, un passo, due, tre). Un agente che sceglie sempre l'azione giusta ma decide male quando fermarsi fallisce comunque. Notate anche che con `P_GIUSTO = 1.0` e `P_FINE = 0.0` l'agente diventerebbe identico al workflow: un agente perfettamente prevedibile è un workflow scritto in modo più costoso.
</details>

### Passo 5. Il limite di passi

Rimettete `P_GIUSTO = 0.75`, lasciate `P_FINE = 0.0` e cambiate `LIMITE = 12` in `LIMITE = 5`. Dovete leggere `compito completo: 93.1%` e `fermati dal limite: 30.9%`. Domanda: perché le due percentuali sommate superano il 100%?

<details><summary>Risposta</summary>

Perché non sono categorie esclusive. Molte esecuzioni arrivano al quinto passo avendo appena completato il lavoro: risultano complete e insieme fermate dal limite, perché il controllo «ho finito?» non è arrivato in tempo. Le altre, circa il 7%, sono state interrotte dal limite con un passo ancora da fare. Il limite di passi è una rete di sicurezza, non un criterio di completamento: va tarato sul compito, e va distinto, nel registro, il compito finito dal compito interrotto.
</details>

### Passo 6. Applicatelo a un vostro compito

Scegliete un compito reale del vostro progetto, per esempio la verifica documentaria di una voce N8, oppure la preparazione del foglio COPERTURA di un lotto. Rispondete per iscritto alle quattro domande del livello 1 e collocatelo sulla scala a cinque gradini.

<details><summary>Che cosa osservare</summary>

Per COPERTURA i passi sono noti e il conteggio delle parole è una regola: gradino 1, un programma. Per la verifica documentaria i passi non sono noti, ma l'esito si verifica: gradino 4, un agente con limiti stretti e risultato fatto di fonti citate. Se la vostra risposta finisce al gradino 5 per un compito del protocollo, rileggete la seconda domanda.
</details>
