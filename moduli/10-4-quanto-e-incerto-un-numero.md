# Lezione 10.4 · Quanto è incerto un numero

**Parte**: Modulo 10 · Valutare modelli e agenti · lezione 4 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, 45 minuti · laboratorio, un'ora
**Percorsi**: P4, P5

## Dove eravamo rimasti

Abbiamo un riferimento, la diplomatica validata. Abbiamo una metrica, il CER con la tassonomia degli errori e la densità di intervento. E nella lezione precedente abbiamo capito che ripetere una passata misura la stabilità, non l'accuratezza.

Resta una domanda che avete probabilmente già sentito affiorare. All'unità cc. 3v-4r, la prima passata di Claude ha sbagliato 13 righe, quella di Gemini 11. Possiamo dire che Gemini è più accurato? Oppure: Claude ha diviso 16 righe fra le sue due passate, Gemini 9. Possiamo dire che Gemini è più stabile?

Sono numeri veri, contati con cura. Ma un numero misurato su trentasei righe porta con sé un'incertezza, e oggi impariamo a vederla. È il quarto ingrediente della valutazione: senza, ogni confronto fra modelli rischia di essere un confronto fra due lanci di dadi.

## Livello 1 · Essenziale

### I sondaggi elettorali

Partiamo da qualcosa che conoscete. Prima delle elezioni i giornali pubblicano sondaggi: «il partito A è al 24%, il partito B al 22%». E in fondo, in piccolo, c'è scritto: «margine d'errore ±3%». Che cosa vuol dire?

Vuol dire che il sondaggista non ha chiesto a tutti gli elettori, ma a un campione, magari mille persone. Se avesse chiesto ad altre mille, scelte allo stesso modo, avrebbe trovato un numero un po' diverso: 23%, 26%, 22%. Il margine d'errore dice quanto, all'incirca, quei numeri possono oscillare da un campione all'altro. E allora, con un margine di tre punti, A al 24% e B al 22% sono di fatto alla pari. Chi titola «A supera B» sta leggendo nel rumore.

Ora sostituite gli elettori con le righe. Le 36 righe di cc. 3v-4r sono un campione di tutte le righe che un modello potrebbe trascrivere in A 31. Un'altra unità di 36 righe, con difficoltà simili, darebbe numeri diversi. Quanto diversi? Questa è la domanda.

### Un esempio costruito

Prendiamo un caso semplice, costruito per l'esercizio ma con l'ordine di grandezza del vostro pilota: un modello trascrive 36 righe e ne azzecca 24. Accuratezza: 24 su 36, cioè 0,667, due righe su tre.

Ma quanto ci possiamo fidare di quel «due su tre»? Se il modello avesse trascritto un'altra unità, avremmo visto 22 righe giuste? 27? 19?

### Il bootstrap: rifare l'esperimento con quello che avete

Il modo più intuitivo per rispondere si chiama **bootstrap** (dall'immagine del barone di Münchhausen che si solleva tirandosi per i lacci degli stivali). L'idea è questa.

Non possiamo trascrivere altre mille unità. Ma abbiamo 36 righe, ciascuna segnata come giusta o sbagliata. Mettiamole in un'urna. Ora estraiamo una riga, annotiamo se è giusta, e **la rimettiamo nell'urna**. Ripetiamo 36 volte. Otteniamo una nuova «unità immaginaria» di 36 righe, in cui alcune righe originali compaiono due o tre volte e altre mai. Contiamo le giuste. Poi rifacciamo tutto da capo, cinquemila volte.

Otteniamo cinquemila accuratezze. Le ordiniamo dalla più bassa alla più alta, e scartiamo il 2,5% più basso e il 2,5% più alto. Quello che resta è l'**intervallo di confidenza al 95%**: la fascia in cui, con buona probabilità, cade la vera accuratezza del modello.

Il programma del laboratorio lo fa in un istante. Risultato per 24 righe giuste su 36:

> accuratezza 0,667, intervallo al 95%: 0,500 - 0,806

Leggetelo con calma. «Il modello è giusto due volte su tre» vuol dire, onestamente, «è giusto in una quota che sta fra la metà e quattro volte su cinque». È una fascia larghissima. Due modelli con 24 e 26 righe giuste su 36 sono, su questa base, indistinguibili.

### Più righe, meno incertezza, ma lentamente

Come si restringe la fascia? Aumentando le righe. Il programma ripete il calcolo con le stesse proporzioni su campioni più grandi:

| righe | intervallo al 95% | ampiezza |
|---|---|---|
| 36 | 0,500 - 0,806 | 31 punti |
| 108 | 0,574 - 0,750 | 18 punti |
| 360 | 0,617 - 0,717 | 10 punti |

Guardate la regola nascosta: triplicando le righe l'ampiezza non si divide per tre, ma per meno di due. Decuplicandole si divide per tre. In generale l'incertezza scende come **uno diviso la radice quadrata** del numero di righe. Per dimezzarla servono quattro volte le righe; per dividerla per dieci, cento volte. È una legge dura, ed è il motivo per cui le valutazioni affidabili costano.

Per il vostro pilota vuol dire: per distinguere due modelli che differiscono di pochi punti percentuali servono centinaia di righe, cioè molte unità. Una sola unità dà indizi, non graduatorie.

### Le stesse righe per due modelli

C'è però un modo intelligente di usare meglio i dati che avete. Claude e Gemini hanno trascritto **le stesse righe**. Molte righe le sbagliano entrambi (le righe difficili), molte le azzeccano entrambi (le facili). Quelle righe non dicono niente su chi dei due è migliore. L'informazione sta tutta nelle righe in cui **uno ha ragione e l'altro torto**.

Nell'esempio costruito del laboratorio, il modello A sbaglia 13 righe e il modello B 11. Ma guardando riga per riga: in 8 righe sbagliano entrambi, in 20 sono giusti entrambi. Restano 8 righe discordanti: 3 in cui ha ragione solo A, 5 in cui ha ragione solo B.

Ora la domanda diventa semplicissima: se i due modelli fossero equivalenti, quanto sarebbe strano uno squilibrio di 5 a 3? È come lanciare una moneta otto volte e ottenere cinque teste. Per niente strano. Il programma calcola la probabilità di uno squilibrio almeno così forte per puro caso: 0,73. Quasi tre volte su quattro.

Questo modo di confrontare si chiama **confronto appaiato**, perché accoppia le osservazioni riga per riga. È quasi sempre più potente del confronto fra i due totali, perché toglie di mezzo tutta la variabilità dovuta alla difficoltà delle righe.

### Verifica

<details><summary>Che cosa fa il bootstrap, in una frase?</summary>

Ricampiona con reinserimento le osservazioni che avete, migliaia di volte, ricalcola ogni volta la misura, e guarda quanto i risultati si disperdono. Quella dispersione stima l'incertezza della misura.
</details>

<details><summary>Quante righe servono, all'incirca, per dimezzare l'ampiezza di un intervallo?</summary>

Quattro volte tante, perché l'incertezza scende come uno diviso la radice quadrata del numero di righe.
</details>

<details><summary>Nel confronto appaiato, perché le righe sbagliate da entrambi i modelli non contano?</summary>

Perché non dicono nulla su quale dei due sia migliore: misurano la difficoltà della riga, non la differenza fra i modelli. L'informazione sta solo nelle righe in cui uno ha ragione e l'altro torto.
</details>

### Riepilogo in cinque righe

1. Ogni numero misurato su un campione ha un margine d'errore, come un sondaggio.
2. Il bootstrap lo stima ricampionando i dati che avete, senza formule.
3. Con 36 righe, un'accuratezza di due su tre vuol dire «fra la metà e quattro su cinque».
4. L'incertezza scende come uno diviso la radice del numero di righe: costa cara ridurla.
5. Se due modelli trascrivono le stesse righe, confrontateli riga per riga, guardando solo le righe discordanti.

## Livello 2 · Approfondito

### Le divergenze di cc. 3v-4r, con le barre d'errore

Applichiamo il bootstrap ai numeri veri della tabella di stabilità. Nel laboratorio lo fate sulle divergenze interne del livello A: 16 righe divergenti su 36 per Claude, 9 per Gemini.

| | righe divergenti | intervallo al 95% |
|---|---|---|
| Claude | 16 | 10 - 22 |
| Gemini | 9 | 4 - 14 |

Le due fasce si toccano fra 10 e 14. Non è una prova che i due modelli siano uguali in stabilità, ma basta a dire che una sola unità non autorizza una graduatoria. Ed è esattamente quello che le note editoriali hanno osservato sull'unità successiva, dove la graduatoria si è rovesciata: Claude 0 righe divergenti, Gemini 3. La frase prudente delle note, «nessuna graduatoria di stabilità regge da un'unità all'altra», ha qui il suo fondamento quantitativo.

### La densità di intervento, con le barre d'errore

Lo stesso ragionamento vale per la metrica del vostro protocollo. La densità D conta eventi rari, gli interventi, su un denominatore di parole. Per conteggi di questo tipo si usa un modello statistico diverso dal precedente, quello di **Poisson**, che descrive il numero di eventi rari in un intervallo. Il programma del laboratorio calcola l'intervallo esatto per alcuni conteggi reali del lotto 1, presi da PARAMETRI.md:

| | interventi | parole | D | intervallo al 95% |
|---|---|---|---|---|
| livello A, totale | 68 | 969 | 70,2 | 54,5 - 89,0 |
| livello B, totale | 22 | 949 | 23,2 | 14,5 - 35,1 |
| livello A, `maiuscola_minuscola_errata` | 25 | 969 | 25,8 | 16,7 - 38,1 |
| livello A, `accentazione_errata` | 9 | 969 | 9,3 | 4,2 - 17,6 |
| livello B, `punteggiatura_errata` | 7 | 949 | 7,4 | 3,0 - 15,2 |

Ricordate la soglia: θ = 5 interventi ogni mille parole. Ora leggete l'ultima colonna.

Per i totali e per la classe delle maiuscole non c'è dubbio: anche il limite inferiore dell'intervallo è molto sopra θ. La conclusione di PARAMETRI.md, «nessuna classe stabilizzata», non ha bisogno di statistica raffinata. Quando un numero è quattordici volte la soglia, l'incertezza non cambia il verdetto.

Per `punteggiatura_errata` al livello B e `accentazione_errata` al livello A, invece, l'intervallo **contiene la soglia**. Con 7 o 9 interventi su meno di mille parole non sappiamo, statisticamente, se la vera densità stia sopra o sotto θ. Per la punteggiatura c'è un motivo in più di cautela, dichiarato dallo stesso PARAMETRI.md: la classe è sotto-registrata nelle unità 1-5, e il suo D va letto come limite inferiore.

Questo vi dà uno strumento concreto per la decisione M4. Una classe vicina alla soglia non si dichiara stabilizzata su una sola finestra: si aspetta che l'intervallo stia tutto sotto θ, oppure si accumulano facciate. La finestra N = 10 facciate è già pensata per questo, ma con meno di mille parole per finestra le classi rare restano incerte.

### Perché la realtà è anche più incerta

I calcoli fatti finora supponevano che ogni riga, o ogni parola, sia un'osservazione indipendente dalle altre. Nel vostro testo non è così. Gli errori si raggruppano: la riga del richiamo è difficile per tutti i modelli, una parola come `Colleggio` torna più volte, un'abitudine della mano (la `R` iniziale di *Riglione*) produce errori a catena. Quando le osservazioni sono raggruppate, l'incertezza vera è **più grande** di quella calcolata come se fossero indipendenti. Gli intervalli di questa lezione sono quindi, se mai, ottimisti.

### Nel vostro lavoro: tre regole

Da questa lezione si ricavano tre abitudini per le note editoriali.

1. Accanto a ogni conteggio, l'intervallo: «16 righe divergenti su 36 (10-22)».
2. Due modelli si confrontano riga per riga sulle stesse righe, e si riportano le righe discordanti, non solo i totali.
3. Una decisione vicina alla soglia si rinvia finché l'intervallo non sta tutto da una parte.

### Verifica

<details><summary>Perché la conclusione «nessuna classe stabilizzata» per il livello A non dipende dall'incertezza?</summary>

Perché anche il limite inferiore dell'intervallo, 54,5 interventi per mille parole, è più di dieci volte la soglia θ = 5. L'incertezza esiste ma non può cambiare il verdetto.
</details>

<details><summary>Che cosa vuol dire che l'intervallo di `punteggiatura_errata` al livello B «contiene la soglia»?</summary>

Che i dati sono compatibili sia con una densità vera sopra θ sia con una sotto. Su questa base non si può dichiarare la classe né stabilizzata né certamente ricorrente per densità; servono più facciate.
</details>

<details><summary>Perché gli errori raggruppati rendono gli intervalli più larghi?</summary>

Perché righe che sbagliano insieme non sono osservazioni indipendenti: dieci errori sulla stessa causa valgono, come informazione, meno di dieci errori indipendenti. Il campione «effettivo» è più piccolo di quello nominale.
</details>

## Livello 3 · Esperto

### La formula dietro il bootstrap

Per una proporzione esiste una formula. Se un modello sbaglia ogni riga con probabilità p, indipendentemente, il numero di righe giuste su n segue una distribuzione binomiale, e l'errore standard della proporzione stimata è

ES = √( p (1 − p) / n )

Con n = 36 e p = 2/3: √(2/9 ÷ 36) ≈ 0,079. L'intervallo approssimato al 95% è p ± 1,96 · ES, cioè 0,513 - 0,821, quasi identico a quello del bootstrap. Per campioni piccoli o proporzioni vicine a 0 o a 1 questa approssimazione peggiora; l'**intervallo di Wilson** si comporta meglio, e per 24 su 36 dà 0,503 - 0,798. Il bootstrap ha il vantaggio di funzionare per qualunque statistica, anche quelle per cui non esiste una formula semplice, come il kappa della prossima lezione.

### Zero non vuol dire zero

Un caso particolare che vi riguarda: Claude, a cc. 4v-5r, ha avuto **zero** righe divergenti su 36. La stima puntuale del tasso di divergenza è 0. Ma il limite superiore dell'intervallo non è zero. Una regola pratica, detta «regola del tre», dice che con zero eventi su n osservazioni il limite superiore al 95% è circa 3/n: qui 3/36 ≈ 8%. Zero divergenze su 36 righe sono compatibili con un modello che diverge in una riga ogni dodici.

### Il confronto appaiato, formalmente

Il confronto appaiato su risultati binari (giusto/sbagliato) si chiama **test di McNemar** (1947). Si considerano solo le coppie discordanti, b quelle in cui vince A e c quelle in cui vince B. Se i modelli sono equivalenti, ogni coppia discordante è un lancio di moneta, e b segue una binomiale con n = b + c e probabilità 1/2. La probabilità di uno squilibrio almeno così forte, nei due sensi, è

p = 2 · Σ_{i ≤ min(b,c)} C(b + c, i) / 2^(b+c)

Con b = 3 e c = 5: p ≈ 0,73. Nel laboratorio, moltiplicando le righe per dieci con le stesse proporzioni (b = 30, c = 50), p scende a 0,03: la stessa differenza di accuratezza, 5,6 punti, diventa distinguibile dal caso solo con 360 righe.

### Gruppi e confronti multipli

Due correzioni finali. La prima, raccomandata da Miller (2024) per le valutazioni dei modelli, riguarda il raggruppamento: se le osservazioni vengono in gruppi di dimensione m con correlazione interna ρ, la varianza va moltiplicata per il **fattore di disegno** 1 + (m − 1) ρ. Con righe raggruppate per carta, anche una correlazione modesta allarga molto gli intervalli. La seconda riguarda i **confronti multipli**: il vostro vocabolario ha ventitré classi di `TIPO_ERRORE`, per due modelli e due livelli. Se fate decine di confronti al 95%, ci si aspetta che qualcuno appaia «significativo» per puro caso, all'incirca uno ogni venti. Le ipotesi vanno dichiarate prima, come fa PARAMETRI.md per il lotto 2 («il profilo abbassa D nelle classi che copre»), non cercate dopo fra tutte le classi.

### Letture del livello 3

- Efron e Tibshirani, *An Introduction to the Bootstrap*, 1993: i primi capitoli sono accessibili.
- Miller, *Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations*, 2024: errori standard raggruppati e confronti appaiati per le valutazioni dei modelli.
- Agresti e Coull, *Approximate Is Better than "Exact" for Interval Estimation of Binomial Proportions*, The American Statistician, 1998: perché preferire Wilson all'intervallo approssimato.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Il programma del laboratorio, parti 1 e 2 | 30 min | come cambia l'intervallo con le righe | quante unità di 36 righe servono per un intervallo di 10 punti? |
| 2 | Miller, 2024, introduzione e sezione sui confronti appaiati | 45 min | il ragionamento sulle domande accoppiate | che cosa corrisponde, nel vostro caso, alle «domande» del benchmark? |
| 3 | Una presentazione introduttiva del bootstrap (per esempio la voce *Bootstrapping (statistics)* della Wikipedia inglese) | 30 min | la differenza fra ricampionare con e senza reinserimento | perché senza reinserimento si otterrebbe sempre lo stesso campione? |
| 4 | [PARAMETRI](REPO:docs/PARAMETRI.md), tabella del lotto 1 e nota sulla punteggiatura | 20 min | quali classi sono vicine a θ | quale classe dichiarereste a rischio di verdetto sbagliato? |
| 5 | [Note editoriali](REPO:data/trascrizioni/A31_note-editoriali.md), tabelle di stabilità | 20 min | i conteggi da riportare con l'intervallo | riscrivete una tabella aggiungendo gli intervalli |

## Percorsi trasversali che passano da qui

- **Misurare e fidarsi (valutazione)** (moduli 6 → 10 → 12 → 13): è la lezione che insegna a non leggere nel rumore; nel progetto finale ogni numero andrà riportato con la sua incertezza.
- **La matematica minima (prodotto scalare, softmax, gradiente, probabilità)** (moduli 1 → 2 → 4 → 10): qui la probabilità esce dal modello e diventa uno strumento per giudicarlo: binomiale, Poisson, radice di n.

## Laboratorio 10.4 · Barre d'errore per il vostro pilota

**Che cosa vi serve**: Python 3. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Copiate il programma in `incertezza.py` ed eseguitelo con `python3 incertezza.py`.

```python
# Quanto è incerto un numero misurato su poche righe?
# Parte 1 e 2: dati COSTRUITI (36 righe, ordine di grandezza del pilota).
# Parte 3: i conteggi reali del lotto 1 di A 31 (docs/PARAMETRI.md).
import math
import random

random.seed(7)

def bootstrap(valori, statistica, ripetizioni=5000):
    stime = sorted(statistica([random.choice(valori) for _ in valori])
                   for _ in range(ripetizioni))
    return stime[int(0.025 * ripetizioni)], stime[int(0.975 * ripetizioni) - 1]

media = lambda v: sum(v) / len(v)

# 1. Un modello giusto in 24 righe su 36: l'intervallo cambia con il numero di righe
for molt in (1, 3, 10):
    righe = ([1] * 24 + [0] * 12) * molt
    basso, alto = bootstrap(righe, media)
    print(f"{len(righe):4d} righe: accuratezza {media(righe):.3f}, "
          f"intervallo al 95% {basso:.3f} - {alto:.3f} (ampiezza {alto - basso:.3f})")

# 2. Due modelli sulle stesse 36 righe (1 = riga giusta). Costruiti:
#    A sbaglia 13 righe, B ne sbaglia 11; 8 righe le sbagliano entrambi.
A = [0] * 8 + [0] * 5 + [1] * 3 + [1] * 20
B = [0] * 8 + [1] * 5 + [0] * 3 + [1] * 20
diff = [b - a for a, b in zip(A, B)]
basso, alto = bootstrap(diff, media)
print(f"\nB meno A: {media(diff):+.3f}, intervallo al 95% {basso:+.3f} - {alto:+.3f}")
solo_A = sum(a == 1 and b == 0 for a, b in zip(A, B))
solo_B = sum(a == 0 and b == 1 for a, b in zip(A, B))
print(f"righe discordanti: giuste solo per A {solo_A}, solo per B {solo_B}")
# test dei segni esatto sulle sole righe discordanti (idea del test di McNemar)
n, k = solo_A + solo_B, min(solo_A, solo_B)
p = min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n)
print(f"probabilità di uno squilibrio almeno così forte per puro caso: {p:.2f}")

# 3. Densità di intervento D = interventi / (parole / 1000), con intervallo di Poisson
def poisson_ic(x, livello=0.95):
    """Intervallo esatto (di Garwood) per un conteggio x, per bisezione."""
    def cdf(k, mu):
        return sum(math.exp(-mu) * mu ** i / math.factorial(i) for i in range(k + 1))
    def cerca(f, lo, hi):
        for _ in range(100):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if f(mid) else (lo, mid)
        return (lo + hi) / 2
    a = (1 - livello) / 2
    basso = 0.0 if x == 0 else cerca(lambda mu: 1 - cdf(x - 1, mu) < a, 0, 10 * x + 10)
    alto = cerca(lambda mu: cdf(x, mu) > a, 0, 10 * x + 10)
    return basso, alto

print()
for nome, x, parole in [("livello A, totale", 68, 969),
                        ("livello B, totale", 22, 949),
                        ("livello B, punteggiatura_errata", 7, 949)]:
    lo, hi = poisson_ic(x)
    k = 1000 / parole
    print(f"{nome}: D = {x * k:.1f}, intervallo al 95% {lo * k:.1f} - {hi * k:.1f}")
```

Dovete ottenere:

```
  36 righe: accuratezza 0.667, intervallo al 95% 0.500 - 0.806 (ampiezza 0.306)
 108 righe: accuratezza 0.667, intervallo al 95% 0.574 - 0.750 (ampiezza 0.176)
 360 righe: accuratezza 0.667, intervallo al 95% 0.617 - 0.717 (ampiezza 0.100)

B meno A: +0.056, intervallo al 95% -0.083 - +0.222
righe discordanti: giuste solo per A 3, solo per B 5
probabilità di uno squilibrio almeno così forte per puro caso: 0.73

livello A, totale: D = 70.2, intervallo al 95% 54.5 - 89.0
livello B, totale: D = 23.2, intervallo al 95% 14.5 - 35.1
livello B, punteggiatura_errata: D = 7.4, intervallo al 95% 3.0 - 15.2
```

Domanda: l'intervallo della differenza «B meno A» contiene lo zero. Che cosa significa?

<details><summary>Risposta</summary>

Che i dati sono compatibili con una differenza nulla, e anche con una differenza a favore di A (fino a 8 punti) o di B (fino a 22). Su 36 righe non si può dire quale dei due modelli sia più accurato.
</details>

### Passo 2. Moltiplicate le righe

Subito prima della riga `diff = [b - a for a, b in zip(A, B)]` aggiungete:

```python
A, B = A * 10, B * 10      # stesse proporzioni, dieci volte le righe
```

Eseguite. Le tre righe della parte 2 devono diventare:

```
B meno A: +0.056, intervallo al 95% +0.008 - +0.103
righe discordanti: giuste solo per A 30, solo per B 50
probabilità di uno squilibrio almeno così forte per puro caso: 0.03
```

Domanda: la differenza fra i modelli è rimasta 5,6 punti. Che cosa è cambiato?

<details><summary>Risposta</summary>

È cambiata solo la quantità di prove. Con 360 righe lo stesso squilibrio, 50 contro 30 righe discordanti, è difficilmente attribuibile al caso, e l'intervallo non contiene più lo zero. La differenza vera, se esiste, si vede solo accumulando molte unità.
</details>

### Passo 3. Aggiungete le vostre classi

Togliete la riga del passo 2. Nella lista della parte 3 aggiungete, dopo la riga della punteggiatura, altre due classi del lotto 1:

```python
                        ("livello A, accentazione_errata", 9, 969),
                        ("livello A, maiuscola_minuscola_errata", 25, 969)]:
```

(ricordatevi di spostare la parentesi quadra di chiusura). Le ultime due righe stampate devono essere:

```
livello A, accentazione_errata: D = 9.3, intervallo al 95% 4.2 - 17.6
livello A, maiuscola_minuscola_errata: D = 25.8, intervallo al 95% 16.7 - 38.1
```

Domanda: quale delle due classi è certamente sopra θ = 5, e per quale il verdetto dipende dall'incertezza?

<details><summary>Risposta</summary>

`maiuscola_minuscola_errata` è certamente sopra: anche il limite inferiore, 16,7, è più di tre volte la soglia. Per `accentazione_errata` l'intervallo va da 4,2 a 17,6 e contiene θ: la densità vera potrebbe essere sotto soglia. E in ogni caso, prima di parlare di stabilità, va verificata la seconda condizione di M4: `fù` per `fu` è stato prodotto da tutte e quattro le passate di cc. 3v-4r, e se ricorresse in altre unità con la stessa causa e la stessa correzione sarebbe un intervento sistematico, che tiene la classe ricorrente qualunque sia D.
</details>

### Passo 4. Le barre d'errore della stabilità

In fondo al programma aggiungete:

```python
claude = [1] * 16 + [0] * 20      # 1 = riga divergente fra le due passate
gemini = [1] * 9 + [0] * 27
for nome, v in (("Claude", claude), ("Gemini", gemini)):
    basso, alto = bootstrap(v, media)
    print(f"{nome}: {sum(v)} righe divergenti su 36, intervallo al 95% "
          f"{basso * 36:.0f} - {alto * 36:.0f} righe")
```

Le ultime due righe devono essere:

```
Claude: 16 righe divergenti su 36, intervallo al 95% 10 - 22 righe
Gemini: 9 righe divergenti su 36, intervallo al 95% 4 - 14 righe
```

Domanda: riscrivete la frase delle note «Gemini è quasi il doppio più stabile di Claude nella lettura dall'immagine» in modo che tenga conto dell'incertezza.

<details><summary>Una formulazione possibile</summary>

«Su questa unità Gemini ha diviso meno righe di Claude (9 contro 16 su 36); le due stime, con intervalli al 95% di 4-14 e 10-22 righe, non bastano a fondare una graduatoria, e infatti sull'unità successiva il rapporto si è rovesciato.» È la stessa conclusione prudente delle note, con il numero che la giustifica.
</details>

### Passo 5. Pianificate il lotto 2

Il lotto 2 dichiarato in PARAMETRI.md ha cinque unità, cioè dieci facciate. Supponete che ogni unità abbia circa 36 righe. Usando la regola della radice, stimate l'ampiezza dell'intervallo di un'accuratezza di riga intorno al 67% misurata su tutto il lotto, e dite se basterà a confrontare due modelli che differiscono di cinque punti.

<details><summary>Risposta</summary>

Cinque unità sono circa 180 righe, cinque volte 36. L'ampiezza scende di √5 ≈ 2,2 volte: da 31 punti a circa 14. Non basta a distinguere modelli che differiscono di cinque punti con il confronto dei totali. Con il confronto appaiato riga per riga le cose vanno meglio, ma il passo 2 mostra che per una differenza di 5,6 punti servono intorno alle 360 righe, cioè due lotti. Conviene dichiararlo prima, come ipotesi da verificare sull'insieme dei lotti, e non trarre graduatorie da un lotto solo.
</details>
