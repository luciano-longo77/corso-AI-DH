# Lezione 6.6 · Leggere un manoscritto: l'immagine contro l'attesa

**Parte**: Modulo 6 · Generare e vedere · lezione 6 di 6
**Durata**: livello 1, 35 minuti · livello 2, 40 minuti · livello 3, 45 minuti · laboratorio, un'ora
**Percorsi**: P1, P2, P4

## Dove eravamo rimasti

Il modulo ha seguito due strade. Nelle lezioni 6.1-6.4 abbiamo seguito l'uscita: dal vettore finale ai logit, dai logit al token, con le manopole della scelta e le ragioni per cui due passate divergono. Nella lezione 6.5 abbiamo seguito l'entrata: la fotografia ridotta, tagliata in patch, trasformata in token visivi che entrano nella stessa sequenza del testo.

Oggi le due strade si incontrano. Quando il modello scrive la trascrizione di una riga, ogni token che produce nasce da un unico calcolo, che tiene conto insieme di ciò che vede nell'immagine e di ciò che si aspetta dalla lingua. Capire come queste due forze si combinano è capire quasi tutti gli errori che avete registrato nel log di A 31.

## Livello 1 · Essenziale

### Come fa a leggere una mano che non ha mai visto?

Cominciamo da una domanda che vi sarete posti. Nessuno ha addestrato Claude o Gemini sulla mano di A 31. Eppure trascrivono la grande maggioranza delle righe correttamente. Come è possibile?

Per due ragioni, che lavorano insieme. La prima è visiva: durante il pre-addestramento questi modelli hanno visto moltissime immagini contenenti testo, e verosimilmente anche documenti antichi, per cui hanno imparato a riconoscere forme di lettere, legature, abbreviazioni comuni. La seconda è linguistica: il modello conosce la lingua, e quindi può «indovinare» una parola anche da una lettura parziale. Se vede chiaramente «deuot» e poi qualcosa di confuso, sa che «deuotione» è molto più probabile di qualunque altra continuazione.

Anche voi leggete così. Davanti a una parola mezzo sbiadita, non decifrate lettera per lettera: riconoscete la forma generale, e la lingua completa il resto. È una capacità preziosa. Ed è anche, come vedremo, la fonte degli errori più insidiosi.

### Due voci nello stesso calcolo

Ricordate il quadro della lezione 6.1: per ogni token il modello calcola un logit, un punteggio, e poi la softmax lo trasforma in probabilità. Nel modello multimodale, in quel punteggio entrano due contributi che non si possono separare dall'esterno, ma che conviene immaginare distinti:

- l'**evidenza visiva**: quanto l'immagine sostiene quel candidato;
- l'**attesa linguistica**: quanto quel candidato è probabile, dato tutto ciò che il modello sa della lingua e tutto ciò che ha già scritto.

Pensate a due consulenti che danno un parere sulla stessa parola. Uno ha guardato la carta, l'altro conosce benissimo l'italiano. Il modello somma i loro pareri. Quando l'immagine è nitida, il primo consulente parla forte e vince. Quando l'immagine è debole, perché il tratto è sottile, la riga è stretta, l'inchiostro è sbiadito, il primo consulente bisbiglia, e vince il secondo.

Quel secondo consulente, l'attesa linguistica, ha un nome tecnico preso dalla statistica: **prior**, cioè ciò che si crede *prima* di guardare l'evidenza.

### Il caso di `segne`

Prendiamo un caso vero. A c. 4r di A 31 il manoscritto ha `segne`, una forma che l'editore ha fissato sull'originale come medio-dialettale, non errore per *segno*. L'italiano che il modello conosce meglio si aspetta, con grande forza, *segno*.

Nel laboratorio di questa lezione c'è un modello giocattolo, con numeri costruiti per l'esercizio, che rende visibile il conflitto. L'immagine favorisce `segne` con un certo punteggio; la lingua favorisce `segno` con un punteggio più alto. Un parametro, la **nitidezza**, regola quanto forte parla l'immagine. Ecco che cosa succede:

| nitidezza dell'immagine | p(segne) | p(segno) | il greedy scrive |
|---|---|---|---|
| 0,5 | 12% | 88% | segno |
| 1 | 27% | 73% | segno |
| 1,5 | 50% | 50% | (parità) |
| 2 | 73% | 27% | segne |
| 3 | 95% | 5% | segne |

Sotto una certa nitidezza, l'attesa vince. Sopra, vince l'immagine. E in mezzo c'è una zona in cui i due candidati sono vicini: è la zona in cui, come abbiamo visto nella lezione 6.4, le passate divergono.

### Una tipologia degli errori

Con questo quadro si può costruire una piccola tipologia. Non serve a classificare tutto, ma a sapere dove guardare.

| situazione | che cosa succede | esempi in A 31 |
|---|---|---|
| parola chiara e frequente | immagine e attesa concordano: lettura corretta | la grande maggioranza delle righe |
| parola chiara ma rara | l'attesa spinge verso la forma frequente: regolarizzazione | `segno` per `segne`, `Collegio` per `Colleggio`, `fù` per `fu` |
| iniziale ambigua di un nome raro | nessuna attesa forte, immagine debole: oscillazione | *Riglione*, sei varianti registrate; `Biata` per *Riata* |
| segno sottile | l'immagine non arriva o arriva debole: segno perso o frainteso | il titulus di `osserua(n)za`, letto due volte su quattro come segno di fine riga |
| lacuna o segno non decifrabile | il modello riempie con la forma più probabile | nella prima applicazione, archiviata, un segno non decifrabile a c. 26r reso come «in» davanti a «Croce» |

Guardate la differenza fra la seconda e la terza riga. Nella terza, il modello è incerto, e la sua incertezza si vede: l'iniziale di *Riglione* cambia a ogni passata, e chiunque si insospettisce. Nella seconda, il modello è sicuro, e la sua sicurezza è sbagliata. Le note di A 31 chiamano questi due casi «due meccanismi d'errore distinti»: l'oscillazione paleografica «si segnala da sé», la regolarizzazione verso il previsto no.

### Verifica

<details><summary>Quali due capacità permettono a un modello di leggere una mano su cui non è stato addestrato?</summary>

Una capacità visiva, appresa vedendo moltissime immagini con testo, e una linguistica: la conoscenza della lingua gli permette di completare una parola letta solo in parte.
</details>

<details><summary>Perché `segno` per `segne` è più pericoloso dell'oscillazione sull'iniziale di *Riglione*?</summary>

Perché l'oscillazione si vede: le passate divergono e l'editore si insospettisce. La regolarizzazione è prodotta con sicurezza, si ripete identica e passa ogni controllo di coerenza.
</details>

<details><summary>Che cos'è il prior, detto con parole vostre?</summary>

È ciò che il modello si aspetta prima di guardare l'immagine: la probabilità di una parola data la lingua e il testo già scritto.
</details>

### Riepilogo in cinque righe

1. Il modello legge combinando, nello stesso calcolo, evidenza visiva e attesa linguistica.
2. Quando l'immagine è nitida vince l'evidenza; quando è debole vince l'attesa.
3. Le forme rare scritte chiaramente sono il punto critico: l'attesa le regolarizza con sicurezza.
4. Le forme ambigue producono oscillazione, che si vede; le regolarizzazioni sicure non si vedono.
5. Gli errori più insidiosi sono quelli su cui tutte le passate concordano.

## Livello 2 · Approfondito

### Spostare l'attesa con il contesto

Se l'errore nasce dall'attesa, si può cambiare l'attesa. È ciò che fa il **profilo del testimone** di A 31, un documento che elenca le abitudini di questa mano, con attestazioni e luoghi, e che si dà al modello come terzo input accanto al prompt ([profili/BCP-2-Qq-A-31.md](REPO:profili/BCP-2-Qq-A-31.md)). Nella tabella delle geminate e delle vocali compare proprio `segne`, a c. 4r r. 10.

Nel modello giocattolo, il profilo alza l'attesa di `segne` da 0 a 1,5. Con nitidezza 1, la probabilità di `segne` passa dal 27% al 62%: il candidato giusto è in testa. È la lezione 6.1 applicata: il contesto cambia il vettore finale, e il vettore finale cambia la classifica.

### Il rovescio: l'attesa dell'irregolare

Ma il contesto non elimina il meccanismo. Ne cambia il verso. Le note di A 31 documentano questo fenomeno con precisione all'unità cc. 4v-5r. Accanto alle passate «cieche», è stata usata una sessione a contesto esteso, che aveva lavorato a lungo sul testimone. Questa sessione ha commesso meno errori delle altre, ed è stata la sola a segnalare con `[?]` i due punti davvero sottodeterminati. Ma ha anche commesso due errori che nessun'altra fonte aveva fatto: `Ygnatio` per `Ignatio` ed `essa Compagnia` per `essa compagnia`. Le note li descrivono così: questi errori «hanno prodotto più irregolarità di quanta ce ne sia sulla pagina».

| | che cosa si aspetta | errori tipici |
|---|---|---|
| sessione cieca | la lingua standard | `Collegio` per `Colleggio`, `un altra`, `perfezione` per `perficione` |
| sessione a contesto esteso | l'idioletto del testimone | `Ygnatio` per `Ignatio`, `Compagnia` per `compagnia` |

Nel laboratorio riproduciamo il fenomeno con il modello giocattolo. Con la stessa evidenza visiva a favore di `Ignatio`, la sessione cieca scrive `Ignatio` all'88%; la sessione che si aspetta grafie irregolari scende al 38% e scrive `Ygnatio`. Il meccanismo è uno, scrivono le note: «l'attesa che prevale sull'immagine».

### Fonti con bias diversi

Da qui viene la conclusione metodologica più importante del primo lotto, che ora potete leggere fino in fondo. All'unità cc. 3v-4r le due fonti, Claude e Gemini, regolarizzavano entrambe verso lo standard: i loro errori si allineavano, e una maggioranza semplice avrebbe sbagliato in 16 righe su 36. All'unità cc. 4v-5r, con una terza fonte dal bias opposto, la maggioranza semplice sarebbe stata giusta in 8 delle 11 righe non unanimi e non si sarebbe formata nelle altre 3: nessuna lezione falsa. Il documento dei parametri ne trae la regola: «la variabile decisiva non è K, è l'indipendenza dei bias fra le fonti» ([docs/PARAMETRI.md](REPO:docs/PARAMETRI.md)).

In termini di questo modulo: ripetere la stessa fonte vuol dire estrarre di nuovo dalla stessa distribuzione, con lo stesso prior. Aggiungere una fonte con un prior diverso vuol dire chiedere un parere a un consulente che sbaglia in un'altra direzione. Gli errori non si sommano più.

### Nel vostro lavoro: la regola del profilo

Il profilo di A 31 contiene una regola che, alla luce di questa lezione, è quasi una formula: il profilo «allarga ciò che accetti, non restringe ciò che leggi». Un profilo che dicesse «questa mano scrive `fù`» sposterebbe l'attesa così tanto da far perdere l'unica eccezione, `fu` a c. 4r r. 15, che è proprio l'errore commesso da tutte e quattro le passate. Per questo il profilo registra conteggi e luoghi, non regole: `fù` 15 volte, `fu` una. Serve ad alzare il prior delle forme del testimone *quanto basta* perché l'immagine possa vincere, non a sostituire l'immagine.

E c'è un ultimo dato delle note che riassume tutto il modulo. Lo stesso modello ha ridotto la geminata di `Colleggio` due volte nella stessa unità: al livello A leggendo dall'immagine, al livello B applicando la norma, con prompt diversi e in sessioni separate. Le note: «non è un errore di lettura né un errore di norma: è la stessa attesa che agisce due volte». Il prior non sta nell'immagine e non sta nel prompt. Sta nel modello.

### Verifica

<details><summary>Che cosa fa, nel modello giocattolo, il profilo del testimone?</summary>

Alza il punteggio linguistico della forma del testimone (`segne` da 0 a 1,5). Con la stessa evidenza visiva, la forma giusta passa dal 27% al 62% e va in testa.
</details>

<details><summary>Perché una sessione a contesto esteso può scrivere `Ygnatio` dove il manoscritto ha `Ignatio`?</summary>

Perché il contesto l'ha abituata a un testimone pieno di grafie irregolari e ha alzato il prior delle forme irregolari. Dove l'evidenza visiva non è schiacciante, l'attesa dell'irregolare vince sull'immagine, nel verso opposto alla regolarizzazione.
</details>

<details><summary>Perché aggiungere una fonte con bias opposto informa più che ripetere la stessa fonte?</summary>

Perché una ripetizione estrae dalla stessa distribuzione, con lo stesso prior, e ne riproduce gli errori sistematici; una fonte con prior diverso sbaglia in altri punti, e il confronto fa emergere proprio gli errori che la ripetizione nasconde.
</details>

## Livello 3 · Esperto

### La lente bayesiana

Per un candidato w, data l'immagine I e il contesto c, la regola di Bayes dice:

P(w | I, c) ∝ P(I | w) · P(w | c)

e, in logaritmi,

log P(w | I, c) = log P(I | w) + log P(w | c) + costante

Il primo termine è la verosimiglianza visiva, il secondo il prior linguistico. Il modello del laboratorio è esattamente questa somma, con un fattore di nitidezza che moltiplica il termine visivo. Un modello multimodale vero non calcola i due termini separatamente: produce un unico logit con un'unica rete. Ma la scomposizione è una lente utile, e spiega bene i fenomeni osservati. Un'immagine degradata appiattisce la verosimiglianza (tutti i candidati diventano quasi ugualmente compatibili con ciò che si vede), e un termine piatto lascia decidere il prior.

### I prior linguistici nella letteratura

Il fenomeno è noto da prima dei modelli attuali. Nella risposta a domande su immagini (*visual question answering*), Goyal e altri (2017) hanno mostrato che i modelli rispondevano spesso sulla base della sola domanda, ignorando in buona parte l'immagine: a una domanda sul colore delle banane, per esempio, «gialle» è una risposta che si può dare senza guardare. Per correggere la misura costruirono un insieme di dati bilanciato, in cui per ogni domanda esistono immagini simili con risposte diverse. Nei modelli multimodali generativi lo stesso meccanismo produce le cosiddette allucinazioni di oggetti: il modello descrive oggetti che «di solito» stanno in una scena ma che nell'immagine non ci sono (Li e altri, 2023, il metodo di valutazione POPE). Fra le contromisure proposte c'è la decodifica contrastiva visiva (Leng e altri, 2024), che confronta le distribuzioni ottenute con l'immagine originale e con un'immagine degradata, e penalizza i candidati che restano probabili anche quando l'immagine è rovinata: cioè, in termini bayesiani, quelli sostenuti soprattutto dal prior.

Un sistema di riconoscimento della scrittura (HTR) addestrato su una mano specifica, come quelli che si costruiscono in Transkribus, ha in genere un modello della lingua molto più ridotto: sbaglia di più dove la scrittura è difficile, ma regolarizza meno. È una fonte con un bias diverso, nel senso della sezione precedente.

### Che cosa ne segue per un protocollo

Tre conseguenze, in forma di principi. Primo: la divergenza fra passate segnala i punti a verosimiglianza piatta e prior debole; non segnala i punti a prior forte e sbagliato. Secondo: nessuna impostazione di decodifica (lezione 6.3) e nessun numero di ripetizioni (lezione 6.4) cambia il prior; lo cambiano il contesto, il modello o la fonte. Terzo: le forme del testimone più lontane dalla lingua standard sono, per costruzione, quelle a più alto rischio, e meritano un controllo sull'originale anche quando tutte le fonti concordano. È, riformulata, la conclusione delle note di A 31: l'applicazione della norma è delegabile, la lettura dall'immagine no.

### Letture del livello 3

- Yash Goyal e altri, *Making the V in VQA Matter: Elevating the Role of Image Understanding in Visual Question Answering*, CVPR 2017.
- Yifan Li e altri, *Evaluating Object Hallucination in Large Vision-Language Models*, 2023.
- Sicong Leng e altri, *Mitigating Object Hallucinations in Large Vision-Language Models through Visual Contrastive Decoding*, CVPR 2024.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | [data/trascrizioni/A31_note-editoriali.md](REPO:data/trascrizioni/A31_note-editoriali.md), sezioni «Due meccanismi d'errore distinti» e «L'inversione del bias e l'indipendenza delle fonti» | 30 min | la tabella sessione cieca contro sessione a contesto esteso | come descrivereste i due errori della sessione primaria con le parole «verosimiglianza» e «prior»? |
| 2 | [profili/BCP-2-Qq-A-31.md](REPO:profili/BCP-2-Qq-A-31.md), sezioni «Come si usa questo profilo» e «Geminate, scempie, vocali» | 25 min | la regola «allarga ciò che accetti» | perché il profilo registra conteggi e luoghi invece di regole? |
| 3 | Goyal e altri, 2017, introduzione e figura 1 | 30 min | le coppie di immagini con risposte opposte | quale esperimento analogo si potrebbe costruire per un manoscritto? |
| 4 | Li e altri, 2023, sezioni introduttive | 30 min | la definizione di allucinazione di oggetti | quale corrispondente ha, in una trascrizione, un «oggetto allucinato»? |
| 5 | [docs/PARAMETRI.md](REPO:docs/PARAMETRI.md), «Ruolo del loop K» e il paragrafo sulla procedura del lotto 2 | 20 min | la scelta di tre fonti al livello A | perché tre fonti al livello A e due al livello B? |

## Percorsi trasversali che passano da qui

- **Capire perché il modello regolarizza e allucina** (moduli 1 → 5 → 6 → 12): questa lezione è il punto d'arrivo del percorso; la regolarizzazione è il prior che vince su un'evidenza visiva insufficiente, e il riempimento delle lacune ne è il caso estremo.
- **Dal manoscritto al modello** (moduli 3 → 4 → 6): qui le due strade del modulo, testo e immagine, si incontrano nello stesso logit.
- **Misurare e fidarsi** (moduli 6 → 10): l'indipendenza dei bias fra le fonti è ciò che rende informativo un confronto; il modulo 10 ne trarrà le conseguenze per la valutazione.

## Laboratorio 6.6 · Due consulenti per una parola

**Che cosa vi serve**: Python 3; per il passo 5, l'accesso a un modello multimodale in chat e un'immagine di una vostra carta. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Copiate il programma in un file `evidenza.py` ed eseguitelo.

```python
# Evidenza visiva contro attesa linguistica: un modello giocattolo.
# Per ogni candidato il logit è la somma di due contributi:
#   nitidezza x punteggio visivo  +  punteggio linguistico (l'attesa, il "prior").
# Tutti i numeri sono costruiti per l'esercizio, non misurati su un modello.
import math

def softmax(z):
    m = max(z.values())
    e = {k: math.exp(v - m) for k, v in z.items()}
    s = sum(e.values())
    return {k: v / s for k, v in e.items()}

def leggi(visivo, linguistico, nitidezza):
    z = {k: nitidezza * visivo[k] + linguistico[k] for k in visivo}
    return softmax(z)

# c. 4r: il manoscritto ha «segne»; l'italiano si aspetta «segno».
visivo = {"segne": 2.0, "segno": 0.0}       # l'immagine favorisce «segne»
lingua = {"segne": 0.0, "segno": 3.0}       # la lingua favorisce «segno»

print("nitidezza  p(segne)  p(segno)   il greedy scrive")
for nitidezza in (0.5, 1.0, 1.5, 2.0, 3.0):
    p = leggi(visivo, lingua, nitidezza)
    print(f"{nitidezza:9.1f}  {p['segne']:8.2f}  {p['segno']:8.2f}   {max(p, key=p.get)}")
```

Dovete ottenere esattamente questo:

```
nitidezza  p(segne)  p(segno)   il greedy scrive
      0.5      0.12      0.88   segno
      1.0      0.27      0.73   segno
      1.5      0.50      0.50   segne
      2.0      0.73      0.27   segne
      3.0      0.95      0.05   segne
```

Domanda: a nitidezza 1,5 le due probabilità sono identiche, eppure il programma scrive `segne`. Perché?

<details><summary>Risposta</summary>

Perché i due logit sono esattamente uguali (1,5 × 2 = 3, contro 3) e la funzione `max` di Python, in caso di parità, restituisce il primo elemento incontrato, che nel dizionario è `segne`. È una regola arbitraria, come nel passo 1 del laboratorio 6.4: in parità decide l'ordine, non il testo.
</details>

### Passo 2. La soglia

Senza eseguire nulla, calcolate a quale nitidezza `segne` comincia a vincere con questi numeri. Poi verificatelo aggiungendo `1.4` e `1.6` alla lista delle nitidezze.

<details><summary>Risposta</summary>

`segne` vince quando nitidezza × 2 > 3, cioè sopra 1,5. Con 1,4 il programma scrive `segno` (logit 2,8 contro 3), con 1,6 scrive `segne` (3,2 contro 3). La soglia dipende dal rapporto fra la forza dell'attesa (3) e quella dell'evidenza per unità di nitidezza (2): un'attesa più forte richiede un'immagine più nitida.
</details>

### Passo 3. Il profilo del testimone

Rimettete la lista originale e aggiungete in fondo:

```python
# Passo 3: il profilo del testimone entra nel contesto e sposta l'attesa.
lingua_profilo = {"segne": 1.5, "segno": 3.0}
p = leggi(visivo, lingua_profilo, 1.0)
print(f"\ncon il profilo, nitidezza 1.0: p(segne) = {p['segne']:.2f}")
```

L'ultima riga deve essere `con il profilo, nitidezza 1.0: p(segne) = 0.62`. Domanda: che cosa succederebbe se il profilo alzasse l'attesa di `segne` a 5, cioè più di quella di `segno`?

<details><summary>Risposta</summary>

`segne` vincerebbe anche con nitidezza zero, cioè senza guardare l'immagine. È il rischio che la regola del profilo di A 31 vuole evitare: un profilo troppo forte non aiuta a leggere, sostituisce la lettura. Se in un'altra carta lo scrivente avesse scritto `segno`, il modello scriverebbe comunque `segne`.
</details>

### Passo 4. L'inversione del bias

Aggiungete ancora:

```python
# Passo 4: c. 4v, il manoscritto ha «Ignatio». Sessione cieca e sessione
# a contesto esteso, che si aspetta le grafie irregolari del testimone.
visivo_i = {"Ignatio": 1.5, "Ygnatio": 0.0}
cieca    = {"Ignatio": 0.5, "Ygnatio": 0.0}
estesa   = {"Ignatio": 0.0, "Ygnatio": 2.0}
for nome, lingua_i in (("cieca", cieca), ("contesto esteso", estesa)):
    p = leggi(visivo_i, lingua_i, 1.0)
    print(f"sessione {nome:<16} p(Ignatio) = {p['Ignatio']:.2f}  scrive {max(p, key=p.get)}")
```

Le ultime due righe devono essere:

```
sessione cieca            p(Ignatio) = 0.88  scrive Ignatio
sessione contesto esteso  p(Ignatio) = 0.38  scrive Ygnatio
```

Domanda: i numeri sono inventati, il fenomeno no. Quale dato delle note di A 31 questo passo imita?

<details><summary>Risposta</summary>

L'errore esclusivo della sessione primaria a contesto esteso all'unità cc. 4v-5r, `Ygnatio` per `Ignatio`, che nessuna delle passate cieche aveva commesso. Le note lo leggono come l'immagine speculare della regolarizzazione: la stessa attesa che prevale sull'immagine, ma nel verso dell'irregolare.
</details>

### Passo 5. La prova con un modello vero

Scegliete una riga di una vostra carta che contenga una forma lontana dall'italiano standard (una geminata o una scempia inattesa, una grafia latineggiante). Ritagliate l'immagine della sola riga. Poi, in due chat nuove dello stesso modello:

1. nella prima, chiedete una trascrizione diplomatica della riga, senza altro contesto;
2. nella seconda, chiedete la stessa trascrizione, ma premettete un breve elenco di forme del vostro testimone, *in cui la forma di quella riga non compare*, e qualche altra forma irregolare della stessa mano.

Confrontate le due trascrizioni con il programma `confronta.py` del laboratorio 6.4 e con l'immagine. Domanda: la seconda chat ha introdotto irregolarità che sulla riga non ci sono?

<details><summary>Che cosa osservare</summary>

Non c'è un risultato atteso fisso: dipende dal modello, dalla riga, dall'immagine. Osservate in quale direzione vanno gli scostamenti dall'immagine. Nella prima chat ci si aspetta, se ci sono errori, una spinta verso lo standard; nella seconda, una spinta possibile verso le grafie del vostro elenco, anche dove la riga non le ha. Registrate entrambi i casi: sono esattamente le due direzioni d'errore che le note di A 31 descrivono, e averle viste sul vostro testimone vi dice quale tipo di fonte aggiungere al confronto.
</details>
