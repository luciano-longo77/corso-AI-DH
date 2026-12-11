# Lezione 6.4 · Perché due passate non coincidono: il non-determinismo

**Parte**: Modulo 6 · Generare e vedere · lezione 4 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, 45 minuti · laboratorio, un'ora
**Percorsi**: P4, P1, P3

## Dove eravamo rimasti

Nelle tre lezioni precedenti abbiamo seguito il percorso completo dell'uscita: il vettore finale diventa logit, i logit diventano probabilità, e dalle probabilità si sceglie un token, con il greedy o con il campionamento, magari regolato da temperatura, top-k e top-p. Abbiamo anche visto che nelle chat la temperatura non si imposta, e che sui modelli Claude più recenti non si imposta nemmeno dall'interfaccia di programmazione.

Ora possiamo affrontare una domanda che chiunque abbia lavorato con questi modelli si è posto: perché la stessa richiesta, con la stessa immagine e lo stesso prompt, produce due testi diversi? E, domanda ancora più importante per voi: che cosa ci dice il fatto che due passate coincidano, o divergano?

## Livello 1 · Essenziale

### Un'esperienza che conoscete

Aprite due chat nuove. Date a entrambe la stessa fotografia di una carta e lo stesso prompt. Le due trascrizioni, quasi sempre, coincidono nella maggior parte delle righe e divergono in alcune. Non in righe a caso: in righe particolari, dove c'è una parola difficile, un'abbreviazione, un'iniziale ambigua.

Le note editoriali di A 31 lo documentano bene. Alla quinta unità, cc. 3v-4r, al livello A, le due passate di Claude divergevano in 16 righe su 36, quelle di Gemini in 9. L'iniziale del toponimo *Riglione* cambiava a ogni passata: il profilo del testimone registra sei varianti, fra cui `Ciglione`, `Giglione`, `Biglione`. Da dove viene questa instabilità?

### Prima fonte: il campionamento

La risposta più semplice la conoscete già. Se il modello campiona, la scelta è casuale per costruzione. Ogni volta che due o più candidati hanno probabilità non trascurabili, due passate possono pescare candidati diversi. Nelle interfacce di chat, che in genere campionano, questa è la fonte principale.

Ma notate dove agisce. Se un candidato ha il 99,9% di probabilità, due estrazioni daranno quasi sempre lo stesso token. Se due candidati hanno il 50% ciascuno, due estrazioni divergeranno una volta su due. **La divergenza si concentra nei punti in cui il modello è incerto.** Le righe in cui le due passate differiscono sono, in prima approssimazione, una mappa dei punti in cui la classifica aveva due o più candidati vicini.

### Seconda fonte: i calcoli non sono esatti

Qui c'è una sorpresa. Anche senza campionamento, anche con il greedy, due passate possono divergere. Perché?

Perché i calcolatori non fanno i conti con i numeri veri, ma con approssimazioni con un numero limitato di cifre, i numeri **in virgola mobile** (*floating point*). E con queste approssimazioni l'ordine delle operazioni conta. Lo potete verificare voi stessi in Python: (0,1 + 0,2) + 0,3 dà 0,6000000000000001, mentre 0,1 + (0,2 + 0,3) dà 0,6. La differenza è nell'ultima cifra, un'inezia.

Un logit è una somma di migliaia di prodotti. I processori grafici (le GPU) che fanno girare i modelli eseguono queste somme in parallelo, spezzandole in blocchi, e l'ordine in cui i blocchi si sommano può cambiare da una richiesta all'altra. Su un servizio che serve molte persone insieme, per esempio, il modo in cui i calcoli vengono organizzati dipende anche da quante altre richieste stanno passando in quel momento. Risultato: lo stesso logit può venire leggermente diverso nell'ultima cifra.

Di solito non importa. Ma se due candidati hanno logit quasi uguali, una differenza nell'ultima cifra basta a scambiarli. E da quel punto, ricordate la lezione 6.2, la sequenza prende un'altra strada, perché ogni token diventa contesto per i successivi.

### Terza fonte: il modello cambia

C'è poi una fonte che non ha niente a che fare con la matematica. Dietro lo stesso nome commerciale, il modello o il sistema che lo circonda può cambiare nel tempo: una nuova versione, una diversa configurazione dei server, istruzioni di sistema diverse nell'interfaccia di chat. Per questo il protocollo chiede di dichiarare modello, versione e data di ogni passata: le note di A 31 registrano, per esempio, che le unità 1-4 sono state eseguite con Opus 4.8 e le unità 5-6 con Opus 5.

### La lezione più importante: stabile non vuol dire giusto

Ora mettete insieme i pezzi. La divergenza nasce dove il modello è incerto. Dove il modello è sicuro, le passate coincidono. Ma il modello può essere sicuro *di una forma sbagliata*.

È esattamente il caso di `fù` per `fu`, che le note di A 31 descrivono così: tutte e quattro le passate dei due modelli hanno scritto `fù`, e «il modello non è incerto: è sicuro, e completa la forma attesa». Nessun confronto fra passate può intercettare questo errore, perché l'errore è proprio ciò su cui le passate concordano.

E all'unità successiva, cc. 4v-5r, è successo il caso limite: le due passate cieche di Claude sono risultate identiche carattere per carattere, 36 righe su 36, e contenevano sei errori ciascuna. Perfetta stabilità, accuratezza non perfetta. Le note ne traggono la conclusione: «la coincidenza fra passate non è un indizio di correttezza».

### Verifica

<details><summary>In quali punti di una pagina è più probabile che due passate divergano?</summary>

Nei punti in cui il modello è incerto, cioè dove due o più candidati hanno probabilità vicine: iniziali ambigue, abbreviazioni, segni sottili. Dove il modello è sicuro, le passate tendono a coincidere.
</details>

<details><summary>Perché anche il greedy, che è deterministico, può dare due risultati diversi?</summary>

Perché i calcoli in virgola mobile dipendono dall'ordine delle operazioni, e l'ordine può cambiare da una richiesta all'altra. Quando due candidati hanno logit quasi uguali, una differenza nell'ultima cifra li scambia.
</details>

<details><summary>Due passate identiche: che cosa potete concluderne sulla correttezza?</summary>

Nulla. Potete concludere soltanto che in quei punti il modello non era incerto, oppure che la stessa scelta è uscita due volte. Un errore prodotto con sicurezza si ripete identico.
</details>

### Riepilogo in cinque righe

1. Due passate divergono per il campionamento, per l'aritmetica in virgola mobile e per i cambiamenti del modello e del sistema.
2. Il campionamento fa divergere le passate dove il modello è incerto.
3. L'aritmetica può scambiare due candidati quasi alla pari anche con il greedy.
4. Le righe divergenti sono una mappa approssimativa dei punti di incertezza.
5. Le righe concordi non sono una garanzia: un errore sicuro si ripete identico.

## Livello 2 · Approfondito

### L'ultima cifra che decide

Nel laboratorio c'è un esperimento che rende visibile la seconda fonte. Il logit di «e» è costruito come somma di sedici contributi, come in un piccolo prodotto scalare; il logit di «et» è fissato a 3,16015. Sommando i sedici contributi in tre ordini diversi si ottiene:

| ordine della somma | logit di «e» | il greedy sceglie |
|---|---|---|
| in avanti | 3,1601500000000002 | e |
| all'indietro | 3,1601499999999993 | et |
| dal più piccolo | 3,16015 | pari |

Tre ordini, tre risultati, tre scelte diverse. In un modello vero i candidati sono quasi mai così perfettamente alla pari, ma i contributi sono migliaia e le cifre usate sono spesso molte meno delle nostre: per risparmiare memoria e tempo, i modelli girano in genere con numeri a 16 bit o meno, che hanno circa tre cifre decimali significative invece di sedici. Le differenze da riordino sono quindi molto più grandi di quelle del nostro esempio.

### Una pagina simulata

Il secondo esperimento del laboratorio simula una pagina di 36 righe, come un'unità di A 31, letta due volte con il campionamento. Le probabilità sono costruite a mano, non misurate: 28 righe chiare, lette giuste nel 99,5% dei casi; 4 righe ambigue, lette giuste nel 45%; 4 righe in cui il modello è sicuro della forma sbagliata, lette giuste nel 5%. Su 2000 pagine simulate, in media:

| | righe |
|---|---|
| divergenti fra K1 e K2 | 2,6 |
| sbagliate nella passata K1 | 6,2 |
| sbagliate in entrambe le passate | 4,8 |

Le divergenze vengono quasi tutte dalle righe ambigue. Gli errori in entrambe le passate vengono soprattutto dalle righe in cui il modello è sicuro e sbaglia: per quelle quattro righe le due passate concordano quasi sempre, e concordano sull'errore.

Due varianti, che farete nel laboratorio, completano il quadro. Se il modello decodifica in modo deterministico (righe chiare e ambigue sempre giuste, le quattro righe «sicure» sempre sbagliate), le divergenze scendono a zero e gli errori restano quattro: è il ritratto dell'unità cc. 4v-5r di Claude. Se invece il modello legge bene proprio quelle quattro righe, gli errori scendono da 6,2 a 2,6 ma le divergenze restano 2,6, identiche. **Lo stesso numero di divergenze può corrispondere ad accuratezze molto diverse.** La divergenza misura l'incertezza, non l'errore.

### Nel vostro lavoro: che cosa misura il loop K

Ora potete leggere con precisione la scelta del protocollo. Il documento dei parametri dice che K «non elimina la variabilità: la rende misurabile», e che il consenso «misura la stabilità del modello, non l'accuratezza della lezione» ([docs/PARAMETRI.md](REPO:docs/PARAMETRI.md)). È esattamente ciò che la simulazione mostra.

E le note di A 31 aggiungono due osservazioni che questa lezione spiega.

La prima: **la stabilità non è una proprietà del modello**. All'unità 5, livello A, Claude divergeva in 16 righe e Gemini in 9; all'unità 6, Claude in 0 e Gemini in 3; al livello B i rapporti cambiavano ancora. Se la divergenza nasce dove i candidati sono quasi alla pari, dipende da quante situazioni di quasi parità contiene *quella* pagina per *quel* modello. Una pagina con molte iniziali incerte produce divergenza; una pagina chiara no. Non c'è una graduatoria fissa.

La seconda: al livello B, sull'unità cc. 3v-4r, le divergenze fra le quattro passate cadevano tutte nei tre punti in cui il prompt non prescriveva nulla. Le note lo riassumono così: «la variabilità al livello B non misura il modello: misura i buchi del prompt». In termini di questa lezione: dove la norma è scritta, il contesto spinge con forza verso una sola soluzione, e i logit non sono vicini; dove la norma tace, due soluzioni restano quasi alla pari, e la divergenza compare. Le righe divergenti, al livello B, sono un ottimo strumento diagnostico per scoprire dove il prompt va completato.

Infine, l'osservazione più importante del primo lotto: due passate dello stesso modello «valgono come una sola osservazione», mentre una fonte con un bias diverso aggiunge molta informazione. Ci torniamo nella lezione 6.6.

### Verifica

<details><summary>Nella simulazione, perché gli errori in entrambe le passate vengono soprattutto dalle righe «sicure e sbagliate»?</summary>

Perché in quelle righe la forma sbagliata ha il 95% di probabilità: due estrazioni la producono entrambe circa nove volte su dieci (0,95 al quadrato). Nelle righe ambigue, invece, le due passate si separano spesso.
</details>

<details><summary>Che cosa dice la variante in cui il modello legge bene le quattro righe difficili?</summary>

Che il numero di divergenze non cambia (2,6) mentre gli errori calano molto. La divergenza dipende dall'incertezza, non dall'accuratezza: le due misure sono indipendenti.
</details>

<details><summary>Perché la divergenza al livello B indica i «buchi del prompt»?</summary>

Perché dove il prompt prescrive una soluzione, il contesto rende quella soluzione nettamente favorita e le passate convergono; dove tace, più soluzioni restano vicine nella classifica e il campionamento, o l'aritmetica, le fa alternare.
</details>

## Livello 3 · Esperto

### Virgola mobile e riduzioni parallele

Un numero in virgola mobile a 32 bit ha 24 bit di mantissa, circa 7 cifre decimali; il formato bfloat16, molto usato per i modelli, ne ha 8, circa 2-3 cifre. L'addizione in virgola mobile è commutativa ma non associativa: (a + b) + c ≠ a + (b + c) in generale, perché ogni somma intermedia è arrotondata. Una riduzione parallela (somma di molti termini su molti processori) produce risultati che dipendono dall'albero delle somme.

Per molto tempo la spiegazione corrente del non-determinismo «a temperatura zero» è stata la concorrenza: operazioni atomiche che finiscono in ordine imprevedibile. Un'analisi del 2025 di Horace He per Thinking Machines Lab (*Defeating Nondeterminism in LLM Inference*) ha sostenuto che, nell'inferenza dei modelli linguistici, la causa principale è un'altra: molti kernel di calcolo non sono **invarianti rispetto al lotto** (*batch-invariant*). Il risultato per una singola richiesta dipende da quante richieste vengono elaborate insieme, e quel numero dipende dal carico del server, che l'utente non controlla. Con kernel resi invarianti al lotto, lo stesso lavoro mostra che il greedy torna a dare risultati identici, a un certo costo di velocità. Nei modelli a miscela di esperti (*mixture of experts*) può aggiungersi un'ulteriore dipendenza dal lotto nel modo in cui i token vengono smistati fra gli esperti.

### Statistica di K = 2

Per un punto in cui il modello ha distribuzione p₁, p₂, … sui candidati, la probabilità che due passate indipendenti coincidano è

P(coincidenza) = Σᵢ pᵢ²

e quella che coincidano sul candidato i è pᵢ². Su una pagina di n righe indipendenti con probabilità di lettura giusta qᵣ, il numero atteso di righe divergenti (nel modello binario giusto/sbagliato del laboratorio) è Σᵣ 2qᵣ(1 − qᵣ), quello di righe sbagliate in entrambe è Σᵣ (1 − qᵣ)². Nel laboratorio questi valori attesi, 2,64 e 4,82, coincidono con le medie simulate.

La funzione 2q(1 − q) è massima per q = 0,5 e nulla per q = 0 e q = 1: la divergenza è cieca agli estremi, e l'estremo q ≈ 0 è proprio quello degli errori sicuri. Due passate concordi aumentano la fiducia in una lettura solo se gli errori delle passate sono indipendenti; per errori sistematici, che dipendono dalla distribuzione e non dal caso, la seconda passata non aggiunge informazione. È la formulazione statistica della frase delle note: due passate coincidenti dello stesso modello valgono come una.

### Che cosa servirebbe davvero

Un segnale migliore della divergenza sarebbe la probabilità stessa, la log-probabilità del token scelto e il margine sul secondo (lezione 6.1), dove l'API la offre. Ma anche questo segnale ha lo stesso punto cieco: un errore sicuro ha log-probabilità alta. L'unico modo di rompere la simmetria è introdurre informazione con un errore *diverso*: un altro modello, un altro contesto, l'occhio dell'editore.

### Letture del livello 3

- Horace He e Thinking Machines Lab, *Defeating Nondeterminism in LLM Inference*, 2025.
- David Goldberg, *What Every Computer Scientist Should Know About Floating-Point Arithmetic*, ACM Computing Surveys, 1991: il testo classico sull'aritmetica in virgola mobile.
- [data/trascrizioni/A31_note-editoriali.md](REPO:data/trascrizioni/A31_note-editoriali.md), sezione «Confronto dei modelli e non-determinismo (V7)».

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | [Documentazione di Python, *Floating-Point Arithmetic: Issues and Limitations*](https://docs.python.org/3/tutorial/floatingpoint.html) | 25 min | l'esempio di 0,1 + 0,1 + 0,1, che non dà esattamente 0,3 | perché 0,1 non si può rappresentare esattamente? |
| 2 | Horace He e Thinking Machines Lab, *Defeating Nondeterminism in LLM Inference*, 2025, la prima metà | 45 min | la distinzione fra concorrenza e invarianza al lotto | perché il carico del server cambia il risultato di una singola richiesta? |
| 3 | [docs/PARAMETRI.md](REPO:docs/PARAMETRI.md), sezione «Ruolo del loop K» | 20 min | il paragrafo «Che cosa ha misurato il lotto 1» | quale risultato rende K «non decisivo»? |
| 4 | [data/trascrizioni/A31_note-editoriali.md](REPO:data/trascrizioni/A31_note-editoriali.md), le sezioni sul livello A delle unità cc. 3v-4r e cc. 4v-5r | 30 min | le due tabelle delle righe divergenti | come spieghereste il passaggio di Claude da 16 a 0 righe divergenti? |
| 5 | Il programma del laboratorio, passi 3 e 4 | 20 min | le due varianti della pagina simulata | quale delle due somiglia di più all'unità cc. 4v-5r? |

## Percorsi trasversali che passano da qui

- **Misurare e fidarsi** (moduli 6 → 10): questa lezione fonda la distinzione fra stabilità e accuratezza, che il modulo 10 riprende per la valutazione e per l'accordo fra lettori.
- **Capire perché il modello regolarizza e allucina** (moduli 1 → 5 → 6 → 12): l'errore sicuro è invisibile a ogni controllo di coerenza; qui se ne vede la ragione statistica.
- **Costruire un agente per la trascrizione** (moduli 6 → 7 → 8 → 9): un agente che ripete una passata per «controllarla» non aggiunge informazione se il suo errore è sistematico; serve una fonte diversa.

## Laboratorio 6.4 · L'ultima cifra e la pagina simulata

**Che cosa vi serve**: Python 3; per il passo 5, l'accesso a un modello in chat. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Copiate il programma in un file `nondeterminismo.py` ed eseguitelo.

```python
# Due fonti di non-determinismo: l'aritmetica e il campionamento.
import random

# 1. In virgola mobile l'ordine delle somme conta.
print("(0.1 + 0.2) + 0.3 =", (0.1 + 0.2) + 0.3)
print("0.1 + (0.2 + 0.3) =", 0.1 + (0.2 + 0.3))

# 2. Un logit è una somma di molti prodotti. Qui sedici contributi per «e»;
#    il logit di «et» è 3.16015. I due candidati sono quasi alla pari.
contributi_e = [0.00269, -0.0519, 0.0559, 0.284, 0.828, 0.628, -0.0008, 0.0068,
                -0.0077, -0.046, 0.998, 0.0491, 0.0387, 0.447, -0.00664, -0.065]
logit_et = 3.16015

def somma(valori):
    s = 0.0
    for v in valori:
        s += v
    return s

ordini = {"in avanti": contributi_e,
          "all'indietro": list(reversed(contributi_e)),
          "dal più piccolo": sorted(contributi_e)}
print()
for nome, valori in ordini.items():
    logit_e = somma(valori)
    vince = "e" if logit_e > logit_et else ("et" if logit_e < logit_et else "pari")
    print(f"somma {nome:<15} logit(e) = {logit_e!r:<20} greedy sceglie: {vince}")

# 3. Una pagina di 36 righe letta due volte (K = 2) con campionamento.
#    Ogni riga ha una probabilità di essere letta giusta, costruita a mano:
#    28 righe chiare, 4 ambigue (lettura giusta al 45%), 4 in cui il modello
#    è sicuro della forma sbagliata (lettura giusta al 5%).
righe = [0.995] * 28 + [0.45] * 4 + [0.05] * 4

def passata(rng):
    return [rng.random() < p for p in righe]       # True = riga letta giusta

rng = random.Random(1)
N = 2000
diverg = errori = silenziosi = 0
for _ in range(N):
    k1, k2 = passata(rng), passata(rng)
    for a, b in zip(k1, k2):
        if a != b:
            diverg += 1
        if not a:
            errori += 1
        if not a and not b:                         # sbagliata in tutte e due le passate
            silenziosi += 1
print(f"\nmedia su {N} pagine simulate:")
print(f"  righe divergenti fra K1 e K2:          {diverg / N:5.1f}")
print(f"  righe sbagliate nella passata K1:      {errori / N:5.1f}")
print(f"  righe sbagliate in entrambe le passate: {silenziosi / N:5.1f}")
```

Dovete ottenere esattamente questo:

```
(0.1 + 0.2) + 0.3 = 0.6000000000000001
0.1 + (0.2 + 0.3) = 0.6

somma in avanti       logit(e) = 3.1601500000000002   greedy sceglie: e
somma all'indietro    logit(e) = 3.1601499999999993   greedy sceglie: et
somma dal più piccolo logit(e) = 3.16015              greedy sceglie: pari

media su 2000 pagine simulate:
  righe divergenti fra K1 e K2:            2.6
  righe sbagliate nella passata K1:        6.2
  righe sbagliate in entrambe le passate:   4.8
```

Domanda: nel caso «pari», che cosa sceglierebbe un greedy vero?

<details><summary>Risposta</summary>

Dipende dall'implementazione: di solito il primo dei candidati in parità nell'ordine del vocabolario. È una regola arbitraria, non un'informazione sul testo. In un modello vero la parità esatta è rarissima; la quasi parità, invece, è comune, ed è lì che l'ordine delle somme decide.
</details>

### Passo 2. I valori attesi

Aggiungete in fondo:

```python
# Passo 2: i valori attesi, senza simulazione
def attesi(righe):
    div = sum(2 * p * (1 - p) for p in righe)      # una giusta e una sbagliata
    err = sum(1 - p for p in righe)
    sil = sum((1 - p) ** 2 for p in righe)
    return div, err, sil
print("attesi: divergenti %.2f · sbagliate in K1 %.2f · sbagliate in entrambe %.2f" % attesi(righe))
```

L'ultima riga deve essere `attesi: divergenti 2.64 · sbagliate in K1 6.14 · sbagliate in entrambe 4.82`. Domanda: quanto contribuiscono le 28 righe chiare al numero atteso di divergenze?

<details><summary>Risposta</summary>

28 × 2 × 0,995 × 0,005, cioè circa 0,28. Le righe ambigue contribuiscono 4 × 2 × 0,45 × 0,55 ≈ 1,98, quelle sicure e sbagliate 4 × 2 × 0,05 × 0,95 = 0,38. Quasi tutta la divergenza viene dalle righe ambigue.
</details>

### Passo 3. Il modello deterministico

Sostituite la riga `righe = ...` con:

```python
righe = [1.0] * 28 + [1.0] * 4 + [0.0] * 4
```

Rieseguite. Le ultime quattro righe devono diventare:

```
  righe divergenti fra K1 e K2:            0.0
  righe sbagliate nella passata K1:        4.0
  righe sbagliate in entrambe le passate:   4.0
attesi: divergenti 0.00 · sbagliate in K1 4.00 · sbagliate in entrambe 4.00
```

Domanda: quale unità di A 31 somiglia a questo quadro?

<details><summary>Risposta</summary>

L'unità cc. 4v-5r al livello A per Claude: zero righe divergenti fra le due passate cieche, e sei errori in ciascuna, in parte condivisi. È il caso che le note chiamano il ramo «deterministico» del loop, in cui l'errore stabile passa in silenzio.
</details>

### Passo 4. Il modello che legge bene

Sostituite ora con:

```python
righe = [0.995] * 28 + [0.45] * 4 + [0.95] * 4
```

Le ultime quattro righe devono diventare:

```
  righe divergenti fra K1 e K2:            2.6
  righe sbagliate nella passata K1:        2.6
  righe sbagliate in entrambe le passate:   1.3
attesi: divergenti 2.64 · sbagliate in K1 2.54 · sbagliate in entrambe 1.22
```

Domanda: confrontate con il passo 1. Se vedeste soltanto il numero di righe divergenti, sapreste distinguere i due modelli?

<details><summary>Risposta</summary>

No: entrambi divergono in 2,6 righe, e il valore atteso è identico, 2,64. Ma il primo sbaglia 6,2 righe a passata, il secondo 2,6. Il numero di divergenze non distingue un modello accurato da uno che sbaglia con sicurezza.
</details>

### Passo 5. Due passate vere

Copiate questo piccolo programma in `confronta.py`:

```python
# Confronta due passate riga per riga e conta le righe divergenti.
# Uso: python3 confronta.py passata1.txt passata2.txt
import sys

with open(sys.argv[1], encoding="utf-8") as f:
    a = f.read().splitlines()
with open(sys.argv[2], encoding="utf-8") as f:
    b = f.read().splitlines()

divergenti = 0
for n, (x, y) in enumerate(zip(a, b), start=1):
    if x != y:
        divergenti += 1
        print(f"riga {n}:\n  K1: {x}\n  K2: {y}")
if len(a) != len(b):
    print(f"attenzione: le passate hanno {len(a)} e {len(b)} righe")
print(f"righe divergenti: {divergenti} su {min(len(a), len(b))}")
```

Provatelo prima su due file costruiti per l'esercizio. In `K1.txt` scrivete le tre righe

```
Et così l'anima entra nel primo appartamento
doue troua molte cose da considerare
et si ferma alquanto
```

e in `K2.txt` le stesse, ma con «E così» nella prima. Eseguendo `python3 confronta.py K1.txt K2.txt` dovete ottenere:

```
riga 1:
  K1: Et così l'anima entra nel primo appartamento
  K2: E così l'anima entra nel primo appartamento
righe divergenti: 1 su 3
```

Poi fate la prova vera. Aprite due chat nuove con lo stesso modello, date a entrambe la stessa immagine di una facciata e lo stesso prompt di trascrizione diplomatica, salvate le due risposte in due file, una riga del manoscritto per riga del file, e confrontatele. Domanda: le righe divergenti contengono le parole che anche voi trovereste difficili? E le righe concordi sono tutte giuste?

<details><summary>Che cosa osservare</summary>

In genere le divergenze cadono su parole che anche un lettore umano esita a leggere: iniziali, abbreviazioni, nomi propri. Le righe concordi vanno controllate comunque sull'immagine: è lì che si nascondono le regolarizzazioni sicure, come `fù` per `fu` in A 31. Se il confronto riga per riga fallisce perché le due passate hanno spezzato le righe in modo diverso, anche questa è un'informazione: il modello non ha riprodotto la mise en page, e il prompt va reso più esplicito.
</details>
