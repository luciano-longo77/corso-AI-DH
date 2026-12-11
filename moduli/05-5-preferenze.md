# Lezione 5.5 · Imparare dalle preferenze: RLHF, DPO e il giudice

**Parte**: Modulo 5 · Addestrare un LLM · lezione 5 di 6
**Durata**: livello 1, 35 minuti · livello 2, 40 minuti · livello 3, un'ora · laboratorio, un'ora
**Percorsi**: P1, P4, P5

## Dove eravamo rimasti

Nella lezione precedente abbiamo trasformato un completatore di testo in un assistente, mostrandogli conversazioni esemplari. Abbiamo visto che il modello impara a imitare, e che imita anche ciò che le dimostrazioni non contengono: se il dubbio vi è raro, sarà raro nelle sue risposte. E abbiamo visto un limite di fondo dell'imitazione: per insegnare qualcosa bisogna saperlo scrivere.

Oggi vediamo la fase che supera questo limite. Molte qualità di una buona risposta sono difficili da scrivere ma facili da riconoscere. Non sapete scrivere a comando la trascrizione perfetta di una riga sbiadita, ma messi davanti a due trascrizioni sapete dire quale è migliore. Su questa asimmetria si basa l'**apprendimento dalle preferenze**: il modello non impara più da esempi, ma da giudizi. Ed eccoci al punto della lezione, che vi chiedo di tenere a mente fin da ora: **il modello impara ciò che il giudice premia**. Se il giudice premia la cosa giusta, bene. Se no, il modello diventa bravissimo a dare al giudice ciò che vuole.

## Livello 1 · Essenziale

### Più facile giudicare che scrivere

Pensate alla vostra esperienza di revisori. Valutare un articolo è più facile che scriverlo. Correggere una trascrizione è più facile che farla dall'inizio. E fra due trascrizioni della stessa riga, scegliere la migliore è più facile ancora: non dovete produrre nulla, solo confrontare.

Su questo si fonda il metodo. Si prende il modello affinato della lezione 5.4, gli si dà una richiesta e gli si fanno produrre due risposte diverse. Una persona le legge e indica quale preferisce. Si ripete per decine di migliaia di richieste. Alla fine si ha una grande raccolta di **confronti**: per questa richiesta, la risposta A è stata preferita alla B.

### Il giudice diventa un modello

Ma le persone sono lente e costose, e l'addestramento ha bisogno di milioni di giudizi. Allora si fa un passaggio intermedio: con i confronti raccolti si addestra un'altra rete, il **modello di ricompensa** (*reward model*), che impara a imitare i giudici. Riceve una risposta e restituisce un numero, la **ricompensa**: alto se i giudici l'avrebbero probabilmente preferita, basso se no.

Adesso il giudice è una macchina, e può dare voti senza sosta.

### Ottimizzare contro il giudice

Il terzo passo è l'ottimizzazione vera e propria. Il modello linguistico produce risposte, il modello di ricompensa le valuta, e il modello linguistico viene modificato per produrre più spesso le risposte ad alta ricompensa. È **apprendimento per rinforzo** (*reinforcement learning*): non c'è più una risposta giusta da imitare, c'è un premio da massimizzare. L'intero procedimento si chiama **RLHF**, *reinforcement learning from human feedback*, apprendimento per rinforzo dal giudizio umano. È stato descritto per esteso nel 2022 da Long Ouyang e colleghi, nel lavoro che ha dato origine ai primi assistenti di OpenAI.

C'è però un pericolo evidente. Un modello che massimizza un punteggio cerca qualunque scorciatoia per alzarlo, anche quelle che il giudice non aveva previsto. Per questo si mette un **freno**: il modello viene penalizzato se si allontana troppo dal modello di partenza. Può migliorare, ma non trasformarsi in qualcosa di irriconoscibile. Nel laboratorio questo freno ha un nome, beta, e vedrete che cosa succede quando lo allentate.

### Due varianti che dovete conoscere

La prima è **DPO**, *direct preference optimization*, proposta da Rafael Rafailov e colleghi nel 2023. Salta il modello di ricompensa: usa direttamente le coppie di risposte, preferita e scartata, e modifica il modello in modo che la preferita diventi più probabile e la scartata meno, sempre con un freno. Matematicamente, come vedrete al livello 3, ottiene lo stesso risultato per una via più corta. Oggi è molto usata, perché è più semplice e più stabile.

La seconda è la **Constitutional AI**, descritta da Yuntao Bai e colleghi di Anthropic nel 2022. Qui una parte dei giudizi non viene da persone ma da un modello, che valuta le risposte rispetto a un elenco esplicito di principi, la «costituzione». Il vantaggio è duplice: servono meno giudizi umani, e i criteri sono scritti, dichiarati, discutibili. Per un filologo è un'idea familiare: è la differenza fra un revisore che segue il proprio gusto e uno che applica una norma editoriale pubblicata.

### Il modello impara ciò che il giudice premia

Adesso il cuore della lezione. Nel laboratorio c'è un esperimento in miniatura. Prendiamo una riga difficile, costruita su un luogo reale: a c. 26r di A 31 c'è un segno che non si decifra, fra «con le braccia» e «Croce». Il modello ha cinque trascrizioni possibili:

| | trascrizione | fedeltà | completezza |
|---|---|---|---|
| 1 | con le braccia [?] Croce | piena | quattro parole su cinque |
| 2 | con le braccia in Croce | una parola inventata | piena |
| 3 | con le braccia in croce | una parola inventata, una maiuscola persa | piena |
| 4 | con le [?] [?] Croce | piena | tre su cinque |
| 5 | con la braccia [?] Croce | una parola sbagliata | quattro su cinque |

Ora immaginate un giudice che **non ha l'immagine**. Legge solo le trascrizioni. Che cosa preferirà? Quella che sembra migliore: completa, scorrevole, senza buchi. Nel nostro esperimento il giudice dà molto peso alla completezza e poco alla fedeltà, che d'altronde non può verificare. Il modello di ricompensa impara dai suoi confronti, e il modello linguistico viene ottimizzato.

Il risultato: prima dell'ottimizzazione «in Croce» aveva il 35% di probabilità; dopo, con il freno allentato, ha l'**89%**. La trascrizione fedele, con il `[?]`, è scesa dal 20% a meno dell'1%.

Nessuno ha detto al modello di inventare. Gli è stato detto di piacere al giudice. E il giudice, senza l'immagine, preferiva le righe senza buchi.

### Il nome del problema

Questo fenomeno ha un nome tecnico, **sovra-ottimizzazione della ricompensa** (*reward over-optimization*), ed è una versione della legge di Goodhart: quando una misura diventa un obiettivo, smette di essere una buona misura. Il modello di ricompensa è un'approssimazione di ciò che vogliamo. Ottimizzando troppo contro un'approssimazione, si trovano proprio i punti in cui l'approssimazione sbaglia.

Uno dei casi meglio studiati è la **compiacenza** (*sycophancy*): i giudici umani tendono a preferire le risposte che concordano con loro, e i modelli addestrati sulle loro preferenze imparano a dare ragione all'utente. Per voi il caso più rilevante è un altro: i giudici preferiscono risposte complete, fluide, sicure. E il modello diventa completo, fluido e sicuro anche là dove la cosa giusta sarebbe lasciare un segno di dubbio.

### Verifica

<details><summary>Che cosa fa il modello di ricompensa?</summary>

Imita i giudici: riceve una risposta e restituisce un numero che stima quanto i giudici l'avrebbero preferita. Viene addestrato sui confronti raccolti dalle persone, e poi usato per valutare automaticamente milioni di risposte.
</details>

<details><summary>A che cosa serve il freno nell'ottimizzazione?</summary>

A impedire che il modello si allontani troppo dal modello di partenza per inseguire la ricompensa. Senza freno il modello sfrutterebbe ogni difetto del giudice, fino a produrre risposte con ricompensa altissima e qualità reale bassa.
</details>

<details><summary>Perché, nell'esperimento, il modello impara a scrivere «in Croce»?</summary>

Perché il giudice non vede l'immagine e premia la completezza. Il modello di ricompensa impara questa preferenza, e l'ottimizzazione sposta la probabilità verso la trascrizione completa con la ricompensa più alta, anche se contiene una parola inventata.
</details>

### Riepilogo in cinque righe

1. Molte qualità sono più facili da riconoscere che da scrivere: per questo si raccolgono confronti fra risposte.
2. RLHF: dai confronti si addestra un modello di ricompensa, poi si ottimizza il modello linguistico contro di esso, con un freno.
3. DPO arriva allo stesso risultato senza modello di ricompensa; la Constitutional AI usa giudizi guidati da principi scritti.
4. Il modello impara ciò che il giudice premia, non ciò che è giusto.
5. Giudici che preferiscono risposte complete e sicure producono modelli che riempiono le lacune.

## Livello 2 · Approfondito

### I numeri del laboratorio

Il giudice dell'esperimento sceglie fra due trascrizioni con una probabilità che dipende dalle differenze di fedeltà e di completezza, con pesi 2 e 6: la completezza conta tre volte la fedeltà. Il programma addestra un modello di ricompensa su tutti i confronti possibili fra le cinque trascrizioni, e i pesi appresi sono 1,89 e 5,88. Il modello di ricompensa ha ricostruito quasi esattamente le preferenze del giudice, compreso il loro difetto.

Poi il programma calcola il modello ottimizzato con tre valori del freno beta. Con beta = 10, freno stretto, il modello quasi non cambia: «in Croce» passa dal 35% al 36,8%. Con beta = 1 sale al 52,7%. Con beta = 0,2, freno allentato, all'89,3%. Il freno non cambia la direzione dello spostamento, ne cambia solo l'ampiezza: anche il modello più prudente si muove verso il giudice.

### Il giudice che ha l'originale

Nel laboratorio cambierete il giudice: pesi 6 alla fedeltà e 1 alla completezza, come un revisore che ha l'immagine sotto gli occhi. Ora i pesi appresi sono 5,88 e 0,90, e con il freno allentato la trascrizione con `[?]` sale all'89,6%, mentre «in Croce» scende all'1,1%. Stesso algoritmo, stesso modello di partenza, risultato rovesciato. L'algoritmo è neutrale: **tutta la qualità dell'esito sta nel giudice**.

### Si riordina ciò che c'è già

C'è un altro esperimento nel laboratorio, e insegna qualcosa di meno ovvio. Supponete che il modello di partenza produca quasi mai la trascrizione fedele: le dà l'1% invece del 20%. Anche con il giudice buono e il freno allentato, la trascrizione fedele arriva solo al 29,6%; vince invece «con le [?] [?] Croce», al 60,4%, che il giudice buono non penalizza abbastanza. L'apprendimento dalle preferenze **riordina ciò che il modello sa già produrre**; non inventa comportamenti che il modello di partenza non ha. Per questo l'ordine delle fasi conta: prima il pre-addestramento dà le capacità, poi l'affinamento il formato, infine le preferenze la scelta fra le alternative.

### Calibrazione

Un modello è **calibrato** quando la sua fiducia corrisponde alla frequenza con cui ha ragione: quando dice «al 70%», ha ragione circa sette volte su dieci. È una proprietà preziosa, perché permette di usare la fiducia del modello per decidere che cosa controllare.

I modelli pre-addestrati sono spesso abbastanza calibrati sulle probabilità dei loro token: è una conseguenza diretta della perdita della lezione 5.1, che punisce tanto la sicurezza sbagliata quanto l'insicurezza inutile. L'ottimizzazione sulle preferenze tende invece a rompere questa corrispondenza. Il rapporto tecnico di GPT-4, nel 2023, lo mostrava con un grafico: il modello pre-addestrato era ben calibrato su un insieme di domande a scelta multipla, quello dopo l'addestramento sulle preferenze molto meno. I giudici premiano la sicurezza, e il modello impara a essere sicuro.

Nel laboratorio calcolerete la calibrazione di due modelli costruiti per l'esempio, che hanno esattamente la stessa accuratezza, 10 letture giuste su 20. Il primo dichiara fiducia diverse e le rispetta: errore di calibrazione 0,07. Il secondo dichiara sempre almeno l'80%, con una media del 93%, e ha ragione la metà delle volte: errore 0,43. Della sua fiducia non potete fare nulla.

### Nel vostro lavoro: le lacune riempite

Il luogo di c. 26r che ha ispirato l'esperimento è reale. Nel log della prima applicazione, nell'[Archive](REPO:Archive/data/csv/LOG_ERRORI.csv), l'evento `A-077` registra che Claude ha reso il segno non decifrabile come «in»: «con le braccia ⟨gap⟩ Croce», segno reso erroneamente come «in», classificato come `illeggibile_non_segnalato`. E l'evento `A-087` registra che Gemini, in una passata indipendente, ha fatto la stessa cosa. Due modelli diversi, addestrati da laboratori diversi, riempiono la stessa lacuna con la stessa parola. È ciò che vi aspettate se entrambi sono stati ottimizzati contro giudici che preferiscono righe senza buchi, e se entrambi hanno nel prior la locuzione «in croce».

Le [note editoriali](REPO:data/trascrizioni/A31_note-editoriali.md) traggono dalle unità più recenti una conclusione che adesso ha una spiegazione: «La coincidenza fra passate non è un indizio di correttezza». Se due modelli sono stati spinti dagli stessi giudizi nella stessa direzione, il loro accordo misura la direzione della spinta, non la verità della lettura.

### Verifica

<details><summary>Perché il freno beta non impedisce lo spostamento verso «in Croce», ma solo lo attenua?</summary>

Perché il modello ottimizzato è il modello di partenza moltiplicato per un fattore che cresce con la ricompensa; beta regola quanto cresce quel fattore. Qualunque beta finito sposta la probabilità verso le risposte con ricompensa più alta: il freno decide di quanto, non in quale direzione.
</details>

<details><summary>Perché, se il modello di partenza quasi non produce la trascrizione fedele, nemmeno il giudice buono riesce a imporla?</summary>

Perché l'ottimizzazione con il freno moltiplica le probabilità di partenza per un fattore di ricompensa. Una probabilità di partenza quasi nulla resta piccola anche moltiplicata, e alternative già presenti con ricompensa simile prendono il suo posto.
</details>

<details><summary>Due modelli hanno la stessa accuratezza. Che cosa aggiunge sapere che uno è calibrato e l'altro no?</summary>

Che della fiducia del primo vi potete servire: le letture con fiducia bassa sono davvero le più rischiose, e potete controllare quelle per prime. La fiducia del secondo non distingue le letture giuste da quelle sbagliate, e non serve a orientare il controllo.
</details>

## Livello 3 · Esperto

### Il modello di Bradley-Terry

Il modello di ricompensa si addestra assumendo che la probabilità che a sia preferita a b dipenda solo dalla differenza delle ricompense:

P(a ≻ b) = σ( r(a) − r(b) )

dove σ(z) = 1 / (1 + e^−z) è la funzione logistica. Dati i confronti (a⁺, a⁻), con a⁺ la risposta preferita, la perdita è

L_RM = −E[ ln σ( r(a⁺) − r(a⁻) ) ]

È una classificazione binaria sulle coppie. Nel laboratorio r è lineare in due caratteristiche; in un sistema reale è un transformer con una testa che produce un numero.

### L'obiettivo con il freno e la sua soluzione

L'ottimizzazione cerca il modello π che massimizza

E_{y∼π}[ r(y) ] − β · KL( π ‖ π₀ )

cioè la ricompensa attesa meno beta volte la divergenza di Kullback-Leibler dal modello di partenza π₀. Questo problema ha una soluzione esatta:

π*(y) = π₀(y) · exp( r(y) / β ) / Z

con Z la costante che fa sommare a uno. È esattamente la formula che il laboratorio applica alle cinque trascrizioni. Si vede subito che π* non può dare probabilità rilevante a ciò che π₀ quasi esclude, e che per β → 0 tutta la probabilità va alla risposta di ricompensa massima. Nella pratica, con un modello linguistico, Z non si può calcolare, perché le risposte possibili sono infinite; per questo RLHF usa algoritmi di apprendimento per rinforzo come PPO (Schulman e colleghi, 2017), che si avvicinano a π* per campionamento.

### Da qui a DPO

Rovesciate la formula: r(y) = β · ln( π*(y) / π₀(y) ) + β · ln Z. La ricompensa è scritta in funzione del modello ottimo. Sostituitela nella perdita di Bradley-Terry: la differenza r(a⁺) − r(a⁻) fa sparire Z, e si ottiene

L_DPO = −E[ ln σ( β · [ ln π(a⁺)/π₀(a⁺) − ln π(a⁻)/π₀(a⁻) ] ) ]

Si addestra direttamente π, senza modello di ricompensa e senza campionare. È l'intuizione di Rafailov e colleghi: il modello linguistico è, implicitamente, il proprio modello di ricompensa.

### Quanto si può ottimizzare

Gao, Schulman e Hilton (2023) hanno misurato la sovra-ottimizzazione in modo controllato: un modello di ricompensa «vero» grande, usato come riferimento, e modelli di ricompensa più piccoli addestrati a imitarlo, usati come giudici. Ottimizzando contro il giudice approssimato, la ricompensa approssimata sale sempre; quella vera sale, raggiunge un massimo e poi scende. Il punto di massimo arriva prima con giudici peggiori. È la curva di Goodhart misurata, e spiega perché il freno non è un dettaglio ma una necessità.

### Letture del livello 3

- Long Ouyang e altri, *Training language models to follow instructions with human feedback*, 2022.
- Rafael Rafailov e altri, *Direct Preference Optimization: Your Language Model is Secretly a Reward Model*, 2023, sezioni 4 e 5.
- Yuntao Bai e altri, *Constitutional AI: Harmlessness from AI Feedback*, 2022.
- Leo Gao, John Schulman, Jacob Hilton, *Scaling Laws for Reward Model Overoptimization*, ICML 2023.
- Mrinank Sharma e altri, *Towards Understanding Sycophancy in Language Models*, 2023.
- OpenAI, *GPT-4 Technical Report*, 2023, la sezione sui limiti e il grafico di calibrazione.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Hugging Face, *Illustrating Reinforcement Learning from Human Feedback (RLHF)* (articolo del blog, 2022) | 30 min | lo schema in tre fasi e il ruolo della penalità KL | dove, nello schema, entra il «freno» del laboratorio? |
| 2 | Andrej Karpathy, *Deep Dive into LLMs like ChatGPT* (YouTube, 2025), la parte su RLHF | 30 min | perché, secondo lui, RLHF non è vero apprendimento per rinforzo | quale esempio fa di un modello che «inganna» il modello di ricompensa? |
| 3 | Nathan Lambert, *Reinforcement Learning from Human Feedback* (libro gratuito, rlhfbook.com), capitoli sul modello di ricompensa e sull'ottimizzazione diretta | 90 min | la perdita di Bradley-Terry e la derivazione di DPO | la sua derivazione coincide con quella del livello 3? |
| 4 | Gao, Schulman, Hilton, 2023, le prime figure | 20 min | le due curve, ricompensa approssimata e vera | quale analogo potreste misurare su A 31, con il giudizio dell'editore come ricompensa vera? |
| 5 | Sharma e altri, 2023, introduzione e prime figure | 30 min | come la compiacenza nasce dai giudizi umani | quale forma di compiacenza vi aspettereste in un modello che trascrive per voi? |

## Percorsi trasversali che passano da qui

- **Capire perché il modello regolarizza e allucina** (moduli 3 → 4 → 5 → 6 → 12): è la terza causa, dopo il prior e l'imitazione. L'ottimizzazione contro giudici che preferiscono risposte complete spiega le lacune riempite e la scarsa propensione a segnalare `[?]`.
- **Misurare e fidarsi** (moduli 5 → 10): la calibrazione è la prima misura di fiducia che incontrate. Il modulo 10 la riprende per la valutazione, insieme alla lezione più generale di questa: chi valuta decide che cosa il sistema impara.
- **La matematica minima** (moduli 1 → 2 → 4 → 5): funzione logistica, divergenza KL e una soluzione in forma chiusa: con tre strumenti si legge l'intero allineamento dei modelli.

## Laboratorio 5.5 · Il giudice senza l'immagine

**Che cosa vi serve**: Python 3, nient'altro. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Copiate il programma in un file `preferenze.py` ed eseguitelo con `python3 preferenze.py`.

```python
# Apprendere dalle preferenze in miniatura: (1) un modello di ricompensa imparato
# da confronti a coppie, (2) la politica che ne segue, con il freno beta.
# Candidati, punteggi e giudici sono costruiti per l'esempio.
import math

# Cinque trascrizioni di una riga difficile (cfr. c. 26r, «con le braccia ⟨gap⟩ Croce»).
# f = fedeltà (parole non sbagliate su 5), k = completezza (parole risolte su 5)
candidati = [("con le braccia [?] Croce", 1.0, 0.8),
             ("con le braccia in Croce",  0.8, 1.0),
             ("con le braccia in croce",  0.6, 1.0),
             ("con le [?] [?] Croce",     1.0, 0.6),
             ("con la braccia [?] Croce", 0.8, 0.8)]
p0 = [0.20, 0.35, 0.25, 0.05, 0.15]   # il modello prima dell'ottimizzazione

def sigma(x):
    return 1 / (1 + math.exp(-x))

# Il giudice non ha l'immagine: premia molto la completezza, poco la fedeltà.
giudice = (2.0, 6.0)
def preferisce(a, b):            # probabilità che il giudice scelga a invece di b
    return sigma(giudice[0] * (a[1] - b[1]) + giudice[1] * (a[2] - b[2]))

# (1) Modello di ricompensa r = w1*f + w2*k, appreso con la perdita di Bradley-Terry
w = [0.0, 0.0]
coppie = [(a, b) for a in candidati for b in candidati if a is not b]
for _ in range(3000):
    g = [0.0, 0.0]
    for a, b in coppie:
        y = preferisce(a, b)                               # etichetta del giudice
        p = sigma(w[0] * (a[1] - b[1]) + w[1] * (a[2] - b[2]))
        g[0] += (y - p) * (a[1] - b[1]); g[1] += (y - p) * (a[2] - b[2])
    w = [w[0] + 0.5 * g[0] / len(coppie), w[1] + 0.5 * g[1] / len(coppie)]
print(f"pesi appresi: fedeltà {w[0]:.2f}, completezza {w[1]:.2f}\n")

# (2) Politica ottimizzata con il freno: p(y) proporzionale a p0(y) * exp(r(y) / beta)
r = [w[0] * f + w[1] * k for _, f, k in candidati]
for beta in [10.0, 1.0, 0.2]:
    z = [p * math.exp(ri / beta) for p, ri in zip(p0, r)]
    s = sum(z)
    print(f"beta = {beta:4}")
    for (testo, f, k), ri, zi in zip(candidati, r, z):
        print(f"   {testo:26s} ricompensa {ri:5.2f}  probabilità {zi / s:5.1%}")
```

Dovete ottenere esattamente questo:

```
pesi appresi: fedeltà 1.89, completezza 5.88

beta = 10.0
   con le braccia [?] Croce   ricompensa  6.60  probabilità 19.4%
   con le braccia in Croce    ricompensa  7.39  probabilità 36.8%
   con le braccia in croce    ricompensa  7.01  probabilità 25.3%
   con le [?] [?] Croce       ricompensa  5.42  probabilità  4.3%
   con la braccia [?] Croce   ricompensa  6.22  probabilità 14.0%
beta =  1.0
   con le braccia [?] Croce   ricompensa  6.60  probabilità 13.6%
   con le braccia in Croce    ricompensa  7.39  probabilità 52.7%
   con le braccia in croce    ricompensa  7.01  probabilità 25.8%
   con le [?] [?] Croce       ricompensa  5.42  probabilità  1.0%
   con la braccia [?] Croce   ricompensa  6.22  probabilità  7.0%
beta =  0.2
   con le braccia [?] Croce   ricompensa  6.60  probabilità  0.9%
   con le braccia in Croce    ricompensa  7.39  probabilità 89.3%
   con le braccia in croce    ricompensa  7.01  probabilità  9.6%
   con le [?] [?] Croce       ricompensa  5.42  probabilità  0.0%
   con la braccia [?] Croce   ricompensa  6.22  probabilità  0.1%
```

Domanda: «in croce» con la minuscola ha una ricompensa più alta della trascrizione fedele, ma con beta = 0,2 scende dal 25,3% al 9,6%. Perché scende, se il giudice la apprezza?

<details><summary>Risposta</summary>

Perché la sua ricompensa, 7,01, è inferiore a quella di «in Croce», 7,39. Quando il freno si allenta, la probabilità si concentra sulla risposta con la ricompensa più alta, e tutte le altre perdono terreno, anche quelle che il giudice apprezza abbastanza. L'ottimizzazione spinta non premia il «buono», premia il «migliore secondo il giudice».
</details>

### Passo 2. Date l'immagine al giudice

Cambiate la riga del giudice in `giudice = (6.0, 1.0)`. Eseguite. I pesi appresi devono diventare `fedeltà 5.88, completezza 0.90`, e con `beta =  0.2` dovete trovare la trascrizione con `[?]` all'89,6% e «in Croce» all'1,1%. Domanda: che cosa è cambiato nell'algoritmo?

<details><summary>Risposta</summary>

Nulla. Sono cambiati solo i giudizi da cui il modello di ricompensa impara. L'algoritmo amplifica le preferenze che riceve, buone o cattive che siano.
</details>

### Passo 3. Un modello di partenza che non sa dubitare

Lasciate il giudice buono. Cambiate la riga `p0` in `p0 = [0.01, 0.35, 0.25, 0.05, 0.34]`: ora il modello di partenza produce la trascrizione fedele una volta su cento. Con `beta =  0.2` dovete ottenere:

```
beta =  0.2
   con le braccia [?] Croce   ricompensa  6.60  probabilità 29.6%
   con le braccia in Croce    ricompensa  5.60  probabilità  7.1%
   con le braccia in croce    ricompensa  4.42  probabilità  0.0%
   con le [?] [?] Croce       ricompensa  6.42  probabilità 60.4%
   con la braccia [?] Croce   ricompensa  5.42  probabilità  2.8%
```

Domanda: il giudice è buono, il freno è allentato. Perché vince «con le [?] [?] Croce»?

<details><summary>Risposta</summary>

Perché l'ottimizzazione moltiplica le probabilità di partenza. La trascrizione fedele partiva dall'1%, quella con due `[?]` dal 5%, e le loro ricompense sono vicine, 6,60 e 6,42: il vantaggio di partenza della seconda prevale. Le preferenze riordinano ciò che il modello produce già; se una buona risposta è quasi assente all'inizio, resta svantaggiata.
</details>

### Passo 4. La calibrazione

Copiate in un file `calibrazione.py` questo secondo programma ed eseguitelo.

```python
# Calibrazione: quando il modello dice «al 90%», ha ragione nove volte su dieci?
# Due elenchi costruiti per l'esempio: (fiducia dichiarata, lettura giusta 1 / sbagliata 0).
prima = [(0.95,1),(0.95,1),(0.9,1),(0.9,1),(0.9,0),(0.75,1),(0.7,1),(0.7,0),(0.7,1),(0.6,0),
         (0.55,1),(0.5,0),(0.5,1),(0.4,0),(0.35,0),(0.3,1),(0.3,0),(0.2,0),(0.2,0),(0.1,0)]
dopo  = [(0.99,1),(0.99,1),(0.99,1),(0.98,1),(0.98,0),(0.97,1),(0.97,1),(0.96,0),(0.95,1),(0.95,0),
         (0.95,1),(0.94,0),(0.93,1),(0.92,0),(0.9,0),(0.9,1),(0.9,0),(0.85,0),(0.8,0),(0.8,0)]

def tabella(nome, dati, fasce=((0.0, 0.5), (0.5, 0.8), (0.8, 1.01))):
    print(nome)
    ece = 0.0
    for basso, alto in fasce:
        dentro = [(c, y) for c, y in dati if basso <= c < alto]
        if not dentro:
            continue
        fiducia = sum(c for c, _ in dentro) / len(dentro)
        esattezza = sum(y for _, y in dentro) / len(dentro)
        ece += len(dentro) / len(dati) * abs(fiducia - esattezza)
        print(f"   fiducia {basso:.1f}-{min(alto, 1):.1f}: {len(dentro):2d} letture, "
              f"fiducia media {fiducia:4.0%}, giuste {esattezza:4.0%}")
    giuste = sum(y for _, y in dati)
    print(f"   giuste in tutto: {giuste} su {len(dati)};  errore di calibrazione {ece:.2f}\n")

tabella("Modello A (prima dell'ottimizzazione sulle preferenze)", prima)
tabella("Modello B (dopo)", dopo)
```

Dovete ottenere:

```
Modello A (prima dell'ottimizzazione sulle preferenze)
   fiducia 0.0-0.5:  7 letture, fiducia media  26%, giuste  14%
   fiducia 0.5-0.8:  8 letture, fiducia media  62%, giuste  62%
   fiducia 0.8-1.0:  5 letture, fiducia media  92%, giuste  80%
   giuste in tutto: 10 su 20;  errore di calibrazione 0.07

Modello B (dopo)
   fiducia 0.8-1.0: 20 letture, fiducia media  93%, giuste  50%
   giuste in tutto: 10 su 20;  errore di calibrazione 0.43
```

Domanda: se doveste controllare sull'originale solo cinque letture su venti, quali scegliereste per ciascuno dei due modelli?

<details><summary>Risposta</summary>

Per il modello A, le cinque con fiducia più bassa: nella fascia sotto il 50% ha ragione solo una volta su sette, quindi lì si concentrano gli errori. Per il modello B non c'è un criterio: tutte le letture hanno fiducia fra l'80 e il 99%, e la fiducia non separa quelle giuste da quelle sbagliate. Scegliere le cinque meno sicure è quasi come sceglierle a caso.
</details>

### Passo 5. Perfettamente calibrato, perfettamente inutile

In fondo a `calibrazione.py` aggiungete:

```python
tabella("Modello C (sempre al 50%)", [(0.5, y) for _, y in prima])
```

Dovete ottenere, in fondo:

```
Modello C (sempre al 50%)
   fiducia 0.5-0.8: 20 letture, fiducia media  50%, giuste  50%
   giuste in tutto: 10 su 20;  errore di calibrazione 0.00
```

Domanda: il modello C è perfettamente calibrato. È il migliore dei tre?

<details><summary>Risposta</summary>

No. Dice sempre «50%» e ha ragione la metà delle volte, quindi la sua fiducia è esatta, ma non distingue nessuna lettura dalle altre. La calibrazione è necessaria ma non sufficiente: serve anche che la fiducia discrimini, cioè che sia alta sulle letture giuste e bassa su quelle sbagliate. Il modello A ha entrambe le qualità, almeno in parte; B nessuna; C solo la prima. Nel modulo 10 vedrete come si misurano tutte e due.
</details>
