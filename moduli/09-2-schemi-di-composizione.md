# Lezione 9.2 · Cinque schemi per comporre le chiamate

**Parte**: Modulo 9 · Architetture e protocolli · lezione 2 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, un'ora · laboratorio, un'ora
**Percorsi**: P3, P4

## Dove eravamo rimasti

Nella lezione precedente abbiamo separato due famiglie di sistemi: i workflow, in cui il percorso lo scrivete voi, e gli agenti, in cui lo sceglie il modello. Abbiamo concluso che il cuore del vostro protocollo è, e deve restare, un workflow.

Ma «workflow» è una parola larga. Fra «una chiamata e basta» e «un agente libero» ci sono molti modi di collegare più chiamate. Oggi impariamo i cinque più usati. Vedrete che tre li usate già, senza chiamarli così, e che un quarto vi manca e potrebbe esservi utile.

## Livello 1 · Essenziale

### Partiamo da una redazione

Pensate a come lavora la redazione di un'edizione a più mani. Ci sono cinque gesti organizzativi che riconoscete subito.

1. Si lavora **in fasi**: prima la trascrizione, poi la revisione, poi la composizione. E fra una fase e l'altra qualcuno controlla che il lavoro sia in ordine prima di passarlo avanti.
2. Si **smista**: il materiale in latino va al latinista, le carte danneggiate al paleografo, il resto alla trascrizione ordinaria.
3. Si lavora **in parallelo**: o si divide il fascicolo fra più collaboratori, oppure si fa leggere lo stesso passo difficile a tre persone per confrontare le letture.
4. C'è un **curatore** che riceve il compito generale, decide come dividerlo, lo distribuisce e poi ricompone i pezzi.
5. C'è un **revisore** che legge, segnala, rimanda all'autore, e così via finché il testo non va.

Questi cinque gesti sono, quasi parola per parola, i cinque schemi di composizione descritti in *Building effective agents*. Vediamoli uno per uno.

### Primo schema: la catena

La **catena di prompt** (*prompt chaining*) divide il compito in passi fissi. L'uscita di un passo è l'ingresso del successivo. Fra un passo e l'altro si può mettere un controllo scritto in codice, che in inglese si chiama ***gate***, cancello: se il controllo fallisce, la catena si ferma invece di propagare l'errore.

Perché funziona? Perché ogni passo è più semplice del compito intero. Chiedere a un modello «trascrivi e normalizza» in un colpo solo è chiedergli di fare due mestieri insieme. Chiedergli prima la diplomatica e poi, su quella, l'interpretativa è chiedergli un mestiere alla volta.

Il vostro protocollo è una catena: Prompt A, validazione, Prompt B, validazione. E il gate fra i passi siete voi.

### Secondo schema: l'instradamento

L'**instradamento** (*routing*) mette all'inizio un passo che classifica l'ingresso e lo manda a un percorso specializzato. Ha senso quando gli ingressi sono di tipo diverso e chiedono trattamenti diversi.

Il classificatore può essere un modello, ma spesso è meglio che sia un programma. Nel laboratorio di oggi ne scriviamo uno, su regole esplicite, e lo facciamo girare sulle righe vere del diplomatico di A 31, dal frontespizio a c. 5r. Ecco come le smista:

| percorso | righe | che cosa farne |
|---|---|---|
| ordinaria | 117 | passata normale |
| monosillabo accentato (`fù`, `à`, `hà`...) | 25 | più passate e controllo mirato |
| confine di carta (richiamo o segnatura) | 18 | sempre all'editore |
| abbreviazione sciolta | 9 | passata normale con verifica N1 |
| **totale** | **169** | |

Guardate che cosa ottiene questo smistamento: delle 169 righe, 43 meritano un'attenzione speciale, e ciascuna per un motivo dichiarato. L'attenzione umana, che è la risorsa più scarsa, si concentra dove serve.

### Terzo schema: la parallelizzazione

La **parallelizzazione** fa lavorare più chiamate insieme. Ha due varianti, molto diverse fra loro.

- Il **sezionamento** (*sectioning*): parti diverse dello stesso compito vanno a chiamate diverse. Dieci unità a dieci chiamate contemporanee. Si guadagna tempo.
- Il **voto** (*voting*): lo stesso compito va a più chiamate, e si confrontano le risposte. Si guadagna una misura di variabilità, e a volte una risposta migliore.

Il vostro loop K è un voto, o meglio, è la sua prima metà: più passate indipendenti della stessa unità. La seconda metà, cioè decidere a maggioranza, il protocollo di A 31 l'ha esclusa nel pilota, e per ottime ragioni che vediamo nella prossima lezione.

### Quarto schema: orchestratore e lavoratori

Nello schema **orchestratore e lavoratori** (*orchestrator-workers*) un modello riceve il compito, lo scompone da sé in sotto-compiti, li delega ad altre chiamate e poi ricompone i risultati. A differenza del sezionamento, qui la divisione **non è scritta in anticipo**: la decide l'orchestratore, caso per caso.

È lo schema del curatore del volume collettaneo. È anche il primo dei cinque in cui il modello decide una parte del percorso: siamo a cavallo fra workflow e agente. Serve quando i sotto-compiti non si possono prevedere: un agente che riceve «trascrivi il fascicolo» e decide da sé come dividerlo, magari perché alcune carte sono bianche e altre hanno aggiunte marginali.

### Quinto schema: valutatore e ottimizzatore

Nello schema **valutatore e ottimizzatore** (*evaluator-optimizer*) un modello produce, un altro giudica secondo criteri espliciti, il primo corregge tenendo conto del giudizio, e si ripete finché il valutatore è soddisfatto o si raggiunge un numero massimo di giri.

È l'autore con il suo revisore. Funziona a una condizione precisa, che è il punto più importante di questa lezione: **il valutatore deve avere qualcosa che il produttore non ha**. Criteri più espliciti, uno strumento di verifica, un'altra fonte, un altro modo di sbagliare. Due copie dello stesso modello, con la stessa formazione e le stesse attese, tendono a concordare anche sugli errori: il revisore approva proprio ciò che avrebbe sbagliato lui stesso.

### I cinque schemi in una tabella

| schema | chi decide il percorso | quando usarlo | nel vostro lavoro |
|---|---|---|---|
| catena | il codice | il compito si scompone in fasi stabili | A → validazione → B → validazione |
| instradamento | il codice, dopo una classificazione | ingressi di tipo diverso | manca: righe «a rischio» verso un controllo più stretto |
| parallelizzazione | il codice | parti indipendenti, oppure misura della variabilità | il loop K |
| orchestratore e lavoratori | in parte il modello | sotto-compiti non prevedibili | non usato, e per buone ragioni |
| valutatore e ottimizzatore | il codice, con un giudizio del modello | criteri di qualità espliciti | l'editore che confronta con l'originale |

### Verifica

<details><summary>Che cos'è un gate, e dove sta nel vostro protocollo?</summary>

È un controllo inserito fra due passi di una catena, che ferma il percorso se l'uscita del primo passo non è in ordine. Nel protocollo il gate principale è la validazione umana fra il livello A e il livello B.
</details>

<details><summary>Che differenza c'è fra sezionamento e voto?</summary>

Nel sezionamento chiamate diverse fanno parti diverse del compito, e si guadagna tempo. Nel voto più chiamate fanno lo stesso compito, e si confrontano le risposte: si guadagna una misura di variabilità, e a volte una risposta migliore.
</details>

<details><summary>Qual è la condizione perché lo schema valutatore e ottimizzatore serva davvero?</summary>

Che il valutatore abbia qualcosa che il produttore non ha: criteri più espliciti, uno strumento, un'altra fonte, attese diverse. Altrimenti tende a confermare gli stessi errori.
</details>

### Riepilogo in cinque righe

1. Catena: passi fissi, l'uscita di uno è l'ingresso del successivo, con controlli fra i passi.
2. Instradamento: si classifica l'ingresso e lo si manda al percorso adatto.
3. Parallelizzazione: parti diverse insieme (sezionamento) o lo stesso compito più volte (voto).
4. Orchestratore e lavoratori: un modello divide il compito da sé e ricompone.
5. Valutatore e ottimizzatore: produzione e giudizio alternati, utili solo se il giudice vede qualcosa in più.

## Livello 2 · Approfondito

### Il valutatore, in numeri

Facciamo un piccolo calcolo. Supponete che il valutatore riconosca un certo errore con probabilità r, e che il produttore, avvertito, lo corregga con probabilità c. A ogni giro l'errore sopravvive con probabilità 1 − r · c. Dopo n giri sopravvive con probabilità (1 − r · c) elevato alla n.

| | dopo 1 giro | dopo 2 giri | dopo 3 giri |
|---|---|---|---|
| r = 0,5, c = 0,8 | 0,60 | 0,36 | 0,22 |
| r = 0,05, c = 0,8 | 0,96 | 0,92 | 0,88 |

Nella prima riga iterare serve molto. Nella seconda, dove il valutatore quasi non vede l'errore, tre giri lo lasciano passare quasi nove volte su dieci, e intanto avete pagato tre volte il costo. Il punto è che r non è una costante: dipende dalla **classe** di errori. Per le sviste casuali può essere alto. Per la regolarizzazione verso la forma attesa, che il valutatore condivide col produttore, è vicino a zero.

Le note editoriali vi danno il caso perfetto. All'unità cc. 3v-4r `fù` per `fu` lo fanno tutte e quattro le passate, dei due modelli. Un valutatore che sia un'altra copia di uno di quei modelli avrebbe r ≈ 0 proprio lì.

### Due valutatori che servono

Che cosa può avere il valutatore in più? Due possibilità concrete per il vostro livello B.

- **Uno strumento deterministico.** Un programma che confronta diplomatica e interpretativa e verifica le classi che si rigenerano: per esempio che nessuna delle forme elencate fra quelle che si conservano, come `segne`, `mesa`, `doppo`, `monasterio`, `avea`, sia stata cambiata. Le note registrano che questo controllo «è passato quattro volte su quattro» all'unità cc. 3v-4r; uno strumento lo renderebbe automatico. Non intercetta però le decisioni di lettura N7, N8, N9, che un programma non sa prendere.
- **Un modello di un'altra famiglia**, con la sola *Nota al testo* come criterio. Ha attese diverse, quindi alcuni errori indipendenti. Non intercetta le regolarizzazioni che entrambi i modelli condividono.

In entrambi i casi l'editore resta l'ultimo valutatore. Il sistema serve a ridurre e ordinare il suo lavoro.

### Che cosa compra la parallelizzazione

Se un compito richiede k chiamate da t secondi ciascuna, in catena il tempo è circa k · t, in parallelo circa t più il tempo per ricomporre. Ma il **costo in token è lo stesso, o maggiore**: il parallelo compra tempo, non risparmio. E il voto moltiplica il costo per il numero di passate. Le note lo dicono a proposito di K: due passate bastano a distinguere l'unità stabile dall'unità instabile, «senza il costo di dodici output per unità».

### Il rischio nuovo dell'instradamento

Ogni schema porta con sé un modo nuovo di sbagliare. Per l'instradamento è l'**errore di smistamento**: una riga che andava al controllo stretto finisce nel percorso ordinario. Nel laboratorio lo vedrete con le date. Una regola che cerca numeri di tre o quattro cifre trova la riga con `1534`, ma non quella con `13 di Maggio`. Allargando la regola a una cifra sola si prende anche il `13`, ma entrano le righe con gli ordinali abbreviati, `2(ond)o` e `3(z)o`, che date non sono.

È il dilemma di ogni classificatore, fra righe perse e righe di troppo. Con un programma, almeno, l'errore è prevedibile e si corregge riscrivendo una regola. Con un modello come classificatore lo smistamento diventa a sua volta variabile, e andrebbe misurato.

### Nel vostro lavoro: l'instradamento che manca

Il [profilo del testimone](REPO:profili/BCP-2-Qq-A-31.md) contiene un dato che sembra fatto apposta: `fù` compare 15 volte, `fu` una sola, a c. 4r r. 15. E il profilo aggiunge che quella sola eccezione è «esattamente l'errore commesso da tutte e quattro le passate del lotto 1, e che nessuna forma di consenso aveva intercettato».

Un instradamento che mandi ogni riga con un monosillabo accentato, o senza accento dove il testimone di solito lo mette, a un controllo mirato dell'editore sull'immagine, avrebbe messo quella riga davanti ai vostri occhi con un'etichetta: «qui i modelli tendono a regolarizzare». Lo stesso per i confini di carta, dove il profilo distingue tre comportamenti diversi del richiamo. Il classificatore può essere un programma: i marcatori `<richiamo:` e `// (c.` si riconoscono con una regola.

### Verifica

<details><summary>Se il valutatore riconosce un errore con probabilità 0,05 e il produttore lo corregge con probabilità 0,8, quanto sopravvive l'errore dopo tre giri?</summary>

(1 − 0,05 · 0,8) alla terza, cioè 0,96 alla terza, circa 0,88. Iterare non serve quasi a nulla per quella classe di errori.
</details>

<details><summary>Perché la parallelizzazione non fa risparmiare?</summary>

Perché fa lo stesso numero di chiamate, o di più, contemporaneamente: riduce il tempo di attesa, non il costo in token. Il voto, anzi, lo moltiplica.
</details>

<details><summary>Qual è il rischio specifico dell'instradamento?</summary>

L'errore di smistamento: un ingresso classificato male finisce nel percorso sbagliato. Va misurato, e un classificatore a regole lo rende almeno prevedibile e correggibile.
</details>

## Livello 3 · Esperto

### Comporre gli schemi

Gli schemi si annidano. Un sistema realistico per un'unità di A 31 potrebbe essere: una **catena** (A, gate, B, gate), dove il passo A è una **parallelizzazione per voto** (più passate, più modelli), preceduta da un **instradamento** delle righe dopo la prima passata, e dove il passo B è seguito da un **valutatore** deterministico sulle classi rigenerabili. Ogni schema ha il suo punto di guasto, e un buon progetto li dichiara uno per uno.

Formalmente, un workflow composto è un grafo diretto aciclico, salvo il ciclo del valutatore, che va sempre limitato con un numero massimo di giri. La probabilità di successo di un percorso è il prodotto delle probabilità dei nodi solo se i guasti sono indipendenti. I gate servono proprio a spezzare la propagazione: un gate con probabilità g di intercettare un errore del passo precedente riduce la probabilità che l'errore arrivi a valle di un fattore (1 − g).

### Che cosa dice la ricerca

Sulla **catena**: Wu, Terry e Cai, *AI Chains* (CHI 2022), hanno mostrato in studi con utenti che spezzare un compito in passi espliciti migliora sia la qualità sia la possibilità di capire e correggere il sistema. La trasparenza dei passi intermedi è un guadagno in sé.

Sul **voto**: Wang e altri, *Self-Consistency Improves Chain of Thought Reasoning* (2022), hanno mostrato che campionare più ragionamenti e prendere la risposta più frequente migliora l'accuratezza in compiti con risposta univoca, come i problemi aritmetici. Notate la condizione: risposta univoca, e errori che si disperdono su risposte diverse.

Sul **valutatore**: Madaan e altri, *Self-Refine* (2023), hanno ottenuto miglioramenti facendo criticare e correggere a un modello il proprio output. Ma Huang e altri, *Large Language Models Cannot Self-Correct Reasoning Yet* (2023), hanno mostrato che, **senza un segnale esterno**, l'autocorrezione nel ragionamento non migliora e a volte peggiora le risposte. Il segnale esterno, cioè ciò che il valutatore ha in più, è la variabile decisiva. È la versione sperimentale del principio del livello 1.

### Orchestratore: il costo del coordinamento

Lo schema orchestratore e lavoratori ha un costo che gli altri non hanno: le istruzioni ai lavoratori. Ogni sotto-compito va descritto con abbastanza precisione da essere eseguito senza il contesto dell'orchestratore. Se la descrizione è vaga, i lavoratori duplicano lavoro, lasciano buchi o interpretano il compito in modi incompatibili. Lo vediamo nella prossima lezione, perché è il problema centrale dei sotto-agenti.

### Letture del livello 3

- Anthropic, *Building effective agents*, 2024, sezione «Building blocks, workflows, and agents».
- Wu, Terry, Cai, *AI Chains: Transparent and Controllable Human-AI Interaction by Chaining Large Language Model Prompts*, CHI 2022.
- Wang e altri, *Self-Consistency Improves Chain of Thought Reasoning in Language Models*, 2022.
- Madaan e altri, *Self-Refine: Iterative Refinement with Self-Feedback*, 2023; Huang e altri, *Large Language Models Cannot Self-Correct Reasoning Yet*, 2023. Leggeteli insieme.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Anthropic, [*Building effective agents*](https://www.anthropic.com/engineering/building-effective-agents), sezione «Building blocks, workflows, and agents» | 40 min | i cinque schemi e il loro esempio d'uso | per ciascuno schema, qual è l'esempio del testo e quale sarebbe il vostro? |
| 2 | [Note editoriali](REPO:data/trascrizioni/A31_note-editoriali.md), «Confronto dei modelli», livello A cc. 3v-4r | 30 min | dove la maggioranza sbagliava | quale schema avrebbe intercettato quelle righe, e quale no? |
| 3 | [Profilo del testimone](REPO:profili/BCP-2-Qq-A-31.md), «Come si usa» e «Il richiamo di fine carta» | 20 min | le abitudini elencabili in anticipo | quali regole di instradamento se ne ricavano? |
| 4 | Huang e altri, 2023, introduzione e conclusioni | 40 min | perché l'autocorrezione senza segnale esterno non funziona | che cosa sarebbe un segnale esterno per il livello B? |
| 5 | Wang e altri, 2022, sezione sul metodo | 30 min | la condizione della risposta univoca | una riga di diplomatica ha una risposta univoca? |

## Percorsi trasversali che passano da qui

- **Costruire un agente per la trascrizione** (moduli 4 → 7 → 8 → 9): qui si scelgono i mattoni del workflow, e si vede dove un instradamento potrebbe concentrare il lavoro dell'editore.
- **Misurare e fidarsi** (moduli 9 → 10): il voto e il valutatore sono strumenti di misura prima che di produzione; la condizione dell'indipendenza introduce la lezione 9.3 e il modulo 10.

## Laboratorio 9.2 · Smistare le righe di A 31, e un gate che ferma la catena

**Che cosa vi serve**: Python 3 e il file `data/trascrizioni/A31_diplomatica.md` del vostro repository. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Copiate il programma in `instradamento.py` ed eseguitelo passando il percorso del diplomatico: `python3 instradamento.py percorso/A31_diplomatica.md`. Il programma legge soltanto.

```python
# Instradamento (routing) e catena con controllo (gate) sulle righe vere di A 31.
# Uso: python3 instradamento.py percorso/di/A31_diplomatica.md
# Il classificatore è un programma, non un modello: regole esplicite sui marcatori.
import re
import sys
from collections import Counter

testo = open(sys.argv[1], encoding="utf-8").read()
testo = testo.split("## Testo", 1)[1].split("\n", 1)[1]      # solo il testo
testo = testo.replace("**", "").replace("*", "").replace("(frontespizio)", "")

# Una "riga" è ciò che sta fra due barre: "/" cambio di riga, "//" cambio di carta.
righe = [r.strip() for r in re.split(r"/(?!/)|//", testo) if r.strip()]

ACCENTATI = re.compile(r"(?<!\w)(fù|frà|à|ò|dà|hà|sì|nè|fà|stà)(?!\w)")

def classifica(riga):
    """Restituisce il percorso a cui mandare la riga."""
    if "<richiamo:" in riga or re.search(r"\(c\. [0-9]+[rv]\)", riga):
        return "confine di carta"        # -> editore, sempre
    if "[?]" in riga or "[...]" in riga or "‹" in riga:
        return "dubbio o fenomeno materiale"   # -> non delegabile
    if ACCENTATI.search(riga):
        return "monosillabo accentato"   # -> più passate e controllo mirato
    if re.search(r"\((?!c\. )[^)]*\)", riga):
        return "abbreviazione sciolta"   # -> passata ordinaria con verifica N1
    return "ordinaria"                   # -> passata ordinaria

percorsi = Counter()
esempi = {}
for r in righe:
    p = classifica(r)
    percorsi[p] += 1
    esempi.setdefault(p, r)

print(f"righe trovate: {len(righe)}\n")
for p, n in percorsi.most_common():
    print(f"{n:4d}  {p:28s} es.: {esempi[p][:45]}")

# --- Catena con gate -------------------------------------------------------
# Passo B finto: toglie tutte le parentesi tonde, ma "dimentica" di trattare
# il richiamo. Il gate è un controllo in codice fra un passo e il successivo.
def passo_b_finto(diplomatico):
    t = diplomatico.replace("(", "").replace(")", "")
    return t

def gate(diplomatico, interpretativo):
    problemi = []
    if "<richiamo:" in interpretativo:
        problemi.append("richiamo ancora presente")
    carte_a = re.findall(r"c\. ?[0-9]+[rv]", diplomatico)
    carte_b = re.findall(r"c\. ?[0-9]+[rv]", interpretativo)
    if carte_a != carte_b:
        problemi.append(f"marcatori di carta: {len(carte_a)} in A, {len(carte_b)} in B")
    return problemi

campione = "il 3(z)o Vin <richiamo: cenzo> // (c. 2r) cenzo, et il 4(t)o Stefano."
uscita = passo_b_finto(campione)
print("\nuscita del passo B finto:", uscita)
print("gate:", gate(campione, uscita) or "passa")
```

Con il diplomatico validato fino a c. 5r dovete ottenere:

```
righe trovate: 169

 117  ordinaria                    es.: La Vita della
  25  monosillabo accentato        es.: à fondare il Monasterio di S(an) Giou(anni)
  18  confine di carta             es.: (c. 1r) Vita
   9  abbreviazione sciolta        es.: Coruino monaca del detto Mon(aste)rio

uscita del passo B finto: il 3zo Vin <richiamo: cenzo> // c. 2r cenzo, et il 4to Stefano.
gate: ['richiamo ancora presente']
```

Se il file è stato aggiornato con nuove carte, i numeri saranno diversi: è normale. Domanda: perché nessuna riga finisce nel percorso «dubbio o fenomeno materiale»?

<details><summary>Risposta</summary>

Perché il testo validato dal frontespizio a c. 5r non contiene `[?]`, `[...]`, cassature o aggiunte: quei marcatori compaiono solo nella sezione delle convenzioni, che il programma salta. Il percorso esiste lo stesso, perché le carte successive potrebbero averne bisogno: un instradamento si progetta per gli ingressi possibili, non solo per quelli già visti.
</details>

### Passo 2. Un percorso per le date

Le cifre sono letture fissate in validazione (il «1534» di c. 1r, dove la cifra 4 corregge una 9). Aggiungete in `classifica`, subito prima della riga `if ACCENTATI.search(riga):`, questo controllo:

```python
    if re.search(r"[0-9]{3,4}", riga):
        return "cifra o data"            # -> controllo sull'originale
```

Dovete ottenere una riga `1  cifra o data  es.: 1534 suo Padre si chiamò Gio(uan)`, e le abbreviazioni scendono a 8. Domanda: dov'è finita la riga «di Vennerdì alli 13 di Maggio»?

<details><summary>Risposta</summary>

Nel percorso ordinario: `13` ha due cifre e la regola ne chiede almeno tre. È un errore di smistamento, il rischio tipico dell'instradamento.
</details>

### Passo 3. Il dilemma del classificatore

Cambiate `{3,4}` in `{2,4}`: le date diventano 2 (si aggiunge il `13`). Poi provate `{1,4}`: diventano 4, ma le due nuove sono «morì Santamente. il 2(ond)o per nome» e «alla morte. il 3(z)o fù Prete secolare,», cioè ordinali abbreviati. Domanda: quale regola tenete, e perché?

<details><summary>Risposta</summary>

`{2,4}` prende entrambe le date senza falsi positivi su questo tratto. Ma la scelta va motivata e dichiarata, e ricontrollata quando arrivano carte nuove: una data scritta in lettere, o un numero di una cifra, sfuggirebbe di nuovo. Righe perse e righe di troppo si scambiano sempre; l'importante è sapere quante sono.
</details>

### Passo 4. Riparate il passo B e guardate il gate passare

Togliete le aggiunte dei passi 2 e 3. Poi, in `passo_b_finto`, sostituite la riga `t = diplomatico.replace("(", "").replace(")", "")` con queste due:

```python
    t = re.sub(r"(\w+) <richiamo: (\S+)> // \((c\. \w+)\) \2", r"\1\2 / (\3)", diplomatico)
    t = t.replace("(z)", "z").replace("(t)", "t")
```

Dovete ottenere:

```
uscita del passo B finto: il 3zo Vincenzo / (c. 2r), et il 4to Stefano.
gate: passa
```

Domanda: il gate dice «passa». Vuol dire che l'uscita è corretta secondo la *Nota al testo*?

<details><summary>Risposta</summary>

No. Il gate controlla solo due cose: che il richiamo sia sparito e che i marcatori di carta siano gli stessi. Non sa nulla di N1, che vuole gli ordinali abbreviati per esteso, né di N5, che vuole `et` davanti a vocale reso con *ed*. Il vostro interpretativo validato ha infatti «il terzo Vincenzo / (c. 2r), ed il quarto Stefano». Un gate è un controllo necessario, non sufficiente: ferma alcuni errori, non certifica la correttezza.
</details>

### Passo 5. Rompete il passo B

Alla seconda riga del passo 4 aggiungete in fondo `.replace(" / (c. 2r)", "")`, come se il modello avesse perso il marcatore di carta. Dovete ottenere:

```
uscita del passo B finto: il 3zo Vincenzo, et il 4to Stefano.
gate: ['marcatori di carta: 1 in A, 0 in B']
```

Domanda: perché è utile che il gate restituisca un elenco di problemi con un messaggio, e non solo «sì» o «no»?

<details><summary>Risposta</summary>

Perché il messaggio è ciò che si registra e ciò che, in un sistema con un modello, si rimanda al modello per la correzione: un messaggio preciso («marcatori di carta: 1 in A, 0 in B») indica che cosa riparare. È anche l'inizio di uno schema valutatore e ottimizzatore in cui il valutatore è un programma.
</details>

### Passo 6. Progettate un valutatore

Su carta, progettate lo schema valutatore e ottimizzatore per il livello B dell'unità cc. 4v-5r. Indicate che cosa ha il valutatore in più del produttore, quali classi di interventi può intercettare e quali no, e un numero massimo di giri.

<details><summary>Che cosa osservare</summary>

Un valutatore deterministico può controllare l'elenco delle forme che si conservano (`colleggio`, `perficione`, `fratre`, `monasterio`...) e la regola del richiamo che cade con la parola del corpo scritto preceduta dal marcatore di carta. Non può decidere `padri Predicatori` o la virgola di `santo Ignazio, capo e fondatore`, che sono decisioni N8 e N9. Il numero di giri conviene tenerlo basso, uno o due: se il produttore non corregge al primo avviso, il caso va all'editore.
</details>
