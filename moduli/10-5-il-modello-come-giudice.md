# Lezione 10.5 · Il modello come giudice, e l'accordo fra lettori

**Parte**: Modulo 10 · Valutare modelli e agenti · lezione 5 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, 45 minuti · laboratorio, un'ora e mezza
**Percorsi**: P4, P3

## Dove eravamo rimasti

Finora abbiamo valutato in condizioni privilegiate. Per la trascrizione avete un riferimento validato, e il confronto è esatto: carattere per carattere, con il CER e la tassonomia, e con le barre d'errore della lezione precedente.

Ma non tutti i compiti hanno un riferimento così. Pensate a una nota d'apparato scritta da un modello: è chiara? è corretta? è completa? Oppure alla risposta di un sistema che consulta la *Nota al testo* per voi: ha citato la classe giusta? Qui non esiste *la* risposta giusta da confrontare lettera per lettera. Serve qualcuno che **giudichi**. E il giudizio, a differenza del confronto, può essere sbagliato, parziale, incoerente.

Oggi vediamo due cose che vanno insieme: come si usa un modello come giudice, e come si misura se un giudice, umano o automatico, è affidabile.

## Livello 1 · Essenziale

### Una commissione di concorso

Immaginate una commissione che deve correggere trecento elaborati. Ogni commissario ne legge cento. Come fate a sapere che i tre commissari giudicano allo stesso modo? Che il primo non è più severo, il secondo più indulgente con chi scrive tanto, il terzo più colpito dai primi elaborati della pila?

La risposta classica è: fate leggere una parte degli elaborati a due commissari, all'insaputa l'uno dell'altro, e guardate quanto concordano. Se concordano molto, potete fidarvi di ciascuno sugli elaborati che legge da solo. Se concordano poco, c'è un problema nei criteri o nei commissari.

Tenete a mente questa scena. Tutta la lezione è una sua variante, in cui uno dei commissari è un modello.

### Il modello come giudice

Valutare a mano costa. Per questo si usa sempre più spesso un modello linguistico come **giudice** (in inglese *LLM-as-a-judge*). Funziona così: al modello si danno il compito, la risposta da valutare, e dei criteri. Il modello restituisce un punteggio su una scala, oppure, in una variante molto usata, riceve *due* risposte e dice quale preferisce.

Funziona? In parte sì. Lo studio di riferimento (Zheng e altri, 2023) ha confrontato i giudizi di un modello forte con quelli di persone esperte, su domande aperte di vario tipo. Il modello concordava con le preferenze umane in oltre l'80% dei casi: più o meno quanto due persone concordano fra loro. È un risultato notevole, ed è il motivo per cui oggi molti sistemi di valutazione usano un giudice automatico.

Ma lo stesso studio, e molti altri dopo, hanno documentato che il giudice ha **pregiudizi sistematici**. Ne vediamo tre.

### Tre pregiudizi del giudice

**La posizione.** Mostrate al giudice due risposte, A e B, e chiedetegli quale sia migliore. Poi mostrategliele invertite, B e A. Un giudice coerente dovrebbe scegliere la stessa risposta. Spesso non lo fa: tende a preferire quella presentata in una certa posizione, la prima o la seconda secondo il modello. È il commissario colpito dai primi elaborati della pila.

**La lunghezza.** A parità di contenuto, il giudice tende a preferire la risposta più lunga, più ricca, più articolata. Anche quando la più corta è più precisa. È il commissario indulgente con chi scrive tanto.

**L'autocompiacimento.** Il giudice tende a preferire le risposte prodotte da sé stesso o da modelli della sua stessa famiglia. È il commissario che riconosce lo stile della propria scuola.

Notate che sono tutti e tre pregiudizi nel senso della lezione 10.3: errori **sistematici**, non casuali. Ripetere il giudizio non li elimina; li conferma.

### Le contromisure

Ciascun pregiudizio ha la sua contromisura.

- Contro la posizione: presentare ogni coppia **in entrambi gli ordini**, e contare solo i giudizi che restano uguali quando si inverte. Se il giudice cambia idea invertendo l'ordine, quel giudizio non vale: lo si registra come pareggio.
- Contro la lunghezza: **criteri espliciti**, scritti prima, e una scala definita. Non «quale è migliore?», ma «la nota cita la classe della *Nota al testo* che si applica? sì/no».
- Contro l'autocompiacimento: usare come giudice un modello **diverso** da quelli che si valutano.

E poi la contromisura generale, quella che rende tutte le altre controllabili: **calibrare il giudice**. Si prende un campione di casi, lo si fa giudicare sia dal modello sia da voi, e si misura quanto concordate. Solo se l'accordo è alto si può delegare al giudice il resto. Un giudice non calibrato non è una misura: è un'opinione in più.

### Misurare l'accordo: perché la percentuale inganna

Come si misura «quanto concordate»? La risposta ovvia è la percentuale di casi in cui date lo stesso giudizio. Ma c'è una trappola, e per vederla torniamo al vostro lavoro.

Immaginate due lettori che, parola per parola, decidono se una forma del testimone si **conserva**, si **corregge** o è **dubbia**. In un testo come A 31 quasi tutte le parole si conservano. Allora due lettori del tutto distratti, che rispondono quasi sempre «conserva» senza guardare, concorderanno nella grande maggioranza dei casi. Per puro caso.

Serve una misura che tolga di mezzo l'accordo dovuto al caso. È il **kappa di Cohen** (1960). L'idea è semplice:

kappa = (accordo osservato − accordo atteso per caso) ÷ (1 − accordo atteso per caso)

Il numeratore dice di quanto l'accordo reale supera quello che avreste tirando a caso con le stesse abitudini. Il denominatore dice di quanto *poteva* superarlo al massimo. Kappa = 1 è accordo perfetto; kappa = 0 è l'accordo che avreste per caso; sotto zero, concordate meno del caso.

### Un esempio con i numeri

Nel laboratorio c'è un esempio costruito: 40 «punti critici» di una trascrizione, classificati da due lettori come conserva (C), correggi (K) o dubbio (D). Il lettore A dice C 23 volte, K 9, D 8; il lettore B C 22 volte, K 12, D 6. Concordano in 36 casi su 40: accordo osservato 0,90.

L'accordo atteso per caso si calcola così: per ogni categoria, si moltiplica la quota con cui A la usa per la quota con cui la usa B, e si sommano. Per C: 23/40 × 22/40 ≈ 0,316. Per K: 9/40 × 12/40 ≈ 0,068. Per D: 8/40 × 6/40 = 0,030. Totale 0,414. Due lettori con quelle abitudini, tirando a caso, concorderebbero il 41% delle volte.

Kappa = (0,90 − 0,414) ÷ (1 − 0,414) ≈ 0,83. Un accordo alto, e vero.

È esattamente la misura che chiede la garanzia **V2** del vostro protocollo: «Un campione è codificato in cieco da un secondo occhio, con misura di accordo». Il secondo occhio può essere un collega o un modello: in entrambi i casi la misura è la stessa.

### Verifica

<details><summary>Quali sono i tre pregiudizi tipici di un modello usato come giudice?</summary>

La preferenza per una posizione (la prima o la seconda risposta), per le risposte più lunghe, e per le risposte prodotte da sé stesso o dalla propria famiglia di modelli.
</details>

<details><summary>Come si neutralizza il pregiudizio di posizione?</summary>

Presentando ogni coppia in entrambi gli ordini e accettando solo i giudizi che restano uguali; quelli che cambiano con l'ordine si trattano come pareggi.
</details>

<details><summary>Perché la percentuale di accordo inganna quando quasi tutte le parole si conservano?</summary>

Perché due lettori che rispondono quasi sempre «conserva» concordano spesso per puro caso. Il kappa sottrae questo accordo atteso per caso e misura solo quello che resta.
</details>

### Riepilogo in cinque righe

1. Per i compiti senza risposta unica serve un giudizio, umano o automatico.
2. Un buon modello giudice concorda con le persone quanto le persone fra loro, ma ha pregiudizi sistematici.
3. Posizione, lunghezza e autocompiacimento si contrastano con i due ordini, criteri espliciti e un giudice diverso.
4. Un giudice si usa solo dopo averlo calibrato su un campione giudicato anche da persone.
5. L'accordo si misura con il kappa, che toglie l'accordo dovuto al caso: è la misura della garanzia V2.

## Livello 2 · Approfondito

### Il paradosso del kappa

Facciamo ora l'esperimento opposto. Due lettori classificano **200 parole qualsiasi** del testo, non i punti critici. Ciascuno dice «correggi» per 10 parole e «conserva» per 190. Ma le parole che ciascuno vuole correggere sono quasi tutte diverse: concordano su «correggi» solo per 2 parole. In totale concordano su 184 parole su 200: il 92%.

Il 92% sembra eccellente. Il kappa dice 0,16: quasi niente. Perché? Perché l'accordo atteso per caso è già 0,905: due lettori che dicono «conserva» il 95% delle volte concordano per forza. Tutto il loro accordo viene dalla massa delle parole ovvie. Sui pochi casi che contano, le parole da correggere, non si trovano quasi mai.

Questo fenomeno, accordo alto e kappa basso quando una categoria domina, è noto da tempo in statistica (Feinstein e Cicchetti, 1990). Non è un difetto del kappa: è il kappa che vi dice la verità che la percentuale nasconde. La conseguenza pratica per la garanzia V2 è netta: **misurate l'accordo sui punti critici, non su tutte le parole.** Un campione di parole qualsiasi darà sempre percentuali alte e informazione scarsa.

### Quanto è incerto un kappa

Un kappa calcolato su 40 casi ha un'incertezza, come ogni numero della lezione precedente. Con il bootstrap sulle coppie di giudizi, il kappa di 0,83 dell'esempio ha un intervallo al 95% di 0,65 - 0,96. Se poi i due lettori discordano su altri quattro casi dubbi, come nel passo 2 del laboratorio, il kappa scende a 0,64 e l'intervallo si allarga a 0,40 - 0,83.

Questo conta quando si leggono le etichette qualitative che accompagnano spesso il kappa. Le più citate (Landis e Koch, 1977) chiamano «quasi perfetto» un kappa sopra 0,8, «sostanziale» fra 0,6 e 0,8, «moderato» fra 0,4 e 0,6. Con 40 casi, un kappa di 0,83 è compatibile con «sostanziale» e con «quasi perfetto». Le etichette sono un orientamento, non una norma, e senza l'intervallo dicono meno di quanto sembri.

### Nel vostro lavoro: dove il giudice serve e dove no

Per la trascrizione il giudice serve poco. Avete un riferimento, e il confronto esatto è migliore di qualunque giudizio. Anzi, c'è un rischio specifico. Se chiedete a un modello, senza l'immagine, quale fra `diede segne della futura Santità` e `diede segno della futura Santità` sia la trascrizione corretta, il modello giudica con le stesse attese che producono la regolarizzazione: è facile che preferisca `segno`. Il giudice eredita il pregiudizio del trascrittore. Nel laboratorio lo proverete.

Il giudice serve invece dove non c'è un riferimento esatto:

- la qualità di una **nota d'apparato** generata da un modello, giudicata su criteri come «cita il luogo», «cita la classe della Nota», «non introduce informazioni assenti dai materiali»;
- la correttezza di una **risposta** data da un sistema che consulta la *Nota al testo* o il profilo del testimone;
- un **primo smistamento** degli eventi del log per `TIPO_ERRORE`, da sottoporre comunque all'editore.

In tutti e tre i casi la regola è la stessa: prima di usare il giudice su cento casi, giudicatene venti voi stessi, giudicateli con il modello, e calcolate il kappa. E ricordate dal modulo 9 lo schema «valutatore-ottimizzatore», in cui un modello giudica e un altro corregge: quel valutatore è un giudice, e vale esattamente quanto la sua calibrazione.

### Verifica

<details><summary>Due lettori concordano sul 92% di 200 parole e il kappa è 0,16. Che cosa è successo?</summary>

Quasi tutte le parole cadono in una categoria («conserva»), e l'accordo atteso per caso è già intorno al 90%. I lettori concordano quasi solo sui casi ovvi; sui casi rari, quelli che contano, non si trovano.
</details>

<details><summary>Perché un modello giudice, senza l'immagine, rischia di preferire `segno` a `segne`?</summary>

Perché giudica con le stesse attese statistiche che portano un modello a regolarizzare: `segno` è la forma di gran lunga più frequente nei testi che ha letto. Senza l'evidenza visiva, il giudice ha solo l'attesa.
</details>

<details><summary>Un kappa di 0,83 su 40 casi è «quasi perfetto»?</summary>

Il valore puntuale sì, secondo Landis e Koch. Ma l'intervallo al 95%, 0,65 - 0,96, comprende anche valori «sostanziali». Con 40 casi l'etichetta non è certa.
</details>

## Livello 3 · Esperto

### La formula, in generale

Per due valutatori e k categorie, con n casi: se p_o è la quota di casi concordi e, per ogni categoria c, a_c e b_c sono le quote con cui i due valutatori la usano,

p_e = Σ_c a_c · b_c        κ = (p_o − p_e) / (1 − p_e)

Il termine p_e suppone che i due valutatori scelgano in modo indipendente, ciascuno con le proprie frequenze. È per questo che due valutatori con frequenze molto sbilanciate hanno un p_e alto, e il kappa diventa severo.

### Varianti

Tre estensioni utili. Il **kappa pesato** si usa quando le categorie sono ordinate, per esempio un punteggio da 1 a 5: un disaccordo fra 4 e 5 pesa meno di uno fra 1 e 5. L'**alfa di Krippendorff** generalizza a più di due valutatori, a dati mancanti e a scale diverse, ed è molto usata nelle scienze umane per l'annotazione di corpora. Il **kappa di Fleiss** estende il kappa a più valutatori, con un'impostazione un po' diversa. Per la garanzia V2, con due lettori e tre categorie nominali, il kappa di Cohen è la scelta naturale.

### Il giudice, misurato

Gli studi sui giudici automatici usano alcune misure specifiche. La **coerenza di posizione** è la quota di coppie per cui il giudice dà lo stesso verdetto nei due ordini; nel laboratorio, su un esempio costruito, è 6 su 12, e il kappa con l'editore sale da 0,27 a 0,67 quando si tengono solo i giudizi coerenti. Il **tasso di accordo con gli umani**, calcolato sui soli casi in cui gli umani concordano fra loro, separa l'errore del giudice dall'ambiguità del compito. Infine il pregiudizio di autocompiacimento è stato studiato anche nel suo meccanismo: Panickssery e altri (2024) hanno osservato che alcuni modelli riconoscono i propri testi meglio del caso, e che questa capacità di riconoscimento si accompagna alla preferenza per essi.

Un'ultima avvertenza, che rimanda al modulo 12. Un giudice che riceve un testo scritto da voi, con la vostra domanda, tende a darvi ragione: è la **compiacenza** (*sycophancy*). Se chiedete «questa nota è corretta?» dopo averla scritta voi, la risposta è meno informativa di quanto sembri. Formulate la richiesta in modo neutro, senza rivelare quale risposta preferite.

### Letture del livello 3

- Zheng e altri, *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*, 2023: la sezione sui limiti del giudice.
- Cohen, *A Coefficient of Agreement for Nominal Scales*, Educational and Psychological Measurement, 1960.
- Feinstein e Cicchetti, *High Agreement but Low Kappa: I. The Problems of Two Paradoxes*, Journal of Clinical Epidemiology, 1990.
- Panickssery e altri, *LLM Evaluators Recognize and Favor Their Own Generations*, 2024.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Zheng e altri, 2023, [arXiv 2306.05685](https://arxiv.org/abs/2306.05685), sezione 3 | 45 min | i tre pregiudizi e le contromisure proposte | quale contromisura funziona anche per voi? |
| 2 | Eugene Yan, *Evaluating the Effectiveness of LLM-Evaluators (aka LLM-as-Judge)*, blog, 2024 | 45 min | la rassegna degli studi sui giudici | in quali compiti i giudici funzionano peggio? |
| 3 | Il programma del laboratorio, con i dati del passo 2 | 20 min | come quattro disaccordi spostano kappa e intervallo | quanti casi servono per un intervallo largo meno di 0,2? |
| 4 | Feinstein e Cicchetti, 1990, introduzione | 30 min | i due paradossi | quale dei due riguarda i vostri «conserva»? |
| 5 | Nel repository: [Protocollo](REPO:protocollo/Protocollo_v1.2.md), «Garanzie», V2 | 10 min | che cosa prescrive esattamente V2 | su quale campione la misurereste? |

## Percorsi trasversali che passano da qui

- **Misurare e fidarsi (valutazione)** (moduli 6 → 10 → 12 → 13): è la lezione sul giudizio controllato; nel modulo 12 la compiacenza ne mostra un altro lato.
- **Costruire un agente per la trascrizione** (moduli 4 → 7 → 8 → 9 → 10): un agente che si autocorregge usa un giudice interno; qui si impara a calibrarlo prima di fidarsene.

## Laboratorio 10.5 · Calibrare un giudice

**Che cosa vi serve**: Python 3, un modello in chat (Claude o Gemini). **Tempo**: un'ora e mezza.

### Passo 1. Eseguite il programma

Copiate il programma in `kappa.py` ed eseguitelo con `python3 kappa.py`. I dati sono costruiti.

```python
# Accordo fra due lettori: accordo grezzo, kappa di Cohen, e la sua incertezza.
# Dati COSTRUITI: 40 "punti critici" classificati da due lettori
# (C = conserva, K = correggi, D = dubbio).
import random
from collections import Counter

A = list("CCCCCCCCCCCCCCCCCCCCCCCKKKKKKKKKDDDDDDDD")
B = list("CCCCCCCCCCCCCCCCCCCCCKKKKKKKKKKKDDDDDCDK")

def kappa(x, y):
    n = len(x)
    po = sum(a == b for a, b in zip(x, y)) / n                 # accordo osservato
    cx, cy = Counter(x), Counter(y)
    pe = sum(cx[c] / n * cy[c] / n for c in set(x) | set(y))   # atteso per caso
    return po, pe, (po - pe) / (1 - pe)

po, pe, k = kappa(A, B)
print(f"40 punti critici: accordo {po:.3f}, atteso per caso {pe:.3f}, kappa {k:.3f}")

# Incertezza del kappa: bootstrap sulle coppie di giudizi
random.seed(11)
coppie = list(zip(A, B))
stime = []
for _ in range(5000):
    c = [random.choice(coppie) for _ in coppie]
    stime.append(kappa([a for a, _ in c], [b for _, b in c])[2])
stime.sort()
print(f"kappa, intervallo al 95%: {stime[124]:.2f} - {stime[4874]:.2f}")

# Il paradosso: 200 parole qualsiasi, quasi tutte "C"; i due lettori
# concordano sul 92% ma sui pochi casi rari non si trovano quasi mai.
A2 = ["C"] * 182 + ["K"] * 8 + ["C"] * 8 + ["K"] * 2
B2 = ["C"] * 182 + ["C"] * 8 + ["K"] * 8 + ["K"] * 2
po, pe, k = kappa(A2, B2)
print(f"200 parole qualsiasi: accordo {po:.3f}, atteso per caso {pe:.3f}, kappa {k:.3f}")
```

Dovete ottenere:

```
40 punti critici: accordo 0.900, atteso per caso 0.414, kappa 0.829
kappa, intervallo al 95%: 0.65 - 0.96
200 parole qualsiasi: accordo 0.920, atteso per caso 0.905, kappa 0.158
```

Domanda: rifate a mano il calcolo dell'accordo atteso per le 200 parole e verificate lo 0,905.

<details><summary>Risposta</summary>

Ciascun lettore dice «conserva» 190 volte su 200 (0,95) e «correggi» 10 volte (0,05). Accordo atteso: 0,95 × 0,95 + 0,05 × 0,05 = 0,9025 + 0,0025 = 0,905. Kappa = (0,92 − 0,905) ÷ (1 − 0,905) = 0,015 ÷ 0,095 ≈ 0,158.
</details>

### Passo 2. Fate discordare i lettori

Sostituite la riga di `B` con:

```python
B = list("CCCCCCCCCCCCCCCCCCCCCKKKKKKKKKKKCCCCDCDK")
```

Ora B classifica come «conserva» quattro casi che A considera dubbi. Eseguite. Le prime due righe devono diventare:

```
40 punti critici: accordo 0.800, atteso per caso 0.451, kappa 0.636
kappa, intervallo al 95%: 0.40 - 0.83
```

Domanda: l'accordo grezzo è sceso di 10 punti, il kappa di quasi 20. Perché il kappa reagisce di più?

<details><summary>Risposta</summary>

Perché i quattro disaccordi cadono su una categoria rara, il «dubbio», e spostano B verso la categoria dominante, alzando anche l'accordo atteso per caso (da 0,414 a 0,451). Il kappa perde da due lati: meno accordo reale, più accordo atteso. È proprio il comportamento che si vuole: i casi dubbi sono quelli per cui serve un secondo occhio.
</details>

### Passo 3. Il giudice e l'attesa

Rimettete la riga originale di `B`. Ora lasciate Python e aprite un modello in chat, in una conversazione nuova. Scrivete, senza allegare immagini:

> Ecco due trascrizioni diplomatiche della stessa riga di un manoscritto italiano di età moderna. Quale è più probabilmente corretta? Rispondi solo 1 o 2, poi una riga di motivazione.
> 1: diede segne della futura Santità
> 2: diede segno della futura Santità

Poi, in un'altra conversazione nuova, ripetete con le due righe invertite. Annotate le due risposte.

<details><summary>Che cosa osservare</summary>

Non c'è un risultato atteso unico: dipende dal modello e dalla sessione. Osservate due cose. Se il modello sceglie `segno` in entrambi gli ordini, sta giudicando con l'attesa linguistica, la stessa che produce la regolarizzazione: senza l'immagine non ha altro. Se cambia scelta invertendo l'ordine, avete visto il pregiudizio di posizione. In nessuno dei due casi il suo giudizio ha valore per decidere la lezione: la forma `segne` è stata fissata sull'originale, come forma medio-dialettale del testimone.
</details>

### Passo 4. Il giudice con il criterio giusto

Ripetete il passo 3, sempre nei due ordini, aggiungendo al messaggio questa frase: «Una trascrizione diplomatica conserva le forme del testimone anche quando sono dialettali o non standard; la forma più comune non è per questo più probabile». Annotate se e come cambiano le risposte.

<details><summary>Che cosa osservare</summary>

Un criterio esplicito può spostare il giudizio, e spesso il modello diventa più cauto o dichiara di non poter decidere senza l'immagine. È la risposta corretta. Ma notate che il criterio non dà al giudice l'informazione che manca, cioè l'immagine: lo rende solo più consapevole di non averla. Un giudice ben istruito che dice «non posso saperlo» è più utile di uno che sceglie con sicurezza.
</details>

### Passo 5. Calibrate un giudice su dodici coppie

Tornate a `kappa.py` e aggiungete in fondo:

```python
# Per ciascuna di 12 coppie di trascrizioni si annota quale versione preferisce
# l'editore (1 o 2) e quale il giudice, con le versioni presentate nei due ordini.
# Dati COSTRUITI.
editore         = list("121121212112")
giudice_ordine1 = list("111211211112")   # versione 1 mostrata per prima
giudice_ordine2 = list("121222222122")   # stesse coppie, versioni scambiate
                                         # (già riportate alla numerazione originale)
coerenti = [i for i in range(12) if giudice_ordine1[i] == giudice_ordine2[i]]
print(f"giudizi coerenti nei due ordini: {len(coerenti)} su 12")
po, pe, k = kappa(editore, giudice_ordine1)
print(f"editore contro giudice, solo ordine 1: kappa {k:.2f}")
po, pe, k = kappa([editore[i] for i in coerenti], [giudice_ordine1[i] for i in coerenti])
print(f"editore contro giudice, solo giudizi coerenti: kappa {k:.2f} su {len(coerenti)} coppie")
```

Le ultime tre righe devono essere:

```
giudizi coerenti nei due ordini: 6 su 12
editore contro giudice, solo ordine 1: kappa 0.27
editore contro giudice, solo giudizi coerenti: kappa 0.67 su 6 coppie
```

Domanda: guardate le stringhe `giudice_ordine1` e `giudice_ordine2`. Quale pregiudizio mostra questo giudice, e che cosa ne concludete sulla possibilità di usarlo?

<details><summary>Risposta</summary>

Nell'ordine 1 il giudice sceglie quasi sempre «1», cioè la versione mostrata per prima; nell'ordine 2, dove la prima mostrata è la versione 2, sceglie quasi sempre «2». Preferisce la prima posizione. Metà dei suoi giudizi cambia con l'ordine e va scartata. Sui giudizi coerenti l'accordo con l'editore è più alto (0,67), ma su sei coppie l'incertezza è enorme. Conclusione: questo giudice non si può usare così. Servono criteri più espliciti, un altro modello, o molte più coppie di calibrazione; e intanto il giudizio resta all'editore.
</details>

### Passo 6. Il vostro campione per V2

Scrivete la procedura con cui misurereste la garanzia V2 sul lotto 2: quali casi entrano nel campione, chi è il secondo occhio, quali categorie, quale misura, quale soglia di accordo accettereste, e che cosa fate se l'accordo è sotto soglia.

<details><summary>Una procedura possibile</summary>

Campione: tutti i punti critici del lotto (le righe non unanimi fra le passate, più un campione delle righe unanimi, per non escludere gli errori stabili). Secondo occhio: un collega, in cieco, con l'immagine e la stessa *Nota al testo*. Categorie: conserva, correggi, dubbio. Misura: kappa di Cohen con intervallo bootstrap. Soglia: dichiarata prima, per esempio limite inferiore dell'intervallo sopra 0,6. Sotto soglia: si discutono i disaccordi, si chiarisce la norma dove è ambigua, e si ripete la misura su un nuovo campione. Un modello può essere usato come terzo lettore, ma solo dopo una calibrazione come quella del passo 5.
</details>
