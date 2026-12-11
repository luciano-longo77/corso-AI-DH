# Lezione 6.3 · Le manopole della scelta: temperatura, top-k, top-p

**Parte**: Modulo 6 · Generare e vedere · lezione 3 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, 45 minuti · laboratorio, un'ora
**Percorsi**: P5, P1

## Dove eravamo rimasti

Nella lezione precedente abbiamo visto i due modi fondamentali di scegliere un token: prendere sempre il favorito (greedy) o estrarre a sorte secondo le probabilità (campionamento). Abbiamo visto che il greedy è miope e che il testo di massima probabilità è spesso piatto e ripetitivo; il campionamento è più vario, ma ogni tanto pesca nella coda dei candidati assurdi.

Fra questi due estremi c'è tutto uno spazio di regolazioni. Oggi vediamo le tre più usate: la temperatura, il top-k e il top-p. Sono le manopole che trovate nel simulatore in cima alla pagina e nelle impostazioni di molte interfacce di programmazione. E alla fine della lezione dovreste avere chiara una cosa che sorprende molti: nessuna di queste manopole rende il modello più fedele al manoscritto.

## Livello 1 · Essenziale

### La manopola del simulatore

Tornate al simulatore in cima alla pagina. Al punto critico della riga «Et così l'anima entra nel primo appartamento» il modello preferisce «e» a «et». Provate a muovere la temperatura. Abbassandola, «e» si prende quasi tutto. Alzandola, «et» e gli altri candidati guadagnano terreno. Ma in nessuna posizione della manopola «et» passa in testa.

Questa è già quasi tutta la lezione. Ora vediamo perché.

### Che cosa fa la temperatura

Ricordate la lezione 6.1: i logit sono voti grezzi, e la softmax li trasforma in probabilità amplificando le *differenze*. La temperatura interviene proprio lì. Prima della softmax, ogni logit viene diviso per un numero, la temperatura, che si indica con T.

- Se T è 1, i logit restano come sono. È la distribuzione «naturale» del modello.
- Se T è minore di 1, per esempio 0,5, dividere per 0,5 vuol dire raddoppiare: le differenze fra i logit raddoppiano, e la softmax concentra la probabilità sul favorito. L'avete già visto nell'ultimo passo del laboratorio 6.1: raddoppiare i logit portava «e» dal 42% al 63%.
- Se T è maggiore di 1, le differenze si riducono, e la distribuzione si appiattisce: i candidati si avvicinano fra loro.

Perché si chiama temperatura? Il nome viene dalla fisica statistica, dove la stessa formula descrive come le particelle si distribuiscono fra stati di energia diversa: a bassa temperatura tutte stanno nello stato più basso, ad alta temperatura si spargono dappertutto. L'immagine funziona bene anche qui: un modello «freddo» è rigido e prevedibile, un modello «caldo» è agitato e imprevedibile.

### Temperatura zero

E se T scende fino a zero? Dividere per zero non si può, ma si può guardare che cosa succede quando T diventa piccolissima: le differenze diventano enormi, e il favorito si prende tutta la probabilità. Al limite, temperatura zero vuol dire greedy. Quando un'interfaccia offre «temperatura 0», in pratica sta facendo il greedy.

### La temperatura non cambia la classifica

Ecco il punto che conta di più. Dividere tutti i logit per lo stesso numero positivo non cambia il loro *ordine*. Il primo resta primo, il secondo resta secondo. La temperatura cambia soltanto quanto il primo stacca gli altri.

Ne segue una cosa importante per voi. Abbassare la temperatura non rende il modello più attento, più preciso o più fedele. Lo rende più *coerente con le proprie preferenze*. Se il favorito è la forma moderna, a bassa temperatura il modello scriverà la forma moderna più spesso, non meno. Nel simulatore, abbassare la temperatura fa scomparire «et», cioè proprio la forma del manoscritto.

### Tagliare la coda: top-k

La temperatura agisce su tutta la distribuzione. Gli altri due metodi fanno una cosa diversa: tolgono di mezzo i candidati improbabili, prima di estrarre.

Il **top-k** è il più semplice. Si tengono soltanto i k candidati migliori, si scartano tutti gli altri, e si estrae fra quelli tenuti. Con k = 1 è di nuovo il greedy. Con k = 40, un valore che si è usato spesso, il modello estrae fra i quaranta favoriti.

Pensate a una commissione che, prima del voto finale, fa una rosa ristretta: «passano i primi cinque, gli altri sono fuori». È ragionevole, ma ha un difetto: il numero è fisso. Se il modello è sicurissimo e il favorito ha il 99%, i quattro che passano con lui sono spazzatura. Se il modello è incerto e venti candidati sono tutti plausibili, ne butta via quindici buoni.

### Tagliare la coda: top-p

Il **top-p**, detto anche campionamento a *nucleo* (*nucleus sampling*), corregge questo difetto. Invece di un numero fisso di candidati, si fissa una quota di probabilità, p, per esempio 0,9. Si mettono i candidati in ordine, dal più probabile, e si tengono finché la loro somma non raggiunge il 90%. Gli altri sono fuori.

Il numero di candidati tenuti si adatta da solo all'incertezza. Se il favorito ha il 95%, basta lui: il nucleo ha un solo elemento. Se ci sono dieci candidati intorno al 9% ciascuno, il nucleo li tiene quasi tutti. È la rosa ristretta di una commissione più saggia: «passano i candidati che, insieme, raccolgono il 90% dei consensi».

### Il dettaglio che sfugge: la ridistribuzione

Quando top-k o top-p tagliano dei candidati, la probabilità dei candidati tagliati non sparisce: viene *ridistribuita* sui sopravvissuti, in modo che la somma torni a 100%. Quindi i sopravvissuti salgono.

Nel nostro esempio, con top-k = 2 restano soltanto «e» ed «et», e «et» passa dal 27% al 35%. Paradossalmente, il filtro ha *aumentato* le probabilità della forma del manoscritto. Ma non perché sia diventato più fedele: perché ha eliminato «ed» e «&», che le facevano concorrenza. Se il manoscritto avesse avuto «&», lo stesso filtro l'avrebbe eliminato del tutto.

### Verifica

<details><summary>La temperatura può far passare in testa un candidato che non era il favorito?</summary>

No. Dividere tutti i logit per lo stesso numero positivo non cambia il loro ordine. La temperatura cambia solo quanto il favorito stacca gli altri.
</details>

<details><summary>Che differenza c'è fra top-k e top-p?</summary>

Il top-k tiene un numero fisso di candidati, i k migliori. Il top-p tiene i migliori finché la loro probabilità complessiva non raggiunge la soglia p: il numero di candidati si adatta all'incertezza del modello.
</details>

<details><summary>Perché abbassare la temperatura può peggiorare una trascrizione?</summary>

Perché concentra la probabilità sul favorito. Se il favorito è la forma regolarizzata, a bassa temperatura il modello la sceglierà più spesso, e la forma del manoscritto, che era seconda, uscirà più di rado.
</details>

### Riepilogo in cinque righe

1. La temperatura divide i logit prima della softmax: sotto 1 concentra, sopra 1 appiattisce, a zero diventa greedy.
2. La temperatura non cambia l'ordine dei candidati, solo la distanza fra loro.
3. Top-k tiene i k candidati migliori; top-p tiene i migliori fino a una quota di probabilità.
4. La probabilità tolta ai candidati scartati è ridistribuita sui sopravvissuti.
5. Nessuna di queste manopole rende il modello più fedele: cambiano quanto spesso esce il favorito.

## Livello 2 · Approfondito

### I numeri del laboratorio

Il programma del laboratorio usa quattro candidati per la prima parola della riga, con logit costruiti per l'esercizio: «e» 2,9; «et» 2,3; «ed» 1,8; «&» 1,0. Calcola le probabilità con varie impostazioni, poi estrae mille volte e conta quante volte esce «et».

| impostazione | e | et | ed | & | «et» su 1000 estrazioni |
|---|---|---|---|---|---|
| T = 0,3 | 0,86 | 0,12 | 0,02 | 0,00 | 122 |
| T = 0,7 | 0,59 | 0,25 | 0,12 | 0,04 | 265 |
| T = 1 | 0,49 | 0,27 | 0,16 | 0,07 | 265 |
| T = 1,5 | 0,41 | 0,28 | 0,20 | 0,12 | 288 |
| T = 1, top-k = 2 | 0,65 | 0,35 | | | 329 |
| T = 1, top-p = 0,8 | 0,53 | 0,29 | 0,18 | | 311 |

Facciamo il calcolo a mano per due candidati soli, per vedere la regola. La differenza fra i logit di «e» ed «et» è 0,6. A T = 1 il rapporto fra le loro probabilità è e elevato a 0,6, circa 1,8. A T = 0,3 la differenza diventa 0,6 / 0,3 = 2, e il rapporto e elevato a 2, circa 7,4. A T = 2 la differenza diventa 0,3, e il rapporto circa 1,35. La temperatura agisce sull'esponente.

### Il caso pesa più di quanto si pensi

Guardate l'ultima colonna. A T = 0,7 e a T = 1 «et» è uscito lo stesso numero di volte, 265, benché la probabilità sia passata da 0,25 a 0,27. Su mille estrazioni, una differenza di due punti percentuali è dello stesso ordine delle oscillazioni del caso. Nel laboratorio cambiate il seme del generatore e vedrete i numeri spostarsi di qualche decina: con il seme 2026, per esempio, a T = 1 «et» esce 240 volte.

Se mille estrazioni non bastano a distinguere 25% da 27%, pensate a che cosa possono dire due passate. È la ragione per cui il loop K del protocollo non può servire a *stimare* le probabilità del modello: serve a far emergere le divergenze.

### Più calda non vuol dire più favorevole al secondo

Un'ultima sorpresa. Se calcoliamo la probabilità esatta di «et» al variare della temperatura, senza estrazioni, otteniamo:

| T | 0,05 | 0,1 | 0,3 | 0,5 | 1 | 2 | 5 | 100 |
|---|---|---|---|---|---|---|---|---|
| p(et) | 0,000 | 0,002 | 0,116 | 0,210 | 0,270 | 0,274 | 0,263 | 0,251 |

La probabilità di «et» sale fino a circa T = 2 e poi *scende*. Perché? Perché a temperatura altissima la distribuzione diventa uniforme, un quarto per ciascuno dei quattro candidati, e «et» converge al 25%, come «&». Alzare la temperatura non favorisce il secondo: favorisce *tutti* a spese del primo, anche i candidati assurdi. In un vocabolario vero, con decine di migliaia di token, una temperatura alta riempie il testo di parole a caso molto prima di rendere frequente la forma che vi interessa.

### Nel vostro lavoro: le manopole che non ci sono

Qui c'è un fatto pratico che conviene conoscere bene. Il protocollo prescrive una «decodifica a bassa/nulla temperatura» dove l'interfaccia o l'API lo consente, e il documento dei parametri osserva che «in interfaccia chat la temperatura di decodifica spesso non è impostabile» ([docs/PARAMETRI.md](REPO:docs/PARAMETRI.md)). È così: nelle app di chat di Claude e di Gemini non c'è una manopola della temperatura.

Ma c'è di più. Secondo la documentazione dell'API di Anthropic consultata a dicembre 2026, i modelli Claude dalla versione 4.7 in poi rifiutano con un errore le richieste che impostano `temperature`, `top_p` o `top_k` a valori diversi da quelli predefiniti; e con la versione dell'API datata 2026-10-21 queste tre impostazioni sono rifiutate su tutti i modelli. I modelli usati per A 31 (Opus 4.8 e Opus 5) ricadono in questo caso: anche passando dall'interfaccia di programmazione, la temperatura non si potrebbe abbassare. Altri fornitori, almeno finora, offrono ancora queste impostazioni; ma la tendenza è chiara, e conviene progettare il lavoro senza contarci.

Che cosa ne segue per voi? Due cose. La prima: il loop K non è un ripiego in attesa della temperatura zero, è lo strumento principale. La seconda, ed è la lezione di fondo: anche se la temperatura si potesse abbassare, non risolverebbe il problema che vi interessa di più. A temperatura zero `fù` per `fu` uscirebbe *sempre*, perché era il favorito. Il problema non sta nella manopola, sta nella classifica.

### Verifica

<details><summary>A T = 0,3 la differenza di logit fra «e» ed «et» è 0,6. Di quanto è più probabile «e»?</summary>

La differenza effettiva diventa 0,6 / 0,3 = 2, quindi il rapporto è e elevato a 2, circa 7,4. Nel programma, 0,86 contro 0,12.
</details>

<details><summary>Perché a temperatura altissima «et» scende al 25%?</summary>

Perché tutte le differenze fra logit tendono a zero e la distribuzione diventa uniforme sui quattro candidati: ciascuno riceve un quarto.
</details>

<details><summary>Se poteste impostare temperatura zero nelle passate su A 31, la regolarizzazione di `fù` per `fu` diminuirebbe?</summary>

No. Con temperatura zero il modello sceglie sempre il favorito, e nelle quattro passate il favorito era `fù`. L'errore diventerebbe perfettamente stabile.
</details>

## Livello 3 · Esperto

### La formula e i due limiti

Con logit z₁ … z_V e temperatura T > 0:

pᵢ(T) = exp(zᵢ / T) / Σⱼ exp(zⱼ / T)

Il rapporto fra due probabilità è pᵢ / pⱼ = exp((zᵢ − zⱼ) / T). Per T → 0, se il massimo è unico, pᵢ → 1 per il token di logit massimo e 0 per gli altri: è il greedy. Per T → ∞, pᵢ → 1/V: la distribuzione uniforme. L'entropia della distribuzione cresce con T in modo monotono (salvo il caso degenere di logit tutti uguali), mentre la probabilità di un singolo candidato non favorito, come abbiamo visto, non è monotona: sale e poi scende verso 1/V.

La temperatura è la stessa che compare, come iperparametro, nella distillazione (Hinton e altri, 2015) e, in forma implicita, nel fattore √d_k dell'attenzione: dividere i punteggi per una costante è sempre una regolazione della «nettezza» della softmax.

### I filtri, in formule

Siano p₍₁₎ ≥ p₍₂₎ ≥ … le probabilità ordinate.

- **Top-k** (Fan, Lewis, Dauphin, 2018): si tiene l'insieme dei primi k, poi si rinormalizza.
- **Top-p** (Holtzman e altri, 2019): si tiene il più piccolo insieme iniziale S tale che Σ_{i∈S} p₍ᵢ₎ ≥ p, poi si rinormalizza. Nel laboratorio, con p = 0,5, il nucleo contiene «e» ed «et», perché «e» da solo ha 0,492, appena sotto la soglia; con p = 0,49 il nucleo contiene soltanto «e». Una differenza di un centesimo nella soglia cambia la natura della decodifica.
- **Min-p** (Nguyen e altri, 2024): si tengono i token con probabilità almeno pari a una frazione fissa di quella del favorito, pᵢ ≥ s · p₍₁₎. La soglia è relativa: quando il modello è sicuro taglia molto, quando è incerto taglia poco.

In molte implementazioni la temperatura si applica ai logit e i filtri dopo, sulla distribuzione risultante; l'ordine conta, perché la temperatura cambia la composizione del nucleo. Esistono anche penalità di ripetizione, che abbassano i logit dei token già presenti nel testo (Keskar e altri, 2019): per una trascrizione sono controproducenti, perché un manoscritto ripete legittimamente le stesse forme.

### Che cosa nessun filtro può fare

Tutti questi metodi sono funzioni della distribuzione p. Nessuno aggiunge informazione: possono solo rimodellare la massa di probabilità che il modello ha già assegnato. Se la forma del testimone ha probabilità ε piccola, nessuna temperatura la porta in testa, e un filtro aggressivo la elimina. In termini più astratti: la decodifica può scegliere bene fra ciò che il modello considera plausibile, non correggere ciò che il modello considera plausibile. Per cambiare la classifica bisogna cambiare il contesto (il prompt, il profilo del testimone, l'immagine) o il modello.

### Letture del livello 3

- Angela Fan, Mike Lewis, Yann Dauphin, *Hierarchical Neural Story Generation*, ACL 2018: dove nasce il top-k sampling.
- Ari Holtzman e altri, *The Curious Case of Neural Text Degeneration*, 2019: sezione 3 sul campionamento a nucleo.
- Minh Nguyen e altri, *Turning Up the Heat: Min-p Sampling for Creative and Coherent LLM Outputs*, 2024.
- Nitish Shirish Keskar e altri, *CTRL: A Conditional Transformer Language Model for Controllable Generation*, 2019: la penalità di ripetizione.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Il simulatore in cima alla pagina | 15 min | il punto in cui «et» quasi scompare abbassando la temperatura | a quale temperatura «et» scende sotto il 5%? |
| 2 | [Patrick von Platen, *How to generate text*](https://huggingface.co/blog/how-to-generate), sezioni «Sampling», «Top-K Sampling», «Top-p (nucleus) sampling» | 40 min | le due figure che mostrano dove top-k taglia male | in quale delle due figure top-k tiene troppi candidati, e in quale troppo pochi? |
| 3 | 3Blue1Brown, *But what is a GPT?* (YouTube, serie *Neural networks*, capitolo 5), la parte sulla temperatura | 15 min | l'esempio con temperature diverse | il video dice che la temperatura cambia l'ordine dei candidati? |
| 4 | Holtzman e altri, 2019, sezione 3 | 40 min | la definizione formale del nucleo | che cosa propongono contro il difetto del top-k? |
| 5 | [docs/PARAMETRI.md](REPO:docs/PARAMETRI.md), «Ruolo del loop K», e [protocollo/Protocollo_v1.2.md](REPO:protocollo/Protocollo_v1.2.md), «Controllo del non-determinismo (loop)» | 20 min | la frase sulla temperatura non impostabile | che cosa cambierebbe nel protocollo se la temperatura zero fosse disponibile? |

## Percorsi trasversali che passano da qui

- **La matematica minima** (moduli 1 → 2 → 4 → 6): la softmax con temperatura è la stessa funzione dell'attenzione, con un parametro in più; qui si vede come un solo divisore cambia la forma di una distribuzione.
- **Capire perché il modello regolarizza e allucina** (moduli 1 → 5 → 6 → 12): la temperatura non cambia la classifica; abbassarla rende più frequente il favorito, che sulle forme rare è la forma regolarizzata.

## Laboratorio 6.3 · Girare le manopole

**Che cosa vi serve**: Python 3, nient'altro. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Copiate il programma in un file `campionamento.py` ed eseguitelo.

```python
# Temperatura, top-k e top-p su quattro candidati per la prima parola della riga
# «Et così l'anima entra nel primo appartamento».
# I logit sono costruiti per l'esercizio: il modello preferisce «e» a «et».
import math, random

logit = {"e": 2.9, "et": 2.3, "ed": 1.8, "&": 1.0}

def softmax(z, T=1.0):
    m = max(v / T for v in z.values())        # sottrarre il massimo evita overflow
    e = {k: math.exp(v / T - m) for k, v in z.items()}
    s = sum(e.values())
    return {k: v / s for k, v in e.items()}

def filtra(p, top_k=None, top_p=None):
    ordinati = sorted(p.items(), key=lambda kv: -kv[1])
    if top_k:
        ordinati = ordinati[:top_k]
    if top_p:
        tenuti, cum = [], 0.0
        for k, v in ordinati:
            tenuti.append((k, v)); cum += v
            if cum >= top_p:
                break
        ordinati = tenuti
    s = sum(v for _, v in ordinati)
    return {k: v / s for k, v in ordinati}   # rinormalizza: la somma torna 1

def campiona(p, rng):
    r, cum = rng.random(), 0.0
    for k, v in p.items():
        cum += v
        if r < cum:
            return k
    return k

prove = [(0.3, None, None), (0.7, None, None), (1.0, None, None), (1.5, None, None),
         (1.0, 2, None), (1.0, None, 0.8)]
rng = random.Random(42)
for T, k, tp in prove:
    p = filtra(softmax(logit, T), k, tp)
    conta = {t: 0 for t in logit}
    for _ in range(1000):
        conta[campiona(p, rng)] += 1
    probs = "  ".join(f"{t}:{v:.2f}" for t, v in p.items())
    print(f"T={T:<4} top_k={str(k):<4} top_p={str(tp):<4} | {probs:<34}| 'et' {conta['et']:4d} su 1000")
```

Dovete ottenere esattamente questo:

```
T=0.3  top_k=None top_p=None | e:0.86  et:0.12  ed:0.02  &:0.00  | 'et'  122 su 1000
T=0.7  top_k=None top_p=None | e:0.59  et:0.25  ed:0.12  &:0.04  | 'et'  265 su 1000
T=1.0  top_k=None top_p=None | e:0.49  et:0.27  ed:0.16  &:0.07  | 'et'  265 su 1000
T=1.5  top_k=None top_p=None | e:0.41  et:0.28  ed:0.20  &:0.12  | 'et'  288 su 1000
T=1.0  top_k=2    top_p=None | e:0.65  et:0.35                   | 'et'  329 su 1000
T=1.0  top_k=None top_p=0.8  | e:0.53  et:0.29  ed:0.18          | 'et'  311 su 1000
```

Domanda: nella riga a T = 0,3 «&» risulta `0.00`. È davvero zero?

<details><summary>Risposta</summary>

No. È una probabilità molto piccola arrotondata a due decimali: la differenza fra i logit di «e» e «&» è 1,9, che a T = 0,3 diventa circa 6,3, e e elevato a meno 6,3 è circa due millesimi rispetto al favorito. La softmax non dà mai zero esatto; lo danno solo i filtri.
</details>

### Passo 2. Cambiate il seme

Sostituite `random.Random(42)` con `random.Random(2026)` e rieseguite. Le probabilità restano identiche; cambiano i conteggi. Dovete ottenere, nell'ultima colonna, `114`, `241`, `240`, `266`, `340`, `267`. Domanda: con questo seme, quale riga ha cambiato di più rispetto al passo 1?

<details><summary>Risposta</summary>

La riga con top-p = 0,8: da 311 a 267, 44 estrazioni in meno, con la stessa probabilità di 0,29. È un promemoria concreto: un conteggio su mille estrazioni oscilla di qualche decina, e due passate non dicono quasi nulla sulla probabilità.
</details>

### Passo 3. La curva della temperatura

Rimettete il seme 42 e aggiungete in fondo:

```python
print("\nprobabilità esatta di 'et' al variare della temperatura")
for T in [0.05, 0.1, 0.3, 0.5, 1.0, 2.0, 5.0, 100.0]:
    print(f"  T={T:<6} p(et) = {softmax(logit, T)['et']:.3f}")
```

Dovete ottenere:

```
probabilità esatta di 'et' al variare della temperatura
  T=0.05   p(et) = 0.000
  T=0.1    p(et) = 0.002
  T=0.3    p(et) = 0.116
  T=0.5    p(et) = 0.210
  T=1.0    p(et) = 0.270
  T=2.0    p(et) = 0.274
  T=5.0    p(et) = 0.263
  T=100.0  p(et) = 0.251
```

Domanda: a quale valore tende p(et) se la temperatura cresce ancora? E quello di «e»?

<details><summary>Risposta</summary>

Entrambi tendono a 0,25: con quattro candidati la distribuzione diventa uniforme. «e» scende dal suo 49% verso il 25%, «et» sale fino a circa T = 2 e poi ridiscende verso il 25%.
</details>

### Passo 4. Dove taglia top-p

Aggiungete:

```python
# Passo 4: dove taglia top-p
for soglia in (0.49, 0.50):
    p = filtra(softmax(logit, 1.0), top_p=soglia)
    print(f"top_p={soglia}: " + "  ".join(f"{t}:{v:.2f}" for t, v in p.items()))
```

Dovete ottenere:

```
top_p=0.49: e:1.00
top_p=0.5: e:0.65  et:0.35
```

Domanda: spiegate perché un centesimo di differenza nella soglia trasforma il campionamento in greedy.

<details><summary>Risposta</summary>

A T = 1 «e» ha probabilità 0,492. Con soglia 0,49 il favorito da solo la supera, il nucleo contiene solo lui, e il campionamento diventa una scelta obbligata. Con soglia 0,50 il favorito non basta, entra anche «et», e la sua probabilità rinormalizzata sale a 0,35.
</details>

### Passo 5. Una soglia relativa: min-p

Aggiungete:

```python
# Passo 5: min-p, una soglia relativa al favorito
def min_p(p, soglia):
    massimo = max(p.values())
    tenuti = {k: v for k, v in p.items() if v >= soglia * massimo}
    s = sum(tenuti.values())
    return {k: v / s for k, v in tenuti.items()}

for T in (1.0, 3.0):
    a = min_p(softmax(logit, T), 0.3)
    b = filtra(softmax(logit, T), top_p=0.8)
    print(f"T={T}  min_p=0.3: " + "  ".join(f"{t}:{v:.2f}" for t, v in a.items())
          + "   |  top_p=0.8: " + "  ".join(f"{t}:{v:.2f}" for t, v in b.items()))
```

Dovete ottenere:

```
T=1.0  min_p=0.3: e:0.53  et:0.29  ed:0.18   |  top_p=0.8: e:0.53  et:0.29  ed:0.18
T=3.0  min_p=0.3: e:0.33  et:0.27  ed:0.23  &:0.17   |  top_p=0.8: e:0.40  et:0.33  ed:0.28
```

Domanda: a T = 3 min-p tiene anche «&», top-p no. Quale dei due vi sembra più adatto a una trascrizione, se il manoscritto avesse proprio il segno «&»?

<details><summary>Risposta</summary>

Nessuno dei due è «adatto» nel senso di fedele: entrambi estraggono a caso, e «&» esce al massimo il 17% delle volte. Min-p tiene «&» perché a temperatura alta la distribuzione è piatta e «&» supera il 30% della probabilità del favorito. Ma la domanda serve a ricordare il punto della lezione: un filtro decide quali candidati restano in gara, non quale sia giusto. La forma del manoscritto entra o esce per ragioni che non hanno nulla a che fare con il manoscritto.
</details>
