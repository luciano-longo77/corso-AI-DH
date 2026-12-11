# Lezione 6.1 · Dai vettori alle parole: logit e probabilità

**Parte**: Modulo 6 · Generare e vedere · lezione 1 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, 45 minuti · laboratorio, un'ora
**Percorsi**: P2, P5

## Dove eravamo rimasti

Nel modulo 4 abbiamo smontato il transformer: i token diventano vettori, l'attenzione fa dialogare i vettori fra loro, strato dopo strato, e alla fine ogni posizione della sequenza ha un vettore che «sa» molte cose del proprio contesto. Nel modulo 5 abbiamo visto come si addestra tutto questo: miliardi di volte lo stesso esercizio, prevedere il token successivo, e correggere i pesi quando la previsione è sbagliata.

Ma c'è un passaggio che abbiamo sempre dato per scontato. Alla fine della pila di strati il modello ha in mano un vettore, una lista di numeri. Voi, sullo schermo, vedete una parola. Che cosa succede in mezzo? È la domanda di questa lezione, e di tutto il modulo. Il modulo si intitola «Generare e vedere» perché segue il testo in uscita (come un vettore diventa una parola scritta) e l'immagine in entrata (come una fotografia di una carta diventa qualcosa che il modello può leggere). Cominciamo dall'uscita.

## Livello 1 · Essenziale

### Il simulatore in cima alla pagina

Guardate il simulatore in cima alla pagina. C'è una riga, «Et così l'anima entra nel primo appartamento», e in un punto il modello deve scegliere fra più candidati. Al punto critico il modello preferisce «e» a «et». Il manoscritto ha la forma latineggiante, il modello propende per quella moderna.

Fermiamoci su questa preferenza. Che cosa vuol dire, esattamente, che il modello «preferisce» una forma? Vuol dire che le ha dato un punteggio più alto. Ma non solo a «e» e a «et»: a *tutte* le parole che conosce. Anche a «anima», anche alla virgola, anche a token che non c'entrano nulla, come pezzi di parole tedesche o cifre. Il modello non sceglie fra due candidati: valuta l'intero vocabolario, ogni volta, per ogni singolo token che scrive. Il simulatore vi mostra solo i candidati migliori, perché gli altri hanno punteggi così bassi che non vale la pena guardarli.

### Una commissione che dà voti a tutti

Immaginate una commissione di concorso un po' stravagante. Deve assegnare un solo posto, ma è obbligata a dare un voto a ogni candidato iscritto all'albo nazionale: centomila persone, anche quelle che non hanno fatto domanda. Il voto può essere qualunque numero, positivo o negativo, grande o piccolo. Alla fine la commissione ha una lunga lista di numeri.

Quei voti grezzi, nel modello, si chiamano **logit** (in inglese *logits*, la parola è la stessa). Un logit non è una probabilità. Può valere 3, o meno 7, o 12. Da solo non vi dice molto: un logit di 3 è alto o basso? Dipende dai voti degli altri. Quello che conta, come vedremo, sono le *differenze* fra i logit.

### Da dove vengono i logit

Torniamo al vettore finale. Il modello ha, per ogni token del vocabolario, un altro vettore della stessa lunghezza, una specie di «ritratto» di quel token. Per calcolare il logit di «e», confronta il vettore finale con il ritratto di «e». Per «et», con il ritratto di «et». E così per tutti.

Il confronto è un'operazione che conoscete dal modulo 3: il **prodotto scalare**. Si moltiplicano i numeri corrispondenti dei due vettori e si sommano i prodotti. Il risultato è alto se i due vettori «puntano nella stessa direzione», basso se puntano in direzioni diverse.

L'insieme di tutti questi ritratti è una grande tabella, una matrice, con una riga per ogni token del vocabolario. Si chiama **matrice di uscita** o, con il termine inglese, *unembedding*, perché fa il cammino inverso dell'embedding: l'embedding trasformava un token in un vettore all'ingresso, l'unembedding trasforma un vettore in punteggi sui token all'uscita. In molti modelli le due tabelle sono addirittura la stessa, usata nei due versi. Anche questa tabella, come tutte le altre, è appresa durante l'addestramento.

### Dai voti alle percentuali: la softmax

I logit sono voti grezzi. Per trasformarli in probabilità, numeri fra zero e uno che sommano a uno, il modello usa una funzione che avete già incontrato nella lezione sull'attenzione: la **softmax**. Fa due cose.

1. Rende ogni voto positivo, elevando il numero e (circa 2,718) al logit. Un logit di 3 diventa circa 20, un logit di 0 diventa 1, un logit di meno 2 diventa circa 0,14.
2. Divide ciascun risultato per la somma di tutti. Così le percentuali sommano a cento.

L'esponenziale ha una proprietà importante: amplifica le differenze. Se «e» ha un logit più alto di «et» di mezzo punto, la sua probabilità non è un po' più alta: è circa 1,65 volte quella di «et», perché e elevato a 0,5 fa circa 1,65. Se la differenza è di due punti, il rapporto è circa 7,4. Se è di cinque, circa 150. Per questo, in un vocabolario di decine di migliaia di token, quasi tutta la probabilità finisce su pochissimi candidati: quelli in testa staccano gli altri in modo esponenziale.

### Vediamolo con i numeri

Nel laboratorio c'è un programma che fa esattamente questo, con un vocabolario di otto token e vettori di quattro numeri, scelti a mano. Ecco che cosa produce.

| token | logit | probabilità |
|---|---|---|
| e | 3,08 | 41,8% |
| et | 2,54 | 24,3% |
| ed | 2,24 | 18,0% |
| & | 1,30 | 7,0% |
| così | 1,28 | 6,9% |
| anima | -0,64 | 1,0% |
| , | -0,98 | 0,7% |
| . | -2,16 | 0,2% |

Leggiamo la tabella insieme. «e» è in testa, con il 42%. «et» segue con il 24%. La differenza fra i loro logit è 0,54, e infatti il rapporto fra le loro probabilità è circa 1,7: è il numero e elevato a 0,54. Notate che «e» non ha la maggioranza assoluta: ha meno della metà della probabilità. Il modello è orientato, non sicuro. E notate che la virgola e il punto hanno probabilità minime ma non nulle. Non sono esclusi: sono soltanto molto improbabili.

Questi numeri sono costruiti per l'esercizio. Il simulatore in cima alla pagina usa i suoi valori, e un modello vero ne avrebbe altri ancora. Ma la forma del fenomeno è la stessa: un favorito che non è sicuro, un secondo che lo insegue, una lunga coda di candidati improbabili.

### Che cosa vuol dire per voi

Qui c'è la prima idea importante del modulo. Quando il modello scrive «e» al posto di «et», non ha «sbagliato» nel senso in cui sbaglia uno studente distratto. Ha prodotto una distribuzione in cui «e» era in testa, e poi, in un modo che vedremo nella prossima lezione, ha scelto. Dietro ogni parola scritta c'è una classifica, e la classifica contiene anche la forma giusta, magari al secondo posto, con il 24%.

È un'informazione che nell'interfaccia di chat non vedete mai. Vedete solo la parola scelta. Ma esiste, e in alcune situazioni si può leggere: ne parliamo al livello 2.

### Verifica

<details><summary>Che differenza c'è fra un logit e una probabilità?</summary>

Il logit è un punteggio grezzo, un numero qualsiasi, positivo o negativo. La probabilità è un numero fra zero e uno; le probabilità di tutti i token sommano a uno. Si passa dall'uno all'altra con la softmax.
</details>

<details><summary>Se «e» ha un logit più alto di «et» di 0,54, quante volte è più probabile?</summary>

Circa 1,7 volte: il rapporto fra le probabilità è e elevato alla differenza dei logit, e e elevato a 0,54 vale circa 1,72.
</details>

<details><summary>Perché il modello calcola un punteggio anche per token del tutto fuori luogo, come la virgola all'inizio di una frase?</summary>

Perché il calcolo è lo stesso per tutti: il vettore finale si confronta con la riga di ogni token nella matrice di uscita. Non c'è un filtro preliminare che scarti i candidati assurdi; ricevono semplicemente punteggi bassi e probabilità minime.
</details>

### Riepilogo in cinque righe

1. Alla fine del transformer c'è un vettore; il modello lo confronta con un «ritratto» di ogni token del vocabolario.
2. I confronti danno i logit, punteggi grezzi per tutti i token, decine di migliaia di numeri.
3. La softmax li trasforma in probabilità che sommano a uno, amplificando le differenze in modo esponenziale.
4. Contano le differenze fra i logit: una differenza d corrisponde a un rapporto di probabilità di e elevato a d.
5. Dietro ogni parola scritta c'è una classifica completa, che contiene anche le alternative scartate.

## Livello 2 · Approfondito

### Spostare tutti i voti non cambia nulla

Una conseguenza della softmax sorprende quasi tutti. Se aggiungete lo stesso numero a tutti i logit, le probabilità non cambiano affatto. Nel laboratorio aggiungiamo 5 a ogni logit: «e» passa da 3,08 a 8,08, la virgola da -0,98 a 4,02, e le probabilità restano 41,8%, 24,3% e così via, identiche.

Perché? Perché aggiungere 5 a ogni logit moltiplica ogni esponenziale per lo stesso fattore, e elevato a 5, e quel fattore si semplifica nella divisione per la somma. È la ragione precisa per cui un logit, preso da solo, non significa niente: il suo «zero» è arbitrario. Significano solo le distanze.

Questo ha anche una conseguenza pratica, che vedrete nel codice. Per calcolare la softmax senza errori numerici si sottrae prima il logit massimo da tutti: i numeri restano piccoli, gli esponenziali non esplodono, e il risultato non cambia.

### Quando il contesto cambia, cambia il vincitore

Nel programma, il vettore finale ha quattro numeri, e per comodità di lettura ho dato un nome a ciascuna dimensione: «qui ci vuole una congiunzione», «grafia latineggiante», «qui ci vuole punteggiatura», «inizio di frase». In un modello vero le dimensioni non hanno nomi così puliti: i significati sono distribuiti su molte dimensioni insieme. Ma il principio è lo stesso.

Nel laboratorio alziamo il valore della seconda dimensione, «grafia latineggiante», da -0,2 a 0,6. È come se il modello avesse letto prima molte forme latineggianti dello stesso scrivente. Il risultato:

| | e | et | ed | & |
|---|---|---|---|---|
| contesto neutro | 41,8% | 24,3% | 18,0% | 7,0% |
| contesto latineggiante | 23,0% | **44,5%** | 13,7% | 11,0% |

«et» passa in testa. Nessuna regola è cambiata, nessun peso del modello è cambiato: è cambiato soltanto il vettore finale, cioè il contesto. Tenete a mente questo risultato, perché tornerà nella lezione 6.6: il contesto sposta le attese del modello, e le sposta in modo graduale, non a scatti.

### Log-probabilità e sorpresa

Spesso, invece della probabilità, si usa il suo logaritmo, la **log-probabilità** (in inglese *log-probability*, abbreviato *logprob*). Per «e» al 41,8% la log-probabilità naturale è -0,87; per la virgola allo 0,7% è -4,93. Sono sempre numeri negativi o zero: zero vuol dire certezza.

Perché il logaritmo? Per due ragioni. La prima: la probabilità di una frase è il prodotto delle probabilità dei suoi token, e i prodotti di tanti numeri piccoli diventano numeri minuscoli, scomodi da maneggiare. I logaritmi trasformano i prodotti in somme. La seconda: il logaritmo, cambiato di segno, ha un significato intuitivo. Si chiama **sorpresa** (*surprisal*) e, se si usa il logaritmo in base 2, si misura in bit. Un token con probabilità 1/2 porta un bit di sorpresa; uno con probabilità 1/4 ne porta due; uno con probabilità 1/1024 ne porta dieci. Nella nostra tabella «e» porta 1,26 bit, la virgola 7,12.

Ricordate il modulo 5? La funzione di perdita del pre-addestramento, l'entropia incrociata, è proprio la sorpresa media del token corretto. Addestrare un modello vuol dire renderlo meno sorpreso dal testo vero.

### Nel vostro lavoro: la classifica che non vedete

Nelle note editoriali di A 31 ci sono casi che ora potete leggere in un modo nuovo. A cc. 3v-4r il manoscritto ha `segne`, forma che l'editore ha fissato sull'originale come medio-dialettale, non errore per *segno*. Gemini ha scritto `segno` in entrambe le passate. Dietro quella scelta c'era una classifica: `segno` in testa, `segne` da qualche parte sotto. Quanto sotto? Al 40%, o allo 0,1%? Dall'interfaccia di chat non lo potete sapere, e la differenza è enorme. Nel primo caso il modello era incerto e ha scelto il favorito; nel secondo era sicuro, e la forma giusta non era quasi in gara.

Le note suggeriscono la seconda ipotesi per un'altra forma: `fù` per `fu`, che il profilo del testimone attesta una sola volta contro quindici `fù`, è stato scritto da tutte e quattro le passate dei due modelli. Le note lo descrivono così: il modello «non è incerto: è sicuro, e completa la forma attesa». In termini di questa lezione: il logit della forma attesa staccava di molto quello della forma scritta.

Alcune API, cioè le interfacce di programmazione con cui un programma interroga il modello, restituiscono le log-probabilità dei token scelti e dei principali concorrenti: quella di OpenAI, per esempio, lo fa con un'opzione dedicata. Nella documentazione dell'API di Anthropic consultata per questo corso un'opzione equivalente non compare. Dove esiste, è uno strumento prezioso per voi: permette di segnalare automaticamente i punti in cui il modello era incerto. Ma attenzione a che cosa *non* segnala: i casi come `fù`, in cui il modello sbaglia con sicurezza. Ci torniamo nella lezione 6.4.

### Verifica

<details><summary>Aggiungo 10 a tutti i logit. Che cosa succede alle probabilità?</summary>

Niente: restano identiche. Contano solo le differenze fra logit, e aggiungere la stessa costante a tutti non cambia le differenze.
</details>

<details><summary>Un token ha log-probabilità -0,1, un altro -3. Quale dei due ha «sorpreso» di più il modello?</summary>

Il secondo. La sorpresa è la log-probabilità cambiata di segno: 3 contro 0,1. Il primo token aveva una probabilità di circa il 90%, il secondo di circa il 5%.
</details>

<details><summary>Perché le log-probabilità non bastano a intercettare un errore come `fù` per `fu`?</summary>

Perché in quel caso il modello assegna alta probabilità alla forma sbagliata: la log-probabilità del token scelto è vicina a zero, e niente lo distingue da un token giusto letto con sicurezza. Le log-probabilità segnalano l'incertezza, non l'errore.
</details>

## Livello 3 · Esperto

### La testa del modello linguistico, in formule

Sia h il vettore finale dell'ultima posizione, di dimensione d (nei modelli grandi descritti pubblicamente, d è dell'ordine delle migliaia). Sia W_U la matrice di uscita, di dimensioni V × d, con V la dimensione del vocabolario. Allora

z = W_U · h

è il vettore dei logit, con V componenti. La probabilità del token i è

pᵢ = exp(zᵢ) / Σⱼ exp(zⱼ)

Prima di W_U di solito c'è un'ultima normalizzazione dello strato (*layer norm*), che riporta h a una scala controllata. In molti modelli W_U coincide con la trasposta della matrice di embedding (*weight tying*, «pesi legati»), una scelta che risparmia parametri e che si è dimostrata efficace (Press e Wolf, 2017).

### L'invarianza e il trucco del massimo

Per ogni costante c, softmax(z + c) = softmax(z), perché exp(zᵢ + c) = exp(c) · exp(zᵢ) e il fattore exp(c) si semplifica. In pratica si calcola softmax(z − max z): tutti gli esponenti sono ≤ 0, nessun esponenziale va in overflow, e il risultato è esatto.

Il rapporto fra due probabilità dipende solo dalla differenza dei logit: pᵢ / pⱼ = exp(zᵢ − zⱼ). È la ragione per cui conviene ragionare per **margini**: il margine fra il primo e il secondo candidato dice quanto è netta una scelta, indipendentemente dal resto del vocabolario.

### Entropia: quanto è incerta una distribuzione

La sorpresa riguarda un singolo token. Per misurare l'incertezza di tutta la distribuzione si usa l'**entropia**:

H = − Σᵢ pᵢ · log₂ pᵢ

È la sorpresa media che ci si aspetta. Vale zero se un token ha probabilità 1; vale log₂ V se tutti i token sono equiprobabili. Nel nostro esempio a otto token l'entropia è 2,14 bit (il massimo possibile sarebbe 3). Nel laboratorio raddoppiamo il vettore h: tutti i logit raddoppiano, le differenze raddoppiano, «e» sale al 63% e l'entropia scende a 1,47 bit. Raddoppiare i logit equivale, lo vedremo nella lezione 6.3, a dimezzare la temperatura.

### Calibrazione

Un modello è **calibrato** se, fra tutti i casi in cui assegna probabilità 0,7, ha ragione circa sette volte su dieci. Kadavath e altri (2022) hanno mostrato che modelli linguistici grandi, pre-addestrati, sono in buona misura calibrati su domande a scelta multipla ben formattate; il rapporto tecnico di GPT-4 (OpenAI, 2023) riporta che il post-addestramento può peggiorare questa calibrazione. Per voi il punto è concettuale: le probabilità del livello 2 sono probabilità *del modello*, non frequenze di correttezza sul vostro testimone. Su una mano del Seicento, con un sistema ortografico che il modello ha visto poco, non c'è nessuna garanzia che il 24% di «et» corrisponda a qualcosa.

### Letture del livello 3

- Ofir Press e Lior Wolf, *Using the Output Embedding to Improve Language Models*, 2017: i pesi legati fra embedding e uscita.
- Saurav Kadavath e altri, *Language Models (Mostly) Know What They Know*, Anthropic, 2022: calibrazione e autovalutazione.
- OpenAI, *GPT-4 Technical Report*, 2023: la figura sulla calibrazione prima e dopo il post-addestramento.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | 3Blue1Brown, *But what is a GPT? Visual intro to transformers* (YouTube, serie *Neural networks*, capitolo 5), la parte finale | 25 min | la matrice di unembedding e la softmax | che cosa rappresenta, nel video, una riga della matrice di uscita? |
| 2 | [Jay Alammar, *The Illustrated GPT-2*](https://jalammar.github.io/illustrated-gpt2/), la sezione sull'uscita del modello | 30 min | il vettore finale moltiplicato per la matrice degli embedding | perché lì la matrice di uscita è la stessa dell'ingresso? |
| 3 | Andrej Karpathy, *Let's build GPT: from scratch, in code, spelled out* (YouTube, 2023), la parte sulla funzione di generazione | 30 min | la riga che calcola i logit e la chiamata a softmax | in quale punto del codice i logit diventano probabilità? |
| 4 | Il programma del laboratorio di questa lezione | 20 min | la colonna dei bit | quale token porta più sorpresa, e perché? |
| 5 | [data/trascrizioni/A31_note-editoriali.md](REPO:data/trascrizioni/A31_note-editoriali.md), sezione «Due meccanismi d'errore distinti» | 15 min | la frase sul modello «sicuro» | come la riformulereste in termini di logit e margini? |

## Percorsi trasversali che passano da qui

- **Dal manoscritto al modello** (moduli 3 → 4 → 6): qui si chiude il cerchio aperto dal tokenizzatore. Il token era entrato come vettore; adesso un vettore torna a essere un token, attraverso la matrice di uscita.
- **La matematica minima** (moduli 1 → 2 → 4 → 6): prodotto scalare e softmax lavorano qui esattamente come nell'attenzione, ma sull'intero vocabolario; logaritmi ed entropia completano il quadro.

## Laboratorio 6.1 · Leggere la classifica nascosta

**Che cosa vi serve**: Python 3, nient'altro. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Copiate il programma in un file `logit.py` ed eseguitelo con `python3 logit.py`.

```python
# Dall'ultimo vettore ai logit, dai logit alle probabilità.
# Vocabolario di otto token e vettori a quattro dimensioni, scelti a mano:
# in un modello vero il vocabolario ha decine di migliaia di voci
# e i vettori migliaia di dimensioni, tutti appresi.
import math

# Le quattro dimensioni, per comodità di lettura (in un modello vero non hanno nome):
# 0 = "qui ci vuole una congiunzione", 1 = "grafia latineggiante",
# 2 = "qui ci vuole punteggiatura",    3 = "inizio di frase"
vocabolario = {            # una riga della matrice di uscita (unembedding) per token
    "e":      [1.0, -0.6,  0.0,  0.8],
    "et":     [1.0,  0.9,  0.0,  0.6],
    "ed":     [0.8, -0.2,  0.0,  0.5],
    "&":      [0.6,  0.7,  0.0,  0.2],
    "così":   [0.1,  0.0,  0.0,  0.9],
    "anima":  [-0.5, 0.0,  0.0,  0.3],
    ",":      [0.0,  0.0,  1.0, -0.4],
    ".":      [-0.3, 0.0,  1.2, -0.8],
}

# Il vettore dell'ultima posizione, uscito dall'ultimo strato del transformer
h = [2.0, -0.2, -0.5, 1.2]

def logit(h):
    return {t: sum(a * b for a, b in zip(riga, h)) for t, riga in vocabolario.items()}

def softmax(z):
    m = max(z.values())
    e = {t: math.exp(v - m) for t, v in z.items()}
    s = sum(e.values())
    return {t: v / s for t, v in e.items()}

z = logit(h)
p = softmax(z)
print(f"{'token':>6} {'logit':>7} {'prob.':>7} {'log-prob':>9} {'bit':>6}")
for t in sorted(p, key=p.get, reverse=True):
    print(f"{t:>6} {z[t]:7.2f} {p[t]:7.3f} {math.log(p[t]):9.2f} {-math.log2(p[t]):6.2f}")
print(f"somma delle probabilità: {sum(p.values()):.3f}")
```

Dovete ottenere esattamente questo:

```
 token   logit   prob.  log-prob    bit
     e    3.08   0.418     -0.87   1.26
    et    2.54   0.243     -1.41   2.04
    ed    2.24   0.180     -1.71   2.47
     &    1.30   0.070     -2.65   3.83
  così    1.28   0.069     -2.67   3.86
 anima   -0.64   0.010     -4.59   6.63
     ,   -0.98   0.007     -4.93   7.12
     .   -2.16   0.002     -6.11   8.82
somma delle probabilità: 1.000
```

Domanda: verificate a mano il logit di «e». Quale prodotto scalare dovete calcolare?

<details><summary>Risposta</summary>

Il prodotto scalare fra la riga di «e» e il vettore h: 1,0 × 2,0 + (−0,6) × (−0,2) + 0,0 × (−0,5) + 0,8 × 1,2 = 2,0 + 0,12 + 0 + 0,96 = 3,08.
</details>

### Passo 2. Spostate tutti i logit

Sostituite la riga `z = logit(h)` con:

```python
z = {t: v + 5 for t, v in logit(h).items()}
```

Eseguite. La colonna dei logit cambia (`e` diventa `8.08`, la virgola `4.02`), ma le colonne delle probabilità, delle log-probabilità e dei bit restano identiche a quelle del passo 1. Domanda: perché il programma sottrae `m`, il massimo, prima dell'esponenziale?

<details><summary>Risposta</summary>

Perché sottrarre una costante non cambia il risultato, e tenere gli esponenti minori o uguali a zero evita che l'esponenziale produca numeri troppo grandi per il calcolatore. Con logit dell'ordine di centinaia, `math.exp` senza sottrazione andrebbe in overflow.
</details>

### Passo 3. Cambiate il contesto

Rimettete `z = logit(h)`. Poi cambiate il secondo numero di `h`, la «grafia latineggiante», da `-0.2` a `0.6`:

```python
h = [2.0, 0.6, -0.5, 1.2]
```

Le prime righe devono diventare:

```
    et    3.26   0.445     -0.81   1.17
     e    2.60   0.230     -1.47   2.12
    ed    2.08   0.137     -1.99   2.87
     &    1.86   0.110     -2.21   3.19
```

Domanda: anche `&` è salito, dal 7% all'11%. Guardando la sua riga nel vocabolario, sapreste dire perché?

<details><summary>Risposta</summary>

La riga di `&` ha 0,7 nella seconda dimensione: il segno tachigrafico è, per il modello giocattolo, una grafia «latineggiante» quasi quanto `et`. Alzare quella dimensione di h favorisce tutti i token che vi hanno un valore positivo, in proporzione al valore.
</details>

### Passo 4. Misurate l'incertezza

Rimettete `h = [2.0, -0.2, -0.5, 1.2]` e aggiungete in fondo al programma:

```python
# Passo 4: quanto è incerto il modello in questo punto?
H = -sum(v * math.log2(v) for v in p.values())
primo, secondo = sorted(p.values(), reverse=True)[:2]
print(f"entropia: {H:.2f} bit · margine fra i primi due: {primo - secondo:.3f}")
```

L'ultima riga deve essere `entropia: 2.14 bit · margine fra i primi due: 0.174`. Domanda: se doveste segnalare all'editore i punti in cui il modello «esitava», usereste l'entropia o il margine?

<details><summary>Risposta</summary>

Il margine è più diretto per la decisione che vi interessa: dice se il secondo candidato era vicino al primo. L'entropia misura l'incertezza su tutta la distribuzione, e può essere alta anche quando i primi due sono lontani ma la coda è lunga. In pratica si usano spesso entrambi; per una trascrizione, dove la domanda è «c'era un'alternativa seria?», il margine è il segnale più leggibile.
</details>

### Passo 5. Raddoppiate la decisione

Sostituite h con il suo doppio:

```python
h = [4.0, -0.4, -1.0, 2.4]
```

Le righe principali e l'ultima riga devono diventare:

```
     e    6.16   0.632     -0.46   0.66
    et    5.08   0.215     -1.54   2.22
    ed    4.48   0.118     -2.14   3.09
...
entropia: 1.47 bit · margine fra i primi due: 0.417
```

Domanda: l'ordine dei candidati è cambiato? Che cosa è cambiato, invece?

<details><summary>Risposta</summary>

L'ordine è identico. Sono raddoppiate tutte le differenze fra logit, e la softmax le ha tradotte in una distribuzione più concentrata: il favorito sale dal 42% al 63%, la coda si svuota, l'entropia scende. È lo stesso effetto di una temperatura più bassa, l'argomento della lezione 6.3.
</details>
