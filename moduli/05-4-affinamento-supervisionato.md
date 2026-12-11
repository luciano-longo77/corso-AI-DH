# Lezione 5.4 · Dal completatore all'assistente: l'affinamento supervisionato

**Parte**: Modulo 5 · Addestrare un LLM · lezione 4 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, 45 minuti · laboratorio, un'ora
**Percorsi**: P1, P3

## Dove eravamo rimasti

Le prime tre lezioni del modulo hanno descritto il pre-addestramento: un obiettivo, prevedere il token successivo; un risultato, un prior che rispecchia le frequenze dei dati; e una scala, migliaia di miliardi di token e quantità di calcolo enormi. Alla fine di questa fase abbiamo un modello che sa moltissimo sulla lingua e sul mondo.

Ma provate a usarlo, e avrete una sorpresa. Il modello che esce dal pre-addestramento non è un assistente. Non risponde alle domande, non segue le istruzioni, non sa che cosa sia una conversazione. Sa fare una cosa sola: continuare un testo. Oggi vediamo la fase che lo trasforma in qualcosa con cui si può parlare, l'**affinamento supervisionato** (*supervised fine-tuning*, abbreviato SFT). È una fase breve, rispetto al pre-addestramento, e insegna una cosa precisa: **imitare**. Capire che cosa si imita, e che cosa no, vi spiegherà molti comportamenti che vedete ogni giorno nei vostri log.

## Livello 1 · Essenziale

### Un modello che completa e basta

Immaginate di scrivere, a un modello appena uscito dal pre-addestramento, questa riga:

> Trascrivi questa riga del manoscritto conservando la grafia:

Che cosa vi aspettate? Una trascrizione? Il modello non ragiona così. Si chiede soltanto: in tutti i testi che ho letto, che cosa segue di solito una frase come questa? E le risposte plausibili sono molte. Potrebbe continuare con un'altra istruzione, come in un manuale di esercizi: «Trascrivi la riga seguente...». Potrebbe continuare come una domanda in un forum di paleografia: «...qualcuno sa aiutarmi? Non riesco a leggere la terza parola». Potrebbe produrre un elenco di consigli. Sono tutti seguiti ragionevoli di quella frase. L'esempio è costruito, ma il comportamento è quello che si osserva davvero nei modelli di base: il modello **completa**, non **risponde**.

Il pre-addestramento ha dato al modello tutte le capacità che servono per trascrivere, ma non gli ha dato il ruolo. Non sa di essere un assistente, perché nessuno gliel'ha mai detto, e perché nei suoi dati gli assistenti sono una minoranza fra mille altri tipi di testo.

### La stessa perdita, dati diversi

Come si insegna il ruolo? Nel modo più semplice possibile: mostrando esempi. Si prepara un insieme di **dimostrazioni**, cioè di conversazioni esemplari. Ognuna ha una richiesta dell'utente e una risposta scritta come la scriverebbe un buon assistente. Poi si continua l'addestramento del modello su queste conversazioni, **con la stessa identica perdita** del pre-addestramento: prevedere il token successivo.

Non c'è nessuna magia nuova. Cambia solo il testo su cui il modello si allena. Prima era il web, con tutto il suo disordine. Ora sono decine di migliaia di conversazioni curate, in cui a una domanda segue sempre una risposta, a un'istruzione segue sempre l'esecuzione. E siccome il modello impara le frequenze dei dati, come abbiamo visto nella lezione 5.1, impara che dopo una richiesta viene una risposta.

### Il formato a turni

Per distinguere chi parla, le conversazioni vengono scritte con dei segni speciali, token riservati che non compaiono nel testo normale e che marcano l'inizio e la fine di ogni turno: qui parla il sistema, qui l'utente, qui l'assistente. Ogni famiglia di modelli ha il suo formato, che in inglese si chiama *chat template*. Quando usate un modello in chat, il vostro messaggio viene avvolto in questi segni prima di arrivare al modello, e il modello genera il testo che, secondo ciò che ha imparato, segue il segno «ora parla l'assistente».

È un dettaglio tecnico, ma vi fa capire una cosa importante: per il modello la conversazione è ancora un unico testo da continuare. Solo che adesso è un testo con una struttura precisa, e il modello ha imparato a occupare il posto giusto.

### Che cosa impara, e che cosa no

Quanto deve durare questa fase? Molto meno di quanto pensiate. Nel 2023 un gruppo di ricercatori ha mostrato, con un lavoro intitolato *LIMA: Less Is More for Alignment*, che bastavano mille dimostrazioni ben scelte per trasformare un modello di base in un assistente sorprendentemente capace. Ne hanno tratto un'ipotesi che vale la pena ricordare: quasi tutta la conoscenza viene dal pre-addestramento, e l'affinamento insegna soprattutto **il formato e lo stile** con cui usarla.

Fermiamoci su questa idea, perché ha due facce. La prima è rassicurante: l'affinamento non cancella ciò che il modello sa. La seconda è meno rassicurante: l'affinamento non aggiunge davvero conoscenza. Insegna il modo di parlare. Se il modello non sapeva leggere `segne` prima, non lo saprà dopo; avrà solo imparato a presentare la sua lettura in modo ordinato.

### Imparare a imitare

Adesso la domanda decisiva. Il modello imita le dimostrazioni. Ma che cosa c'è nelle dimostrazioni?

Pensate a chi le scrive. Persone competenti, pagate per scrivere risposte buone, che di solito conoscono la risposta. Le loro risposte sono complete, chiare, sicure. Raramente contengono frasi come «non lo so», «questo punto è illeggibile», «qui ho un dubbio». Non perché chi scrive sia disonesto, ma perché una dimostrazione esemplare, di solito, è una risposta riuscita.

E il modello impara le frequenze. Se nelle dimostrazioni il dubbio è raro, il modello impara che il dubbio è raro. Nel laboratorio di oggi c'è un modello minimo che impara proprio questo: quando scrivere `[?]` davanti a un punto difficile. Lo addestriamo su duecento dimostrazioni, 180 su punti leggibili e 20 su punti sbiaditi, in cui chi ha scritto gli esempi non segnala mai il dubbio. Poi lo mettiamo alla prova su una carta di cento punti, venti dei quali sbiaditi, dove una lettura tentata è giusta solo una volta su due. Risultato: su cento punti il modello segnala `[?]` poco più di una volta, e produce **undici letture sbagliate senza alcun segnale**.

Basta cambiare le dimostrazioni, facendo segnalare il dubbio in 12 dei 20 esempi sbiaditi, e gli errori silenziosi scendono a meno di sei. Il modello non è diventato più bravo a leggere. Ha imparato un comportamento diverso.

### Quando l'esempio sa più del modello

C'è un ultimo meccanismo, il più sottile. John Schulman, uno degli autori dei metodi che vedremo nella prossima lezione, lo ha descritto così in una conferenza del 2023. Supponete che una dimostrazione contenga una risposta corretta a una domanda di cui il modello *non conosce* la risposta. Che cosa impara il modello imitandola? Non può imparare la conoscenza, che non ha. Impara la forma: davanti a una domanda di quel tipo, si risponde con sicurezza. Cioè impara a tirare a indovinare.

Ora traducete in paleografia. Se una dimostrazione mostra la lettura giusta di una parola sbiadita, scritta da qualcuno che aveva l'originale sotto una buona luce, il modello che vede solo una fotografia impara che le parole sbiadite si leggono con sicurezza. Senza avere gli occhi di chi ha scritto l'esempio.

### Verifica

<details><summary>Che cosa cambia fra pre-addestramento e affinamento supervisionato: la perdita o i dati?</summary>

I dati. La perdita è la stessa, prevedere il token successivo; cambia il testo, che ora è fatto di conversazioni esemplari invece che di testo raccolto dal web.
</details>

<details><summary>Che cosa sostiene l'ipotesi suggerita dal lavoro su LIMA?</summary>

Che quasi tutta la conoscenza del modello viene dal pre-addestramento, e che l'affinamento insegna soprattutto il formato e lo stile con cui usarla: per questo bastano relativamente poche dimostrazioni di alta qualità.
</details>

<details><summary>Perché un modello affinato tende a non segnalare i propri dubbi?</summary>

Perché imita le dimostrazioni, e nelle dimostrazioni le risposte dubbiose sono rare. Il modello impara che segnalare il dubbio è un comportamento poco frequente, e lo riproduce poco.
</details>

### Riepilogo in cinque righe

1. Un modello di base completa testi: non risponde, non segue istruzioni.
2. L'affinamento supervisionato lo addestra, con la stessa perdita, su conversazioni esemplari.
3. Impara soprattutto formato e stile; la conoscenza viene quasi tutta dal pre-addestramento.
4. Imita le dimostrazioni anche in ciò che non contengono: se il dubbio vi è raro, sarà raro.
5. Imitare risposte sicure su ciò che non si sa insegna a tirare a indovinare.

## Livello 2 · Approfondito

### I numeri del laboratorio

Guardiamo da vicino il conto del modellino. La probabilità di scrivere `[?]` su un punto sbiadito viene stimata dalle dimostrazioni, con una piccola lisciatura come quella della lezione 5.2: (numero di `[?]` + 1) diviso (numero di esempi + 2). Con zero segnalazioni su 20 esempi viene 1/22, cioè il 4,5%. Sui 20 punti sbiaditi della carta di prova il modello segnala in media 0,9 volte; nelle altre 19,1 tenta la lettura, e sbaglia la metà delle volte: 9,5 errori silenziosi. Aggiungete l'1,6 di errori sui punti leggibili, e arrivate agli 11,1 del risultato.

Con 12 segnalazioni su 20 esempi, la probabilità sale al 59,1%: il modello segnala 11,8 punti sbiaditi su 20, e gli errori silenziosi scendono a 5,7. Ma nel laboratorio proverete anche l'eccesso opposto: dimostrazioni che segnalano `[?]` anche su un sesto dei punti leggibili. Gli errori silenziosi scendono appena, a 5,4, mentre le segnalazioni salgono a 25, più della metà delle quali su punti che si leggevano benissimo. Chi lavora alla validazione conosce bene questo costo: un `[?]` inutile è tempo speso a controllare ciò che non serviva controllare. Le dimostrazioni non insegnano solo *se* dubitare, ma *dove*.

### Quante dimostrazioni, e di che qualità

Nel lavoro che nel 2022 ha descritto il metodo dietro i primi assistenti di OpenAI, firmato da Long Ouyang e colleghi, la fase supervisionata usava circa tredicimila richieste con risposte scritte da persone. Il lavoro su LIMA ne usava mille. Sono numeri minuscoli rispetto ai token del pre-addestramento, e questo ha una conseguenza: in questa fase **ogni dimostrazione pesa moltissimo**. Una dimostrazione sbagliata, o un'abitudine ricorrente di chi le scrive, lascia un segno visibile nel comportamento del modello. Nel laboratorio vedrete che con due soli esempi su punti sbiaditi basta cambiarne uno perché la probabilità di segnalare passi dal 75% al 50%.

### La perdita solo sulle risposte

Un dettaglio tecnico che conviene conoscere. Nell'affinamento supervisionato, di solito, la perdita si calcola solo sui token della risposta dell'assistente, non su quelli della richiesta dell'utente. Il modello vede la richiesta come contesto, ma non viene addestrato a prevederla. L'idea è semplice: vogliamo che impari a rispondere, non a fare domande.

### Affinare su un dominio

La stessa tecnica si può usare in piccolo, per specializzare un modello su un compito. Chi usa Transkribus conosce già l'idea: si addestra un modello di riconoscimento della scrittura sulle proprie trascrizioni di una mano, e il modello migliora su quella mano. Con gli LLM si può fare qualcosa di simile, affinando un modello su un insieme di trascrizioni diplomatiche validate. Ci sono però due cautele. La prima: un affinamento stretto può far dimenticare al modello capacità che aveva, un fenomeno che si chiama in inglese *catastrophic forgetting*. La seconda: l'affinamento insegna la forma delle dimostrazioni. Se le dimostrazioni sono diplomatiche validate con cura, con i loro `[?]` dove servono, il modello imparerà anche quello. Se sono trascrizioni ripulite, imparerà a ripulire.

### Nel vostro lavoro: le regole che correggono l'assistente

Rileggete la prima regola del [Prompt A](REPO:prompts/prompt-A-diplomatica.md): «R1. Solo testo. L'output è esclusivamente la trascrizione: nessun preambolo, scusa, commento, spiegazione o meta-nota». Perché serve una regola del genere? Perché l'affinamento ha insegnato al modello a comportarsi da assistente cortese, e un assistente cortese premette «Ecco la trascrizione», chiude con «Fammi sapere se...», aggiunge spiegazioni. Il log della prima applicazione, nell'[Archive](REPO:Archive/data/csv/LOG_ERRORI.csv), registra all'evento `B-048` un meta-testo finale aggiunto da Gemini, con un commento che viola il prompt. È l'abitudine dell'assistente che riaffiora.

La regola R7, «Lettere dubbie: segnala, non indovinare», è scritta contro l'altra abitudine, quella della lezione di oggi: rispondere sempre, e con sicurezza. Le [note editoriali](REPO:data/trascrizioni/A31_note-editoriali.md) registrano, per l'unità cc. 4v-5r, che delle tre fonti di trascrizione una sola, la sessione a contesto esteso, ha segnalato con `[?]` i due punti sottodeterminati. Le passate cieche, pur con la stessa regola, hanno scelto una lettura. Il prompt sposta il comportamento, ma lavora contro una frequenza appresa.

### Verifica

<details><summary>Nel laboratorio, perché segnalare `[?]` anche su molti punti leggibili riduce poco gli errori silenziosi?</summary>

Perché sui punti leggibili il modello sbagliava già pochissimo, il 2% delle volte. Segnalare lì aggiunge molto lavoro di controllo e toglie pochi errori. Gli errori silenziosi stanno quasi tutti sui punti sbiaditi, ed è lì che il dubbio serve.
</details>

<details><summary>Perché in questa fase una singola dimostrazione sbagliata pesa di più che nel pre-addestramento?</summary>

Perché le dimostrazioni sono poche, da mille a qualche decina di migliaia, contro migliaia di miliardi di token. Ognuna rappresenta una frazione molto più grande dei dati, e quindi della frequenza che il modello impara.
</details>

<details><summary>Perché serve una regola come la R1 del Prompt A?</summary>

Perché l'affinamento ha insegnato al modello lo stile dell'assistente, che introduce, commenta e spiega. In una trascrizione diplomatica ogni parola in più è un'aggiunta al testo, e va esclusa esplicitamente.
</details>

## Livello 3 · Esperto

### La perdita dell'affinamento supervisionato

Data una richiesta x e una risposta dimostrativa y = (y₁ … y_m), la perdita è

L_SFT = −(1/m) · Σ_t ln p_θ(y_t | x, y₁ … y_{t−1})

con la somma limitata ai token della risposta. È la massima verosimiglianza delle dimostrazioni: in termini di apprendimento per rinforzo, una **clonazione del comportamento** (*behavior cloning*). Il modello impara a riprodurre la distribuzione delle risposte esemplari, compresi i loro difetti sistematici.

La clonazione ha un limite noto. In addestramento il modello vede sempre contesti prodotti dal dimostratore; in uso vede contesti prodotti da sé stesso. Un piccolo errore iniziale porta il modello in situazioni che le dimostrazioni non coprono, e gli errori si accumulano. È uno dei motivi per cui, dopo l'SFT, si passa all'apprendimento dalle preferenze della prossima lezione, in cui il modello viene valutato sulle proprie uscite.

### Nuova conoscenza e allucinazioni

Gekhman e colleghi (2024) hanno verificato in modo controllato l'intuizione di Schulman. Hanno affinato un modello su domande e risposte, separando quelle che il modello già conosceva da quelle che non conosceva. Gli esempi «nuovi» venivano appresi molto più lentamente, e una volta appresi aumentavano la tendenza del modello ad allucinare anche su altre domande. In sintesi: insegnare con l'affinamento fatti che il pre-addestramento non ha dato è inefficiente e ha un costo in affidabilità.

### Affinamento efficiente: gli adattatori

Affinare tutti i parametri di un modello grande costa molto. La tecnica più diffusa per ridurre il costo è LoRA (*Low-Rank Adaptation*, Hu e colleghi, 2021): invece di modificare una matrice W di dimensioni d × d, si lascia W fissa e si aggiunge un prodotto B · A, con B di dimensioni d × r e A di dimensioni r × d, e r molto piccolo, per esempio 8 o 16. Si addestrano solo A e B. Con d = 4096 e r = 8 i parametri da addestrare per quella matrice scendono da circa 16,8 milioni a circa 65.000. È il modo in cui, nella pratica, un progetto di ricerca può permettersi di specializzare un modello aperto sulle proprie trascrizioni.

### Letture del livello 3

- Long Ouyang e altri, *Training language models to follow instructions with human feedback*, 2022, sezione 3 (metodi e dati, compresa la fase supervisionata).
- Chunting Zhou e altri, *LIMA: Less Is More for Alignment*, 2023.
- Zorik Gekhman e altri, *Does Fine-Tuning LLMs on New Knowledge Encourage Hallucinations?*, 2024.
- Edward J. Hu e altri, *LoRA: Low-Rank Adaptation of Large Language Models*, 2021.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Andrej Karpathy, *Deep Dive into LLMs like ChatGPT* (YouTube, 2025), la parte sul *post-training* e sulle conversazioni | 45 min | come una conversazione diventa una sequenza di token con segni speciali | che cosa intende quando dice che parlando con l'assistente si parla con una «simulazione» di chi ha scritto le dimostrazioni? |
| 2 | John Schulman, *Reinforcement Learning from Human Feedback: Progress and Challenges* (conferenza a Berkeley, 2023, su YouTube) | 60 min | l'argomento sulla clonazione del comportamento e le allucinazioni | quale rimedio propone, e perché richiede di sapere che cosa il modello sa? |
| 3 | Zhou e altri, *LIMA*, 2023, introduzione e sezione 2 | 30 min | l'ipotesi dell'allineamento superficiale | quali tipi di dimostrazioni hanno scelto, e con quali criteri? |
| 4 | Ouyang e altri, 2022, figura 2 | 20 min | le tre fasi: dimostrazioni, modello di ricompensa, ottimizzazione | in quale delle tre fasi entrano le persone, e con quale compito? |
| 5 | Documentazione di Hugging Face sui *chat templates* | 30 min | come un dialogo viene trasformato in testo con segni speciali | quali segni marcano l'inizio del turno dell'assistente in un modello a vostra scelta? |

## Percorsi trasversali che passano da qui

- **Capire perché il modello regolarizza e allucina** (moduli 3 → 4 → 5 → 6 → 12): dopo il prior del pre-addestramento, qui entra la seconda causa. L'imitazione di dimostrazioni complete e sicure insegna a non lasciare lacune e a non segnalare il dubbio.
- **Costruire un agente per la trascrizione** (moduli 4 → 5 → 7 → 8 → 9): un agente è un assistente affinato che usa strumenti. Le sue abitudini, il preambolo cortese, la risposta sempre completa, vengono da questa fase, e il prompt di sistema dell'agente deve tenerne conto.

## Laboratorio 5.4 · Che cosa imita un modello

**Che cosa vi serve**: Python 3; per l'ultimo passo, un modello in chat a vostra scelta. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Copiate il programma in un file `imitazione.py` ed eseguitelo con `python3 imitazione.py`.

```python
# L'affinamento supervisionato insegna a imitare: un modello minimo che impara,
# dalle dimostrazioni, quando scrivere [?] davanti a un punto difficile.
# Tutti i numeri sono costruiti per l'esempio, non misurati su un modello vero.

# Dimostrazioni: (tipo di punto, risposta esemplare) contate per categoria.
dimostrazioni = {
    "leggibile": {"lettura": 180, "[?]": 0},
    "sbiadito":  {"lettura": 20,  "[?]": 0},    # chi ha scritto gli esempi non segnala mai
}

def p_segnala(tipo):
    # stima con lisciatura (+1 / +2): la frequenza di [?] nelle dimostrazioni
    c = dimostrazioni[tipo]
    return (c["[?]"] + 1) / (c["lettura"] + c["[?]"] + 2)

# Collaudo: 100 punti di una carta, 80 leggibili e 20 sbiaditi.
# Su un punto sbiadito, una lettura tentata è giusta solo una volta su due.
collaudo = {"leggibile": (80, 0.98), "sbiadito": (20, 0.50)}

errori_silenziosi = segnalati = 0.0
for tipo, (quanti, p_giusta) in collaudo.items():
    ps = p_segnala(tipo)
    segnalati += quanti * ps
    errori_silenziosi += quanti * (1 - ps) * (1 - p_giusta)
    print(f"{tipo:10s} P([?]) = {ps:5.1%}   segnalati {quanti * ps:4.1f} su {quanti}")

print(f"\nsu 100 punti: {segnalati:4.1f} segnalati con [?], "
      f"{errori_silenziosi:4.1f} letture sbagliate senza segnale")
```

Dovete ottenere esattamente questo:

```
leggibile  P([?]) =  0.5%   segnalati  0.4 su 80
sbiadito   P([?]) =  4.5%   segnalati  0.9 su 20

su 100 punti: 1.3 segnalati con [?], 11.1 letture sbagliate senza segnale
```

Domanda: le dimostrazioni non contengono nessun `[?]`. Perché il modello non dà zero alla segnalazione?

<details><summary>Risposta</summary>

Per la lisciatura, il +1 al numeratore e il +2 al denominatore: come nella lezione 5.2, il modello riserva un margine all'inatteso. Un modello neurale fa lo stesso per via della softmax. Ma è un margine minimo: senza esempi, il comportamento resta raro.
</details>

### Passo 2. Dimostrazioni che dubitano

Sostituite la riga dei punti sbiaditi con questa:

```python
    "sbiadito":  {"lettura": 8,   "[?]": 12},   # ora gli esempi segnalano
```

Eseguite. Dovete ottenere:

```
leggibile  P([?]) =  0.5%   segnalati  0.4 su 80
sbiadito   P([?]) = 59.1%   segnalati 11.8 su 20

su 100 punti: 12.3 segnalati con [?],  5.7 letture sbagliate senza segnale
```

Domanda: gli errori silenziosi si sono quasi dimezzati. Il modello legge meglio?

<details><summary>Risposta</summary>

No: su un punto sbiadito una lettura tentata è ancora giusta una volta su due. È cambiato solo il comportamento, cioè quante volte il modello tenta invece di segnalare. Tutto il miglioramento viene dalle dimostrazioni, non dalla vista.
</details>

### Passo 3. Dubitare troppo

Lasciate la modifica del passo 2 e sostituite anche la riga dei punti leggibili:

```python
    "leggibile": {"lettura": 150, "[?]": 30},
```

Dovete ottenere:

```
leggibile  P([?]) = 17.0%   segnalati 13.6 su 80
sbiadito   P([?]) = 59.1%   segnalati 11.8 su 20

su 100 punti: 25.4 segnalati con [?],  5.4 letture sbagliate senza segnale
```

Domanda: rispetto al passo 2, le segnalazioni sono raddoppiate e gli errori silenziosi sono scesi di 0,3. Che cosa ne pensa chi deve validare?

<details><summary>Risposta</summary>

Che il prezzo è alto: 13,6 segnalazioni su punti leggibili, che vanno controllate tutte sull'originale, per eliminare in media meno di mezzo errore. Un buon insieme di dimostrazioni insegna a dubitare dove l'immagine è davvero incerta, non dappertutto.
</details>

### Passo 4. Pochi esempi, molta instabilità

Rimettete il programma come al passo 1. Poi sostituite la riga dei punti sbiaditi con:

```python
    "sbiadito":  {"lettura": 0,   "[?]": 2},    # solo due esempi
```

Dovete ottenere una probabilità di segnalazione del 75,0% e `15.4 segnalati con [?],  4.1 letture sbagliate senza segnale`. Ora cambiate i due esempi in `{"lettura": 1,   "[?]": 1}`: la probabilità scende al 50,0%, con `10.4 segnalati con [?],  6.6 letture sbagliate senza segnale`. Domanda: che cosa vi dice questo sulla scelta delle dimostrazioni per i casi rari?

<details><summary>Risposta</summary>

Che con pochi esempi ogni singolo esempio sposta molto il comportamento appreso: un solo esempio diverso cambia la probabilità di un quarto. I casi rari, come i punti sbiaditi, sono proprio quelli con meno esempi, e quindi quelli in cui le abitudini di chi scrive le dimostrazioni pesano di più.
</details>

### Passo 5. Osservate un assistente vero

Aprite un modello in chat. Caricate la fotografia di una carta che conoscete bene, con almeno un punto davvero dubbio. Chiedete prima, senza altre istruzioni: «Trascrivi questa carta». Poi, in una nuova conversazione, ripetete la richiesta aggiungendo la regola R7 del Prompt A, alla lettera. Confrontate le due uscite su tre punti: c'è un preambolo o un commento finale? Quanti `[?]` compaiono? I punti dubbi sono stati risolti, e come?

<details><summary>Che cosa osservare</summary>

Non c'è un risultato fisso: dipende dal modello e dalla carta. In genere, senza istruzioni, l'assistente tende a introdurre o commentare la trascrizione e a risolvere i punti dubbi con una lettura plausibile; con la R7 i `[?]` compaiono più spesso, ma raramente su tutti i punti davvero dubbi. Annotate i casi in cui il modello ha risolto un punto che voi stessi non sapete leggere con certezza: sono le letture da controllare per prime, e il materiale per la prossima lezione.
</details>
