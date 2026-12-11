# Lezione 5.1 · Prevedere la parola successiva: l'obiettivo del pre-addestramento

**Parte**: Modulo 5 · Addestrare un LLM · lezione 1 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, un'ora · laboratorio, un'ora
**Percorsi**: P5, P1

## Dove eravamo rimasti

Nel modulo 4 abbiamo montato il transformer pezzo per pezzo: i token diventano vettori, l'attenzione fa guardare ogni token ai precedenti, gli strati si impilano, e alla fine esce una distribuzione di probabilità sul token successivo. Ma c'era un'ipotesi nascosta in tutte quelle lezioni. Le tabelle di numeri, le matrici delle query, delle chiavi, dei valori, le abbiamo sempre supposte «già apprese». Appena costruito, un transformer ha numeri casuali, e se lo fate parlare produce sillabe a caso.

Questo modulo racconta come si passa da quei numeri casuali a un assistente che segue istruzioni, ragiona per passi e, qualche volta, inventa con grande sicurezza. Sono sei lezioni, una per fase. Oggi cominciamo dalla prima e dalla più grande, il **pre-addestramento** (*pre-training*), e da una sola domanda: che cosa gli chiediamo, esattamente, di imparare?

Vi anticipo la risposta, perché è sorprendente nella sua povertà. Gli chiediamo una cosa sola: indovinare la parola che viene dopo. Tutto il resto viene da lì.

## Livello 1 · Essenziale

### Un gioco che conoscete già

Cominciamo con un gioco. Leggete l'inizio di una riga di c. 4r di A 31, e fermatevi prima dell'ultima parola:

> «dice come nelli primi anni della sua infancia diede ...»

Che parola vi aspettate? Quasi certamente *segno*, oppure *segni*. «Diede segni della futura santità» è una frase che avete letto cento volte nelle vite di santi. Adesso guardate il manoscritto: la scrivente ha scritto `segne`. La vostra previsione era ragionevole, ed era sbagliata.

Fermiamoci qui un momento, perché in questo piccolo gioco c'è già tutto il pre-addestramento. Voi avete fatto una **previsione**: non una sola parola, ma una specie di classifica, con *segno* in testa, *segni* subito dopo, e `segne` così in basso che forse non vi era nemmeno venuta in mente. Poi avete visto la **parola vera**. E se foste un modello in addestramento, a questo punto succederebbe una terza cosa: correggereste un poco la vostra classifica, in modo che la prossima volta `segne` vi sorprenda meno.

Questo gioco ha un nome illustre. Claude Shannon, il fondatore della teoria dell'informazione, lo faceva fare a dei volontari nel 1951 per misurare quanto è prevedibile l'inglese scritto. Settant'anni dopo, è diventato il modo in cui si addestrano i modelli linguistici.

### L'unica domanda

Ecco dunque che cosa succede durante il pre-addestramento. Si prende un'enorme quantità di testo: pagine web filtrate, libri, articoli, codice, documenti in molte lingue. Lo si taglia in sequenze di qualche migliaio di token. E per ogni posizione di ogni sequenza si fa al modello sempre la stessa domanda: **dato tutto quello che viene prima, qual è il token successivo?**

Il modello non risponde con un token. Risponde, come abbiamo visto nel modulo 4, con una distribuzione di probabilità su tutto il vocabolario: tanto a *segno*, tanto a *segni*, un poco a `segne`, quasi niente a *tavolo*. Poi si guarda il token che c'era davvero nel testo, e si dà un voto alla previsione.

Notate che cosa manca in questa procedura: nessuno ha scritto etichette. Nel modulo 1 avevamo visto che per imparare da esempi servono coppie domanda e risposta. Qui le risposte sono già nel testo: la risposta giusta per la posizione 10 è semplicemente il token 11. Per questo si dice che il pre-addestramento è **autosupervisionato** (*self-supervised*). È il motivo per cui si può addestrare su migliaia di miliardi di token: nessun essere umano deve preparare le risposte.

### Come si dà un voto a una previsione

Il voto deve dire quanto la previsione era buona. L'idea è semplicissima: si guarda **quanta probabilità il modello aveva dato al token vero**. Tanta, bene. Poca, male.

Per ragioni che vediamo al livello 2, non si usa la probabilità così com'è ma il suo logaritmo, cambiato di segno. Questa quantità si chiama **entropia incrociata** (*cross-entropy*), ed è la perdita del pre-addestramento. Non vi spaventi il nome: guardate i numeri.

| probabilità data al token vero | perdita (−ln p) |
|---|---|
| 0,9 | 0,11 |
| 0,5 | 0,69 |
| 0,25 | 1,39 |
| 0,044 | 3,11 |
| 0,001 | 6,91 |

Se il modello era quasi sicuro della parola giusta, la perdita è quasi zero. Se le dava una probabilità su mille, la perdita è grande. E se le avesse dato zero? La perdita sarebbe infinita. Tenete a mente questo ultimo caso, ci torniamo nella lezione 5.2.

### Un passo di addestramento, visto da vicino

Nel laboratorio di oggi c'è un programma che fa esattamente questo, in miniatura. C'è un solo contesto, «diede ...», e cinque candidati. Le probabilità di partenza le ho scelte io, per imitare un modello che ha letto molto italiano moderno:

| | segno | segni | segne | segnale | sogno |
|---|---|---|---|---|---|
| prima | 54,1% | 24,3% | **4,4%** | 9,9% | 7,3% |

Il token vero è `segne`, che riceve il 4,4%. La perdita è 3,11: un voto pessimo. Ora il programma fa un passo di addestramento, con la discesa del gradiente che conoscete dal modulo 1: sposta di poco i numeri interni del modello nella direzione che abbassa la perdita. Dopo un passo `segne` è all'8,3%. Dopo cinque passi è al 43,5%, e la perdita è scesa a 0,83.

| | segno | segni | segne | segnale | sogno |
|---|---|---|---|---|---|
| dopo cinque passi | 23,4% | 16,6% | **43,5%** | 9,2% | 7,3% |

Guardate bene la tabella. Che cosa è successo a *segno*? È sceso dal 54% al 23%. Nessuno ha detto al modello «*segno* è sbagliato». Gli abbiamo detto soltanto «alza `segne`». Ma le probabilità devono sommare a cento, e quindi alzare la parola vera significa, automaticamente, togliere spazio a tutte le altre. Ogni passo di addestramento è un piccolo spostamento di fiducia: verso ciò che c'era, via da ciò che non c'era.

### Miliardi di volte

Ora moltiplicate. Il nostro programma ha fatto cinque passi su un esempio. Un modello vero fa la stessa cosa su ogni posizione di ogni sequenza: una sequenza di quattromila token fornisce quattromila esempi in un colpo solo, perché la maschera causale (lezione 4.2) permette di calcolare tutte le previsioni insieme senza che nessuna guardi il futuro. E le sequenze sono miliardi.

C'è però una differenza decisiva rispetto al nostro giocattolo. Nel giocattolo c'era un solo esempio, e il modello poteva imparare `segne` senza fare torto a nessuno. Nel mondo vero, dopo «diede» il modello incontra *segno* moltissime volte e `segne` quasi mai. Ogni volta che incontra *segno*, viene spinto verso *segno*. Ogni volta che incontra `segne`, viene spinto verso `segne`. Chi vince?

### Che cosa ne viene fuori: le frequenze

Il laboratorio vi fa fare l'esperimento. Al posto di un esempio solo, diamo al modello un piccolo corpus: cento occorrenze di «diede ...», di cui 95 con *segno*, 3 con *segni*, 2 con `segne`. Lo addestriamo a lungo. Alla fine il modello assegna:

| | segno | segni | segne |
|---|---|---|---|
| dopo l'addestramento sul corpus | 95,0% | 3,0% | 2,0% |

Esattamente le frequenze del corpus. Non è una coincidenza, è un teorema, e lo vediamo al livello 3: **il modello che minimizza l'entropia incrociata è quello che riproduce le frequenze dei dati**. Non quello che dice il vero, non quello che rispetta il manoscritto: quello che rispecchia il testo su cui è stato addestrato.

Ecco perché questa lezione è il punto di partenza di tutto il percorso sulla regolarizzazione. Quando un modello, davanti a c. 4r, scrive *segno* invece di `segne`, non sta sbagliando l'obiettivo per cui è stato addestrato. Lo sta rispettando. Gli è stato chiesto di prevedere ciò che di solito segue «diede», e di solito segue *segno*.

### Verifica

<details><summary>Perché il pre-addestramento non ha bisogno di etichette scritte da persone?</summary>

Perché la risposta giusta per ogni posizione è già nel testo: è il token successivo. Basta il testo stesso a fornire domande e risposte. Per questo si dice autosupervisionato, e per questo si può addestrare su quantità enormi di dati.
</details>

<details><summary>Un modello dà il 50% al token vero, un altro il 5%. Quale ha la perdita più alta, e di quanto, circa?</summary>

Il secondo. −ln 0,5 ≈ 0,69, −ln 0,05 ≈ 3,0. La perdita del secondo è più di quattro volte quella del primo.
</details>

<details><summary>Nell'esperimento del corpus, perché il modello finisce per dare il 2% a `segne` anche se `segne` è la forma del testimone?</summary>

Perché l'obiettivo premia la corrispondenza con le frequenze dei dati. Nel corpus `segne` compare 2 volte su 100, e il modello che minimizza la perdita su quel corpus gli assegna proprio il 2%.
</details>

### Riepilogo in cinque righe

1. Il pre-addestramento fa al modello una sola domanda: qual è il token successivo?
2. Le risposte sono già nel testo, quindi non servono etichette: è apprendimento autosupervisionato.
3. La perdita è l'entropia incrociata, −ln della probabilità data al token vero.
4. Ogni passo alza la probabilità del token vero e, di conseguenza, abbassa quella degli altri.
5. Il modello che minimizza questa perdita riproduce le frequenze dei dati, non la verità del singolo testimone.

## Livello 2 · Approfondito

### Il primo passo, fatto a mano

Al livello 1 vi ho dato i risultati. Adesso guardiamo da dove vengono. Il modello non tiene le probabilità direttamente: tiene cinque numeri grezzi, i **logit**, uno per candidato, e la softmax (lezione 4.2) li trasforma in percentuali. Nel programma i logit di partenza sono 2,0 per *segno*, 1,2 per *segni*, −0,5 per `segne`, 0,3 per *segnale*, 0,0 per *sogno*.

La retropropagazione, nel modulo 2, ci aveva insegnato a calcolare il gradiente di una perdita rispetto a ogni numero del modello. Per l'entropia incrociata dopo una softmax il risultato è di una semplicità commovente:

- per il token vero il gradiente è **p − 1**;
- per ogni altro token è **p**.

Per `segne`: 0,044 − 1 = −0,956. Per *segno*: 0,541. Il passo di discesa sottrae al logit il gradiente moltiplicato per il tasso di apprendimento, qui 0,5. Quindi il logit di `segne` passa da −0,5 a −0,5 + 0,478 = −0,02, e quello di *segno* da 2,0 a 2,0 − 0,27 = 1,73. Applicate di nuovo la softmax e trovate l'8,3% del primo passo.

Notate la proporzione: *segno* viene abbassato in misura della probabilità che aveva. Il candidato su cui il modello puntava di più è quello che paga di più l'errore. È un meccanismo equo, e anche molto efficiente: la correzione va dove serve.

### Perché proprio il logaritmo

Avremmo potuto usare come perdita 1 − p, la probabilità mancata. Perché il logaritmo? Le ragioni sono tre, e vale la pena conoscerle.

La prima è che una frase è una catena di previsioni. La probabilità che il modello dà a tutta la frase «diede segne della futura» è il prodotto delle probabilità di ogni token, dato il precedente. I prodotti di tanti numeri piccoli diventano microscopici e scomodi da maneggiare; il logaritmo trasforma il prodotto in una somma, e la perdita di una frase diventa la somma delle perdite dei suoi token.

La seconda è che il logaritmo **punisce molto la sicurezza sbagliata**. Passare dal 50% al 40% sul token vero costa poco; passare dall'1% allo 0,1% costa quasi quanto passare dal 100% al 10%. Un modello che dà probabilità quasi nulla a qualcosa che poi accade viene colpito duramente. È questo che spinge i modelli a non escludere mai del tutto le forme rare, e che rende la lisciatura della lezione 5.2 indispensabile.

La terza è teorica, e la vediamo al livello 3: con il logaritmo il minimo della perdita cade esattamente sulle frequenze vere dei dati. Con 1 − p no: un modello premiato con 1 − p imparerebbe a mettere tutto sul candidato più frequente, e `segne` scenderebbe a zero.

### La velocità di apprendimento

Nel laboratorio proverete a cambiare il tasso di apprendimento. Con 0,05 dopo cinque passi `segne` arriva appena al 6,1%; con 2,0 arriva al 91,6%; con 10 arriva al 100% già al primo passo. Sembra la scelta migliore, e non lo è. Con un solo esempio, un passo enorme significa «impara a memoria questo esempio e dimentica il resto». Con miliardi di esempi diversi, passi troppo grandi fanno oscillare il modello da un esempio all'altro senza che converga. I modelli veri usano passi piccoli, che crescono all'inizio e calano verso la fine dell'addestramento secondo un programma prestabilito.

### Una cifra media, e che cosa vuol dire

Quando leggete che un modello ha «perdita 2,0» o «perdita 1,8», si tratta della media dell'entropia incrociata su tutti i token di un testo di prova. Un numero come 2,0 significa che, in media, il modello dava al token vero una probabilità di circa e^−2,0, cioè circa il 13%. Non sembra molto. Ma ricordate che è una media fra token facilissimi, come la *u* dopo la *q*, e token davvero imprevedibili, come il nome proprio che apre una frase. Nella prossima lezione trasformeremo questo numero in una grandezza più intuitiva, la perplessità.

### Nel vostro lavoro: chi decide qual è il «token vero»

Ecco il punto su cui vale la pena fermarsi. Nel pre-addestramento il token vero è sempre e soltanto ciò che c'era nel testo di addestramento. Se il corpus contiene un'edizione moderna della vita di una monaca palermitana, con le grafie normalizzate, allora per il modello il token vero dopo «diede» è *segno*, e `segne` è un errore da cui allontanarsi. Il modello non ha modo di sapere che esiste un manoscritto in cui la forma vergata è un'altra.

Per questo la R9 del [Prompt A](REPO:prompts/prompt-A-diplomatica.md) dice «La forma attesa non è la forma scritta», e cita proprio `segne`, `mesa`, `Colleggio`, `perficione`. È una regola scritta contro l'obiettivo di pre-addestramento. Nelle [note editoriali](REPO:data/trascrizioni/A31_note-editoriali.md), all'unità cc. 3v-4r, Gemini scrive *segno* per `segne` in entrambe le passate, e tutte e quattro le passate dei due modelli scrivono `fù` dove il testimone ha `fu`. In nessuno dei due casi il modello era incerto. Era coerente con ciò che ha imparato.

### Verifica

<details><summary>Qual è il gradiente della perdita rispetto al logit del token vero, e perché è sempre negativo?</summary>

È p − 1. Poiché p è al massimo 1, il valore è sempre minore o uguale a zero: la discesa del gradiente alza quindi sempre il logit del token vero, tanto più quanto più p era piccola.
</details>

<details><summary>Perché con la perdita 1 − p il modello imparerebbe a dare zero a `segne`?</summary>

Perché con 1 − p conviene mettere tutta la probabilità sul candidato più frequente: la perdita media è minima quando si scommette tutto sulla maggioranza. Il logaritmo invece punisce così tanto le probabilità vicine a zero sul token vero che il minimo si ottiene riproducendo le frequenze.
</details>

<details><summary>Una perdita media di 2,0 vuol dire che il modello sbaglia spesso?</summary>

Vuol dire che, in media geometrica, dà al token vero circa il 13%. Ma è una media fra token prevedibilissimi e token quasi imprevedibili: non dice da sola quanto sarà accurato su un compito preciso come la trascrizione.
</details>

## Livello 3 · Esperto

### La formula

Per una sequenza di token x₁ … x_T, con z_t il vettore dei logit prodotto alla posizione t e p_t = softmax(z_t), la perdita di pre-addestramento è

L = −(1/T) · Σ_t ln p_t(x_t | x₁ … x_{t−1})

Il gradiente rispetto ai logit di una posizione è

∂L/∂z_t,k = (1/T) · ( p_t,k − 1[k = x_t] )

dove 1[·] vale 1 se la condizione è vera e 0 altrimenti. È la regola del livello 2, divisa per T. Il resto del gradiente, verso le matrici di attenzione e degli MLP, si ottiene con la retropropagazione del modulo 2.

Nell'addestramento si usa sempre il testo vero come contesto, mai le previsioni del modello: alla posizione t il modello vede x₁ … x_{t−1} anche se avrebbe previsto altro. Si chiama in inglese *teacher forcing*, e ha una conseguenza che ritroveremo nel modulo 6: in generazione il modello si appoggia invece alle proprie uscite, e un errore iniziale entra nel contesto di tutto ciò che segue.

### Perché il minimo sono le frequenze

Sia P la distribuzione vera dei token dopo un certo contesto (le frequenze del corpus) e Q quella del modello. La perdita attesa è l'entropia incrociata

H(P, Q) = −Σ_k P(k) · ln Q(k)

che si scompone in

H(P, Q) = H(P) + KL(P ‖ Q)

dove H(P) = −Σ P ln P è l'entropia dei dati, che non dipende dal modello, e KL(P ‖ Q) = Σ P ln(P/Q) è la divergenza di Kullback-Leibler, che è sempre maggiore o uguale a zero e vale zero solo se Q = P. Dunque il minimo si raggiunge quando il modello coincide con le frequenze, e il valore minimo è H(P), l'**entropia irriducibile** dei dati. Nel corpus del laboratorio, 95, 3, 2, H(P) ≈ 0,23: nessun modello, per quanto grande, può fare meglio su quel corpus. E su `segne`, anche il modello perfetto ha perdita −ln 0,02 ≈ 3,9.

Questa scomposizione è il fondamento di tutto ciò che segue nel modulo. Le leggi di scala della lezione 5.3 hanno un termine costante proprio perché H(P) non si può abbattere. E la tendenza alla regolarizzazione non è un difetto di modelli piccoli o mal addestrati: è la proprietà del minimo stesso.

### Nat, bit e tokenizzatori

Con il logaritmo naturale la perdita si misura in *nat*; con il logaritmo in base 2, in bit (1 nat ≈ 1,44 bit). Ma attenzione ai confronti: una perdita per token dipende dal tokenizzatore (modulo 3). Un modello con token più lunghi ha più cose da indovinare in ogni token, e una perdita per token più alta, senza essere peggiore. Per confrontare modelli con vocabolari diversi si usano misure normalizzate per carattere o per byte, i *bit per byte*, che dividono l'informazione totale del testo per la sua lunghezza in byte.

### Letture del livello 3

- Claude E. Shannon, *Prediction and Entropy of Printed English*, «Bell System Technical Journal», 1951: il gioco della parola successiva, con persone vere.
- Ian Goodfellow, Yoshua Bengio, Aaron Courville, *Deep Learning*, MIT Press, 2016, capitolo 5 (stima di massima verosimiglianza ed entropia incrociata) e capitolo 6 (la softmax come unità di uscita).
- Alec Radford e altri, *Language Models are Unsupervised Multitask Learners*, OpenAI, 2019 (GPT-2): l'idea che un modello addestrato solo a prevedere il token successivo impari compiti che nessuno gli ha chiesto.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | 3Blue1Brown, *Large Language Models explained briefly* (YouTube, 2024) | 10 min | la parte sul pre-addestramento come «indovinare la parola dopo» | in che cosa il video semplifica rispetto a questa lezione? |
| 2 | Andrej Karpathy, *Deep Dive into LLMs like ChatGPT* (YouTube, 2025), la prima ora sul pre-addestramento | 60 min | dati, tokenizzazione, la perdita che scende durante l'addestramento | quanti token di contesto usa il suo esempio, e quanti esempi di addestramento ne ricava? |
| 3 | Andrej Karpathy, *The spelled-out intro to language modeling: building makemore* (YouTube, 2022), la parte sulla *negative log likelihood* | 45 min | come la verosimiglianza diventa perdita | perché anche lui passa dal prodotto delle probabilità alla somma dei logaritmi? |
| 4 | Shannon, 1951, le prime pagine | 30 min | l'esperimento delle lettere indovinate | che cosa corrisponde, nel suo esperimento, alla perdita di un modello? |
| 5 | Goodfellow, Bengio, Courville, *Deep Learning*, paragrafo 5.5 | 40 min | la massima verosimiglianza come minimizzazione della divergenza KL | ritrovate la scomposizione H(P, Q) = H(P) + KL del livello 3? |

## Percorsi trasversali che passano da qui

- **La matematica minima** (moduli 1 → 2 → 4 → 5): qui logaritmo, softmax e gradiente si incontrano nella perdita più importante dell'intero corso; il gradiente p − 1 è la retropropagazione del modulo 2 nella sua forma più semplice.
- **Capire perché il modello regolarizza e allucina** (moduli 3 → 4 → 5 → 6 → 12): questa lezione dà la causa prima. Il modello che minimizza la perdita riproduce le frequenze dei dati, e dopo «diede» la frequenza dice *segno*.

## Laboratorio 5.1 · Addestrare un modello di cinque parole

**Che cosa vi serve**: Python 3, nient'altro. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Copiate il programma in un file `perdita.py` ed eseguitelo con `python3 perdita.py`.

```python
# Il pre-addestramento in miniatura: un solo contesto, cinque candidati,
# e la discesa del gradiente che alza la probabilita' del token vero.
import math

candidati = ["segno", "segni", "segne", "segnale", "sogno"]
logit = [2.0, 1.2, -0.5, 0.3, 0.0]     # punteggi grezzi iniziali (inventati)
vero = "segne"                          # cio' che il testimone scrive davvero (c. 4r)
passo = 0.5                             # tasso di apprendimento

def softmax(v):
    m = max(v); e = [math.exp(x - m) for x in v]; s = sum(e)
    return [x / s for x in e]

def mostra(titolo, p):
    print(titolo)
    for c, x in zip(candidati, p):
        print(f"   {c:8s} {x:6.1%}")

p = softmax(logit)
mostra("Contesto: «diede ...»  (prima dell'addestramento)", p)
i = candidati.index(vero)
print(f"perdita = -ln P({vero}) = -ln {p[i]:.3f} = {-math.log(p[i]):.2f}\n")

for t in range(1, 6):
    p = softmax(logit)
    # gradiente dell'entropia incrociata rispetto ai logit: p - 1 sul vero, p altrove
    grad = [pk - (1 if k == i else 0) for k, pk in enumerate(p)]
    logit = [l - passo * g for l, g in zip(logit, grad)]
    p = softmax(logit)
    print(f"passo {t}: P({vero}) = {p[i]:5.1%}   perdita = {-math.log(p[i]):.2f}")

mostra("\nDopo cinque passi:", softmax(logit))
```

Dovete ottenere esattamente questo:

```
Contesto: «diede ...»  (prima dell'addestramento)
   segno     54.1%
   segni     24.3%
   segne      4.4%
   segnale    9.9%
   sogno      7.3%
perdita = -ln P(segne) = -ln 0.044 = 3.11

passo 1: P(segne) =  8.3%   perdita = 2.49
passo 2: P(segne) = 14.4%   perdita = 1.94
passo 3: P(segne) = 23.0%   perdita = 1.47
passo 4: P(segne) = 33.2%   perdita = 1.10
passo 5: P(segne) = 43.5%   perdita = 0.83

Dopo cinque passi:
   segno     23.4%
   segni     16.6%
   segne     43.5%
   segnale    9.2%
   sogno      7.3%
```

Domanda: *segno* è sceso dal 54,1% al 23,4%, *sogno* è rimasto al 7,3%. Perché il programma ha «punito» molto di più *segno*?

<details><summary>Risposta</summary>

Il gradiente di ogni candidato sbagliato è la sua probabilità p: chi aveva più probabilità viene abbassato di più. *Segno* era il favorito, quindi paga di più. *Sogno* scende anch'esso nei logit, ma poco, e la rinormalizzazione della softmax lo lascia quasi dov'era.
</details>

### Passo 2. Cambiate la velocità

Cambiate `passo = 0.5` in `passo = 0.05` ed eseguite. Poi provate `passo = 2.0`. Con 0,05 la riga del passo 5 deve essere `P(segne) =  6.1%   perdita = 2.80`; con 2,0 deve essere `P(segne) = 91.6%   perdita = 0.09`. Domanda: se il passo grande impara così in fretta, perché nei modelli veri si usano passi piccoli?

<details><summary>Risposta</summary>

Perché qui c'è un solo esempio, e impararlo a memoria non costa nulla. Con miliardi di esempi diversi e in parte contraddittori, passi grandi fanno saltare il modello verso l'ultimo esempio visto e lo allontanano da tutti gli altri: la perdita oscilla invece di scendere. Con `passo = 10.0`, provate, `segne` arriva al 100% al primo passo: è la memorizzazione allo stato puro.
</details>

### Passo 3. Cambiate il token vero

Rimettete `passo = 0.5`. Cambiate `vero = "segne"` in `vero = "segno"`. Ora la perdita iniziale è 0,61 (cioè −ln 0,541) e dopo cinque passi *segno* è al 78,5%, la riga del passo 5 deve dire `P(segno) = 78.5%   perdita = 0.24`. Domanda: in quale dei due casi il modello ha imparato di più, e perché?

<details><summary>Risposta</summary>

Ha imparato di più con `segne`: la perdita è scesa da 3,11 a 0,83, contro 0,61 → 0,24. Un esempio sorprendente produce gradienti grandi, uno atteso produce gradienti piccoli. Il modello impara soprattutto dalle sue sorprese, e un testo che ripete ciò che il modello già si aspetta gli insegna poco.
</details>

### Passo 4. Dal singolo esempio al corpus

Rimettete `vero = "segne"`. In fondo al programma aggiungete questo blocco, che addestra il modello da capo su cento occorrenze di «diede ...»:

```python

# --- Passo 4: addestramento su un corpus intero, non su un solo esempio ---
corpus = {"segno": 95, "segni": 3, "segne": 2}     # 100 occorrenze dopo «diede»
n = sum(corpus.values())
logit = [0.0] * len(candidati)
for epoca in range(2000):
    p = softmax(logit)
    grad = [0.0] * len(candidati)
    for parola, volte in corpus.items():
        j = candidati.index(parola)
        for k in range(len(candidati)):
            grad[k] += volte / n * (p[k] - (1 if k == j else 0))
    logit = [l - passo * g for l, g in zip(logit, grad)]
mostra("\nDopo l'addestramento sul corpus:", softmax(logit))
```

In fondo all'output dovete trovare:

```
Dopo l'addestramento sul corpus:
   segno     95.0%
   segni      3.0%
   segne      2.0%
   segnale    0.1%
   sogno      0.1%
```

Domanda: *segnale* e *sogno* non compaiono mai nel corpus. Perché il modello non dà loro esattamente zero?

<details><summary>Risposta</summary>

Perché con la softmax una probabilità zero richiederebbe un logit infinitamente negativo, e la discesa del gradiente ci si avvicina solo lentamente: il gradiente di un candidato assente è la sua probabilità, che diventa sempre più piccola, quindi i passi si fanno sempre più corti. Continuando l'addestramento la loro quota scenderebbe ancora, senza mai arrivare a zero.
</details>

### Passo 5. Un corpus diverso

Cambiate la riga del corpus in `corpus = {"segno": 60, "segni": 10, "segne": 30}`, come se il modello avesse letto molti testi di età moderna nella loro grafia originale. Eseguite. Il modello deve finire con *segno* 60,0%, *segni* 10,0%, `segne` 30,0%. Domanda: che cosa vi dice questo esperimento sulla possibilità di «insegnare» `segne` a un modello?

<details><summary>Risposta</summary>

Che il modello impara quello che i dati contengono, nella proporzione in cui lo contengono. Se `segne` fosse frequente nei dati, sarebbe frequente nelle previsioni. Ma anche al 30% resta perdente rispetto a *segno*: in generazione, scegliendo la parola più probabile, il modello scriverebbe ancora *segno*. Per questo, nella pratica, si interviene anche nel contesto, con regole come la R9 del Prompt A, che spostano la previsione su quella pagina senza cambiare il modello. Ne riparliamo nelle lezioni 5.4 e 5.5.
</details>
