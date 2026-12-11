# Lezione 11.1 · Chi possiede il modello: chiusi, a pesi aperti, open source

**Parte**: Modulo 11 · L'ecosistema · lezione 1 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, 45 minuti · laboratorio, 45 minuti
**Percorsi**: P6, P4

## Dove eravamo rimasti

Nella parte II abbiamo costruito agenti e li abbiamo misurati. Il modulo 10 si è chiuso con un'idea che vi chiedo di portare con voi: una misura vale solo se si sa *con che cosa* è stata presa. La densità di intervento del lotto 1, il 70,2 del livello A e il 23,2 del livello B, è un numero che ha senso solo accanto alla dichiarazione d'ambiente: quale modello, quale prompt, quale norma, in quale giorno.

Con questo modulo cambiamo scala. Finora il modello era un dato: c'era Claude, c'era Gemini, li si interrogava. Adesso ci chiediamo da dove vengono, chi li controlla, quanto costano, dove possono girare, e quali altre strade esistono oltre al prompt. Sono sei lezioni, e questa è la prima. La domanda è la più semplice e la più importante: **quando usate un modello, che cosa avete davvero fra le mani?**

## Livello 1 · Essenziale

### Un nome che resta, un oggetto che cambia

Partiamo da un fatto del vostro lavoro. Aprite le note editoriali di A 31, la tabella *Provenienza e versioni*. Leggete due righe:

- unità 1-4: Claude `claude-opus-4-8`, passate in sub-agenti, e Gemini Hydrogen Thinking;
- unità 5-6: Claude Opus 5, passate in chat indipendenti, e Gemini Hydrogen Thinking.

Il lotto 1 è uno solo, la finestra di misura è una sola, eppure a metà strada il modello di Claude è cambiato. Non perché l'abbiate deciso per ragioni di metodo: perché il fornitore ha messo a disposizione una versione nuova. Il PARAMETRI lo dichiara con onestà: la dichiarazione d'ambiente è «spezzata per tratto là dove la finestra copre due versioni di Claude».

Fermiamoci un momento su che cosa significa. Voi avete una parola, «Claude», che resta la stessa. Dietro quella parola c'è un oggetto che cambia. È come citare «il Vocabolario della Crusca» senza dire quale impressione: chi vi legge non sa se state parlando della prima del 1612 o della quarta. Un filologo non lo accetterebbe mai per un'edizione a stampa. Per un modello linguistico, invece, è la condizione normale di chi lo usa attraverso un servizio.

### Che cosa vi viene dato

Un modello, lo sappiamo dai moduli 1, 2 e 5, è il risultato di un addestramento: un'architettura, cioè la forma della rete, più miliardi di numeri, i **pesi** (in inglese *weights*), fissati dalla discesa del gradiente. Tutto quello che il modello «sa» sta in quei numeri.

Ora la domanda: che cosa di tutto questo vi viene consegnato? Le risposte possibili sono tre, e danno i tre tipi di modello di cui si parla nell'ecosistema.

**Il modello chiuso.** Non ricevete niente, se non un servizio. Mandate un testo (o un'immagine), ricevete un testo. I pesi restano sui calcolatori del fornitore, e voi non li vedrete mai. È il caso di Claude (Anthropic), GPT (OpenAI), Gemini (Google): i due modelli del vostro protocollo sono entrambi chiusi.

**Il modello a pesi aperti** (in inglese *open weights*). Ricevete il file dei pesi: potete scaricarlo, copiarlo, conservarlo, eseguirlo su un vostro computer. Famiglie note: Llama (Meta), Mistral, Qwen (Alibaba), DeepSeek, Gemma (Google). Ma attenzione: ricevete il prodotto finito, non la ricetta. Quasi mai vi dicono con precisione su quali testi è stato addestrato.

**Il modello open source in senso pieno.** Ricevete i pesi, il codice dell'addestramento e informazioni sufficienti sui dati per capire, e in linea di principio rifare, che cosa è stato fatto. Sono pochi, spesso nati in ambito di ricerca: un esempio citato spesso è la famiglia OLMo dell'Allen Institute for AI, che ha pubblicato anche il corpus di addestramento.

### Un'analogia dalla vostra biblioteca

Pensate a tre modi di accedere a un manoscritto.

Il modello chiuso è la **consultazione su richiesta**. Scrivete alla biblioteca, chiedete una trascrizione di una carta, e un bibliotecario ve la manda. Non vedete il codice, non sapete se la persona che risponde oggi è la stessa di ieri, e se un giorno la biblioteca chiude il fondo voi non potete farci niente. In compenso non dovete viaggiare, e il bibliotecario è molto bravo.

Il modello a pesi aperti è la **riproduzione digitale ad alta risoluzione**, scaricata e conservata nel vostro archivio. È vostra, la potete studiare quando volete, nessuno può cambiarvela. Ma non sapete come è stata fatta la legatura, né quali fogli sono stati sostituiti in un restauro del Settecento.

Il modello open source in senso pieno è la riproduzione **più la scheda codicologica completa e la storia del restauro**. Potete verificare, criticare, rifare.

### Perché a voi importa: la ripetibilità

Per un'impresa commerciale la differenza fra questi tre tipi è soprattutto di costo e di qualità. Per un progetto di edizione la differenza decisiva è un'altra: la **ripetibilità**.

Il vostro protocollo ha una garanzia, la V1, che chiede di dichiarare per ogni modello «nome, versione, skill/prompt versionati e parametri di decodifica usati, con data». Con un modello chiuso, questa dichiarazione è una *descrizione*: dice che cosa c'era quel giorno. Non vi permette di tornare a quell'oggetto. Fra tre anni `claude-opus-4-8` potrebbe non essere più disponibile, perché i fornitori ritirano i modelli vecchi secondo calendari che decidono loro.

Con un modello a pesi aperti, invece, potete depositare il file dei pesi, o almeno annotarne l'impronta digitale esatta, e quel file non cambierà mai. È un oggetto fisso, citabile come si cita un dataset o una riproduzione. Il vostro collega fra dieci anni potrà rieseguire lo stesso modello sulla stessa carta.

### Il rovescio: i modelli chiusi sono spesso i più capaci

Sarebbe facile concludere «allora usate solo modelli aperti». Non è così semplice, e il vostro lotto 1 lo mostra. Il compito più difficile del protocollo è la lettura dall'immagine, il livello A: un intervento editoriale ogni 22 parole, contro uno ogni 63 al livello B. Su compiti così, in genere, i modelli chiusi più recenti sono più forti dei migliori modelli aperti, e richiedono zero infrastruttura. Usare un modello aperto meno capace per ottenere ripetibilità significa, molto spesso, accettare più errori di lettura.

Quindi la scelta non è morale, è un compromesso fra tre cose: **capacità**, **controllo** (ripetibilità, ispezionabilità) e **riservatezza** dei dati. Un servizio chiuso vince sulla prima, un modello aperto in locale sulle altre due. Le prossime lezioni vi daranno gli strumenti per pesare il compromesso con i numeri.

### «Pesi aperti» non vuol dire «libero»

Un'ultima cosa, che sorprende molti. Un modello scaricabile non è automaticamente libero da vincoli. Ogni modello a pesi aperti ha una **licenza**, e le licenze sono molto diverse fra loro. Alcune sono licenze libere classiche, come la Apache 2.0, con cui per esempio Mistral ha distribuito alcuni modelli. Altre sono licenze proprie del produttore, con condizioni: limiti per le aziende con moltissimi utenti, elenchi di usi vietati, obblighi di citazione, a volte il divieto di usare le uscite per addestrare altri modelli.

Per questo la Open Source Initiative, l'ente che da decenni custodisce la definizione di «open source» per il software, ha pubblicato nel 2024 una *Open Source AI Definition*: proprio per separare i modelli davvero aperti da quelli che si limitano a lasciar scaricare i pesi. Per un progetto di ricerca la regola pratica è semplice: prima di costruire qualcosa su un modello, leggete la licenza come leggereste il regolamento di una biblioteca prima di pubblicare una riproduzione.

### Verifica

<details><summary>Che cosa ricevete, concretamente, nei tre casi: modello chiuso, a pesi aperti, open source in senso pieno?</summary>

Chiuso: solo un servizio, testo in entrata e testo in uscita. A pesi aperti: il file dei pesi, eseguibile in proprio, ma in genere senza informazioni precise sui dati di addestramento. Open source in senso pieno: pesi, codice e informazioni sufficienti sui dati per capire e in linea di principio rifare l'addestramento.
</details>

<details><summary>Perché il cambio fra `claude-opus-4-8` e Opus 5 a metà del lotto 1 è un problema metodologico e non solo tecnico?</summary>

Perché la misura del lotto (la densità per classe e per modello) presuppone che lo strumento resti lo stesso dentro la finestra. Se il modello cambia, due tratti della stessa finestra sono stati misurati con strumenti diversi: per questo la dichiarazione d'ambiente va spezzata per tratto, e i confronti fra i due tratti vanno letti con cautela.
</details>

<details><summary>Un modello scaricabile da internet si può usare per qualunque scopo?</summary>

No. Ogni modello ha una licenza, e molte licenze di modelli a pesi aperti pongono condizioni d'uso. Va letta prima di costruire un progetto sul modello.
</details>

### Riepilogo in cinque righe

1. Un modello è un'architettura più miliardi di pesi; la questione è chi li tiene.
2. Chiuso: ricevete un servizio. A pesi aperti: ricevete i pesi. Open source pieno: pesi, codice e dati documentati.
3. Per un'edizione la differenza decisiva è la ripetibilità: un file di pesi è un oggetto fisso, un servizio no.
4. I modelli chiusi sono spesso i più capaci: la scelta è un compromesso fra capacità, controllo e riservatezza.
5. «Pesi aperti» non significa «libero»: la licenza va letta.

## Livello 2 · Approfondito

### Le quattro cose che cambiano dietro un nome

Al livello 1 abbiamo detto che dietro il nome di un servizio l'oggetto cambia. Ma che cosa può cambiare, esattamente? Almeno quattro cose, e conviene distinguerle perché lasciano tracce diverse.

1. **I pesi.** Il fornitore pubblica un modello nuovo. Di solito cambia anche il nome tecnico (da `claude-opus-4-8` a Opus 5), ed è il caso più facile da documentare.
2. **Le istruzioni nascoste.** Nelle interfacce di chat il fornitore aggiunge un proprio testo di sistema prima del vostro. Può cambiarlo senza cambiare il nome del modello. Il vostro prompt è versionato; il suo no, o almeno non sotto il vostro controllo.
3. **Il software di contorno.** Il modo in cui l'immagine viene ridimensionata prima di arrivare al modello, il tokenizzatore, i filtri. Due modelli della stessa famiglia possono contare in modo diverso gli stessi caratteri: lo vedremo nella lezione 11.2.
4. **I parametri di decodifica.** In chat spesso non li vedete e non li impostate. Il PARAMETRI lo dice esplicitamente: è proprio perché «in interfaccia chat la temperatura di decodifica spesso non è impostabile» che il protocollo affida il controllo della variabilità al loop K.

Il punto da trattenere è che la dichiarazione d'ambiente V1 cattura bene la prima cosa, abbastanza bene la quarta, quasi per niente la seconda e la terza. Non è un difetto del vostro protocollo: è un limite strutturale del lavorare con un servizio.

### Che cosa vi dice, e che cosa no, il lotto 1

Torniamo ai dati. Le note editoriali registrano un fatto curioso sulla stabilità. All'unità 5, livello A, Claude divergeva da sé stesso in 16 righe su 36 e Gemini in 9; all'unità 6, Claude in 0 righe e Gemini in 3. Le note concludono che «nessuna graduatoria di stabilità regge da un'unità all'altra: la stabilità non è una proprietà del modello».

Ora sapete leggere questo dato con un'avvertenza in più. Fra l'unità 5 e l'unità 6 la versione di Claude è la stessa (Opus 5 per entrambe), quindi quella conclusione non dipende dal cambio di modello. Ma se aveste confrontato l'unità 4 con l'unità 5, avreste mescolato due effetti: il cambio di unità e il cambio di modello. È lo stesso problema di un esperimento in cui cambiano due variabili insieme. Il PARAMETRI lo dice nel suo linguaggio: il prompt è la variabile controllata, il modello la variabile indipendente. Quando il fornitore cambia il modello al posto vostro, vi cambia la variabile indipendente senza chiedervelo.

### Una tabella per decidere

Proviamo a mettere in ordine le proprietà che contano per un progetto come il vostro.

| proprietà | chiuso | pesi aperti | open source pieno |
|---|---|---|---|
| capacità sui compiti difficili (lettura dall'immagine) | in genere la più alta | in genere inferiore ai migliori chiusi | in genere inferiore |
| infrastruttura richiesta | nessuna | un computer adeguato (lezione 11.3) | idem |
| versione congelata e depositabile | no | sì | sì |
| dati inviati a terzi | sì | no, se eseguito in proprio | no |
| si può riaddestrare (lezione 11.5) | solo con servizi del fornitore, se li offre | sì | sì |
| si sa su che cosa è stato addestrato | no | in genere no | sì |
| licenza | condizioni d'uso del servizio | variabile, da leggere | in genere permissiva |

Guardate l'ultima colonna della penultima riga: «si sa su che cosa è stato addestrato». Per voi conta più di quanto sembri. Il modulo 5 vi ha mostrato che il modello regolarizza verso ciò che ha visto più spesso: `segne` diventa *segno*, `Colleggio` diventa *Collegio*. Se sapeste quanto italiano antico c'era nel corpus di addestramento, potreste prevedere meglio dove regolarizzerà. Con un modello chiuso questa informazione non l'avrete.

### Nel vostro lavoro: il protocollo è già scritto per un modello aperto

C'è un'osservazione che vi riguarda direttamente. Il protocollo distingue con cura ciò che è *trasferibile* (metodo, norma, prompt, vocabolari) dalla sua *applicazione* su A 31. I prompt sono sotto licenza MIT, la *Nota al testo* e lo schema sotto CC-BY-4.0. Tutto quello che avete scritto è indipendente dal fornitore. Questo significa che lo stesso Prompt B v2.3 si può dare, domani, a un modello a pesi aperti eseguito sul vostro computer, e confrontarne il risultato con quello dei modelli chiusi sulle stesse carte. Le note editoriali dicono che la via di miglioramento, quando serva una misura pubblicabile dell'indipendenza delle fonti, è aggiungere «un terzo fornitore». Un modello a pesi aperti eseguito in locale sarebbe un terzo fornitore con una proprietà in più: congelato.

### Verifica

<details><summary>Quali delle quattro cose che possono cambiare dietro un nome sono catturate bene dalla dichiarazione V1?</summary>

Bene i pesi (attraverso nome e versione del modello) e, quando sono impostabili, i parametri di decodifica. Male le istruzioni di sistema nascoste dell'interfaccia e il software di contorno, che il fornitore può cambiare senza cambiare nome.
</details>

<details><summary>Perché confrontare l'unità 4 con l'unità 5 è più rischioso che confrontare l'unità 5 con l'unità 6?</summary>

Perché fra l'unità 4 e la 5 cambiano insieme l'unità e la versione di Claude (da `claude-opus-4-8` a Opus 5), oltre alla modalità (sub-agenti contro chat indipendenti): due o tre variabili mescolate. Fra la 5 e la 6 il modello è lo stesso.
</details>

<details><summary>Perché sapere su che cosa è stato addestrato un modello aiuterebbe a prevedere la regolarizzazione?</summary>

Perché il modello tende a produrre le forme più frequenti nei suoi dati. Se il corpus contiene poco italiano antico, ci si aspetta che le forme del testimone lontane dallo standard (`segne`, `perficione`, `Colleggio`) vengano normalizzate più spesso.
</details>

## Livello 3 · Esperto

### Che cos'è, fisicamente, un modello a pesi aperti

Quando scaricate un modello da un archivio come Hugging Face trovate, in genere, tre tipi di file: uno o più file grandi con i pesi (spesso in formato *safetensors*, diviso in parti), un file di configurazione che descrive l'architettura (numero di strati, dimensione dei vettori, numero di teste di attenzione), e i file del tokenizzatore. Accanto c'è una **scheda del modello** (*model card*), il documento proposto da Mitchell e altri nel 2019 per descrivere uso previsto, dati, valutazioni e limiti. È l'equivalente della scheda codicologica, e come quella va letta con spirito critico: la compila il produttore.

L'identità del modello, per un'edizione, è l'**impronta crittografica** dei file dei pesi, per esempio un hash SHA-256: una stringa che cambia completamente se cambia anche un solo bit del file. Nel laboratorio la calcolerete sui vostri prompt. Per un modello si fa esattamente lo stesso, sul file dei pesi.

### Stessi pesi, stesse uscite? Quasi

Al livello 1 vi ho detto che un file di pesi depositato darà fra dieci anni le stesse probabilità. È vero con una precisazione importante. I calcoli di un modello sono somme di milioni di numeri in virgola mobile, e in virgola mobile la somma non è perfettamente associativa: (a + b) + c può differire di pochissimo da a + (b + c). Su una scheda grafica l'ordine delle somme può dipendere da quante richieste vengono elaborate insieme. Ne segue che anche a temperatura zero due esecuzioni dello stesso modello possono, raramente, scegliere un token diverso quando due candidati sono quasi alla pari; e una volta scelto un token diverso, il resto della generazione diverge. Il fenomeno è stato discusso diffusamente nel 2025, per esempio in un articolo di Horace He e colleghi di Thinking Machines Lab, *Defeating Nondeterminism in LLM Inference*, che mostra come renderlo evitabile con un'implementazione apposita.

Per voi la conseguenza è precisa: la ripetibilità piena richiede **pesi, software e impostazioni** congelati insieme. Il file dei pesi è necessario, non sufficiente. È la stessa logica del vostro PARAMETRI quando dice che «un cambio di regime editoriale è un cambio di strumento».

### Quanto sono trasparenti i produttori

Nel 2023 un gruppo di Stanford guidato da Rishi Bommasani ha pubblicato il *Foundation Model Transparency Index*, che valuta i grandi produttori su un centinaio di indicatori: dati, calcolo, lavoro umano, valutazione, usi a valle. Il risultato principale era che nessun produttore si avvicinava alla trasparenza piena, e che le informazioni più scarse riguardavano proprio i dati di addestramento. I produttori che rilasciavano i pesi ottenevano in genere i punteggi complessivi più alti, ma nemmeno loro arrivavano alla trasparenza piena sui dati: pesi aperti non significa dati documentati. È la distinzione del livello 1, misurata.

### La definizione dell'OSI

La *Open Source AI Definition* dell'OSI (versione 1.0, ottobre 2024) chiede che un sistema sia rilasciato con le libertà di usarlo, studiarlo, modificarlo e condividerlo, e che siano disponibili i pesi, il codice di addestramento e di esecuzione e «informazioni sufficientemente dettagliate» sui dati. Non chiede la pubblicazione integrale dei dati, cosa che ha suscitato critiche: per alcuni è un compromesso realistico, perché i dati contengono testi sotto diritti o dati personali, per altri svuota la definizione. Per un filologo la questione è familiare: è la differenza fra un'edizione che descrive i testimoni e una che li rende consultabili.

### Letture del livello 3

- Mitchell e altri, *Model Cards for Model Reporting*, 2019.
- Bommasani e altri, *The Foundation Model Transparency Index*, 2023.
- Open Source Initiative, *The Open Source AI Definition 1.0*, 2024.
- Horace He e Thinking Machines Lab, *Defeating Nondeterminism in LLM Inference*, 2025.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | [Open Source Initiative, *The Open Source AI Definition*](https://opensource.org/ai/open-source-ai-definition) | 30 min | le quattro libertà e l'elenco dei componenti richiesti | un modello che pubblica solo i pesi rientra nella definizione? |
| 2 | Una scheda di modello su [Hugging Face](https://huggingface.co), per esempio quella di un modello OLMo e quella di un modello Llama | 40 min | le sezioni su dati, licenza, limiti | che cosa sapete dei dati di addestramento nei due casi? |
| 3 | Mitchell e altri, *Model Cards for Model Reporting*, 2019, sezioni 1-4 | 40 min | le voci proposte per la scheda | quali voci corrispondono a quelle della vostra dichiarazione V1? |
| 4 | Bommasani e altri, *The Foundation Model Transparency Index*, 2023, sintesi dei risultati | 45 min | gli indicatori sui dati | in quale area i produttori erano meno trasparenti? |
| 5 | Nel repository: [PARAMETRI](REPO:docs/PARAMETRI.md), sezioni *Modelli confrontati* e *Stato operativo* | 20 min | come viene dichiarato il cambio di versione | che cosa dovrebbe aggiungere la dichiarazione se un modello fosse eseguito in locale? |

## Percorsi trasversali che passano da qui

- **L'AI in un progetto di ricerca** (moduli 11 → 12 → 13): è la lezione che apre il discorso sull'ecosistema; la scelta fra chiuso e aperto è la prima decisione di governo di un progetto.
- **Misurare e fidarsi** (moduli 1 → 10 → 11): una misura vale quanto la stabilità dello strumento; qui si vede che cosa rende uno strumento stabile, e che cosa no.

## Laboratorio 11.1 · L'impronta digitale di uno strumento

**Che cosa vi serve**: Python 3 e una copia del repository del protocollo. **Tempo**: 45 minuti.

L'idea del laboratorio: un modello a pesi aperti è un file, e un file si identifica con la sua impronta. Lo proviamo sui file che già governano il vostro protocollo (prompt, norma, profilo), che sono lo strumento più vicino che avete a un «modello congelato».

### Passo 1. Calcolate le impronte

Salvate questo programma come `impronta.py` ed eseguitelo dalla cartella del repository con `python3 impronta.py prompts/prompt-B-interpretativa.md docs/Nota_al_testo.md profili/BCP-2-Qq-A-31.md`.

```python
# Impronta digitale di file e dichiarazione d'ambiente: che cosa resta fisso e che cosa no.
import hashlib, sys

def impronta(dati):
    return hashlib.sha256(dati).hexdigest()[:16]   # bastano 16 cifre per riconoscerlo

print("1. Impronte dei file")
for percorso in sys.argv[1:]:
    dati = open(percorso, "rb").read()
    parole = len(dati.decode("utf-8").split())
    print(f"  {impronta(dati)}  {len(dati):>6} byte  {parole:>5} parole  {percorso}")

print("\n2. Basta un carattere")
dati = open(sys.argv[1], "rb").read()
variante = dati + b" "                               # uno spazio in fondo
print("  originale:       ", impronta(dati))
print("  con uno spazio:  ", impronta(variante))

print("\n3. Dichiarazione d'ambiente di due tratti dello stesso lotto")
tratto_1 = {"unita": "1-4", "modello_claude": "claude-opus-4-8",
            "modello_gemini": "Hydrogen Thinking", "prompt_A": "v1.4",
            "prompt_B": "v2.1", "nota_al_testo": "1.0", "modalita": "sub-agenti"}
tratto_2 = {"unita": "5-6", "modello_claude": "Opus 5",
            "modello_gemini": "Hydrogen Thinking", "prompt_A": "v1.5",
            "prompt_B": "v2.2", "nota_al_testo": "1.0", "modalita": "chat indipendenti"}
for campo in tratto_1:
    segno = "  =" if tratto_1[campo] == tratto_2[campo] else "  ≠"
    print(f"{segno} {campo:<15} {tratto_1[campo]:<20} {tratto_2[campo]}")
```

Sulla versione del repository usata per scrivere questa lezione (Prompt B v2.3, *Nota al testo* 1.0, profilo aggiornato al 2026-12-05) l'uscita è questa. Se i file sono stati modificati nel frattempo, le vostre impronte saranno diverse, ed è esattamente il punto.

```
1. Impronte dei file
  6f360306ff812788   23080 byte   3514 parole  prompts/prompt-B-interpretativa.md
  1ef43b6e43c5e583   21699 byte   3259 parole  docs/Nota_al_testo.md
  e0ba4a3b360bc206   11873 byte   1874 parole  profili/BCP-2-Qq-A-31.md

2. Basta un carattere
  originale:        6f360306ff812788
  con uno spazio:   84546df7e4648f47

3. Dichiarazione d'ambiente di due tratti dello stesso lotto
  ≠ unita           1-4                  5-6
  ≠ modello_claude  claude-opus-4-8      Opus 5
  = modello_gemini  Hydrogen Thinking    Hydrogen Thinking
  ≠ prompt_A        v1.4                 v1.5
  ≠ prompt_B        v2.1                 v2.2
  = nota_al_testo   1.0                  1.0
  ≠ modalita        sub-agenti           chat indipendenti
```

Domanda: su un sistema configurato con la localizzazione minima «C», `wc -w` conta nel Prompt B 3278 parole, non 3514. Perché, e conta?

<details><summary>Risposta</summary>

I due programmi definiscono «parola» in modo diverso. Python decodifica il testo in UTF-8 e divide su ogni spazio bianco. `wc` nella localizzazione «C» non riconosce i caratteri non ASCII come caratteri stampabili, e quindi non conta come parole le sequenze fatte solo di quei caratteri, per esempio `—` o `→`; con una localizzazione UTF-8 (`LC_ALL=C.UTF-8 wc -w`) dà anch'esso 3514. Conta per la stessa ragione per cui il PARAMETRI chiede un denominatore dichiarato: un conteggio vale con la sua definizione. L'impronta, invece, non dipende da nessuna convenzione: è calcolata sui byte.
</details>

### Passo 2. Uno spazio basta

Guardate la sezione 2 dell'uscita. Avete aggiunto un solo spazio in fondo al Prompt B, e l'impronta è cambiata da `6f36…` a `8454…`: non di poco, completamente. Domanda: se un collaboratore vi dice «ho usato il Prompt B v2.3», che cosa vi garantisce l'impronta che il numero di versione non garantisce?

<details><summary>Risposta</summary>

Il numero di versione è una dichiarazione: qualcuno potrebbe aver corretto un refuso senza aggiornarlo. L'impronta è una verifica: se coincide, il file è identico byte per byte. Per un modello a pesi aperti vale lo stesso: il nome del modello è una dichiarazione, l'impronta del file dei pesi è l'identità.
</details>

### Passo 3. Il campo che manca

Ora aggiungete al solo `tratto_2` un campo, scrivendo la riga del dizionario così: `"prompt_B": "v2.2", "nota_al_testo": "1.0", "modalita": "chat indipendenti", "K": 2}`. Eseguite di nuovo. La sezione 3 non cambia affatto: il campo `K` non compare. Domanda: perché, e perché è pericoloso?

<details><summary>Risposta</summary>

Il ciclo scorre i campi di `tratto_1`, che non ha `K`: il campo presente solo nel secondo tratto viene ignorato in silenzio. È pericoloso perché un confronto che non vede le differenze dà un falso senso di omogeneità: è proprio il tipo di difetto che una dichiarazione d'ambiente non deve avere.
</details>

### Passo 4. Correggete il confronto

Sostituite le ultime tre righe del programma con queste:

```python
for campo in sorted(set(tratto_1) | set(tratto_2)):
    v1, v2 = tratto_1.get(campo, "—"), tratto_2.get(campo, "—")
    segno = "  =" if v1 == v2 else "  ≠"
    print(f"{segno} {campo:<15} {str(v1):<20} {v2}")
```

Eseguite. La sezione 3 deve diventare:

```
  ≠ K               —                    2
  ≠ modalita        sub-agenti           chat indipendenti
  ≠ modello_claude  claude-opus-4-8      Opus 5
  = modello_gemini  Hydrogen Thinking    Hydrogen Thinking
  = nota_al_testo   1.0                  1.0
  ≠ prompt_A        v1.4                 v1.5
  ≠ prompt_B        v2.1                 v2.2
  ≠ unita           1-4                  5-6
```

Il campo mancante ora si vede. Aggiungete `"K": 2` anche a `tratto_1` (il pilota è a K = 2 su tutto il lotto) e verificate che la riga diventi `=`.

<details><summary>Che cosa osservare</summary>

Un campo assente non è un campo uguale. Nella dichiarazione d'ambiente vera, un'informazione non registrata per un tratto (per esempio i parametri di decodifica in chat) va scritta come «non impostabile» o «non nota», non lasciata vuota.
</details>

### Passo 5. Progettate la dichiarazione per un modello locale

Senza scrivere codice: immaginate di aggiungere al lotto 2 un terzo fornitore, un modello a pesi aperti eseguito sul vostro computer. Scrivete il dizionario `tratto_locale` con tutti i campi che servirebbero perché un collega possa rifare la stessa esecuzione fra cinque anni.

<details><summary>Una soluzione possibile</summary>

Oltre ai campi esistenti: nome del modello e della sua variante; impronta SHA-256 del file dei pesi; formato e livello di quantizzazione (lezione 11.3); programma di esecuzione e sua versione (per esempio llama.cpp con il numero di versione); parametri di decodifica (temperatura, seme casuale); dimensione massima del contesto; hardware; impronte dei file di prompt e profilo; data. Notate che per un modello chiuso metà di questi campi non si potrebbe compilare.
</details>
