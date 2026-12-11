# Lezione 12.1 · Una scatola che sappiamo costruire ma non leggere

**Parte**: Modulo 12 · Limiti, rischi e governance · lezione 1 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, un'ora · laboratorio, un'ora
**Percorsi**: P1, P5

## Dove eravamo rimasti

Nel modulo 11 abbiamo guardato l'ecosistema dall'esterno: chi produce i modelli, quanto costano, quando conviene eseguirli in locale. Prima ancora, nei moduli 1-6, li avevamo smontati pezzo per pezzo: token, vettori, attenzione, addestramento, generazione. Arrivati qui potreste pensare di sapere che cosa succede dentro un modello quando legge c. 4r di A 31 e scrive `segno` invece di `segne`.

Questa lezione apre l'ultimo modulo del corso con una constatazione che sembra un paradosso: **sapere come un modello è fatto non basta a sapere perché fa quello che fa.** È il primo dei limiti di cui parleremo, e li condiziona tutti. Se non sappiamo leggere dentro il modello, ogni garanzia deve venire da fuori: dalla misura, dal controllo, dalla regola. È esattamente quello che fa il vostro protocollo, e alla fine di questa lezione capirete meglio perché.

## Livello 1 · Essenziale

### Partiamo da una domanda che non ha risposta

Prendete la riga 10 di c. 4r: «diede segne della futura Santità». Le note editoriali registrano che Gemini, in due passate cieche su due, ha scritto `segno`. Ora fatevi la domanda più naturale del mondo: *perché?*

Potete dare una risposta statistica, e l'abbiamo data nel modulo 6: `segno` è molto più frequente di `segne` nei testi su cui il modello è stato addestrato, e il modello completa la forma attesa. È vero. Ma è una risposta dall'esterno. Dice che cosa succede in media, non che cosa è successo *dentro* il modello quella volta, su quella riga. Quale parte del modello ha «visto» la e finale? Quale parte l'ha scavalcata? C'è un punto preciso in cui l'informazione dell'immagine ha perso contro l'abitudine della lingua?

Nessuno, oggi, sa rispondere a questa domanda per Gemini o per Claude su quella riga. Non perché sia un segreto commerciale, o non soltanto. Perché non abbiamo ancora gli strumenti per farlo in modo affidabile, nemmeno sui modelli di cui si conoscono tutti i pesi.

### Progettato e appreso

Per capire perché, ripensate a come nasce un modello. Gli ingegneri progettano l'**architettura**: quanti strati, quante teste di attenzione, quante dimensioni per ogni vettore. Questa parte la conoscono in ogni dettaglio, ed è quella che avete studiato nel modulo 4.

Ma i numeri dentro l'architettura, i **pesi**, nessuno li ha scelti. Li ha trovati la discesa del gradiente, modulo 2, aggiustandoli miliardi di volte per prevedere meglio la parola successiva. È un po' come un edificio di cui conoscete perfettamente la pianta, le travi, i corridoi, ma in cui ogni stanza è stata arredata da qualcuno che non ha lasciato inventario. Sapete dove sono le stanze. Non sapete che cosa c'è dentro.

Il modello, insomma, è **progettato al livello dell'architettura e appreso al livello del contenuto**. E quello che vi interessa, la ragione per cui scrive `segno`, sta tutto nel contenuto.

### L'interpretabilità meccanicistica

C'è un campo di ricerca che prova a fare l'inventario delle stanze. Si chiama **interpretabilità meccanicistica** (*mechanistic interpretability*): ricostruire, guardando i pesi e i valori che si accendono durante il calcolo, gli algoritmi che il modello ha imparato. Non «che cosa fa in media», ma «come lo fa, passo per passo».

È un po' il lavoro del filologo che, invece di accontentarsi di dire che un copista «tende a normalizzare», ricostruisce le sue abitudini una per una: scioglie sempre così questa abbreviazione, raddoppia questa consonante, accenta questo monosillabo. È un lavoro lento, e i risultati arrivano a pezzi.

Il campo è giovane. Ha risultati veri, alcuni sorprendenti, ma parziali. Vediamo l'idea centrale.

### I concetti come direzioni

Ricordate il modulo 3? Ogni parola diventa un vettore, una freccia in uno spazio con molte dimensioni. E parole simili hanno frecce che puntano in direzioni simili.

L'interpretabilità parte da un'ipotesi analoga, ma più ampia: dentro il modello, a ogni strato, **i concetti corrispondono a direzioni**. Quando il modello «pensa» a un concetto, il vettore che sta elaborando ha una componente grande lungo quella direzione. Queste unità di significato si chiamano **feature**, caratteristiche.

Una feature potrebbe essere «questo token è un nome di santo», oppure «siamo dentro una citazione latina», oppure «questa è una forma dialettale». Non c'è un'etichetta scritta da nessuna parte: c'è una direzione nello spazio, e un valore che lungo quella direzione cresce quando il concetto è presente.

### Il problema dello spazio

Qui nasce la difficoltà. Un modello grande ha, per ogni strato, qualche migliaio di dimensioni. Sembra tanto. Ma pensate a quanti concetti servono per parlare del mondo: ogni lingua, ogni città, ogni personaggio storico, ogni sfumatura grammaticale, ogni linguaggio di programmazione. Sono molti di più di qualche migliaio.

Se ogni concetto avesse una dimensione tutta sua, perpendicolare a tutte le altre, lo spazio finirebbe subito. Eppure i modelli sembrano rappresentare molti più concetti che dimensioni. Come fanno?

### La superposizione

La risposta proposta dai ricercatori si chiama **superposizione** (*superposition*). L'idea è questa: invece di dare a ogni concetto una direzione perpendicolare alle altre, il modello mette i concetti lungo direzioni **quasi** perpendicolari. Non del tutto separate, ma abbastanza.

Prendete un'analogia dalla vostra scrivania. Avete cinque fascicoli e un solo cassetto con due scomparti. Se doveste consultare spesso tutti e cinque insieme, mescolarli negli stessi scomparti sarebbe un disastro. Ma se di solito ne usate uno alla volta, potete infilarli negli stessi due scomparti, appena sfalsati, e quando ne cercate uno lo ritrovate senza troppa confusione. Il trucco funziona **perché i fascicoli si usano raramente insieme.**

Così fa il modello. La maggior parte dei concetti è rara: in un testo qualunque, «Riglione» e «linguaggio Python» non compaiono quasi mai insieme. Allora possono condividere lo stesso spazio, con un po' di interferenza, che il modello impara a filtrare.

Nel laboratorio vedrete questo fenomeno con numeri veri: cinque concetti, presi in prestito dalla vostra trascrizione (abbreviazione, richiamo, maiuscola, latinismo, cassatura), stipati in uno spazio di sole due dimensioni. Quando i concetti sono rari, si ricostruiscono quasi bene. Quando sono frequenti, si pestano i piedi.

### Il prezzo: neuroni che rispondono a tutto

La superposizione ha un costo per chi vuole capire. Se i concetti stanno lungo direzioni oblique, ogni singola coordinata, cioè ogni singolo **neurone**, partecipa a molti concetti insieme. Guardate un neurone e lo vedrete accendersi per cose che non c'entrano nulla fra loro: una citazione biblica, un numero di telefono, il codice HTML. Si dice che è **polisemantico**.

Per voi la parola è familiare. Un neurone polisemantico è come un lemma con dieci accezioni: guardarlo da solo non vi dice quale significato è in gioco. Il significato non sta nel neurone. Sta nella **direzione**, cioè in una certa combinazione di molti neuroni.

Ecco perché, per anni, aprire un modello e guardare i neuroni uno per uno ha spiegato così poco.

### Districare: il dictionary learning

Se i concetti sono direzioni sovrapposte, serve uno strumento per separarle. Il più usato si chiama **dictionary learning**, apprendimento di un dizionario. Si addestra una piccola rete ausiliaria che prende i valori interni del modello e li riscrive come somma di molte direzioni, con un vincolo: per ogni token, **poche** direzioni devono essere attive. Questa rete si chiama **autoencoder sparso** (*sparse autoencoder*).

Il risultato, quando funziona, è un dizionario di direzioni che tendono a essere **monosemantiche**: ognuna si accende per un concetto riconoscibile. È come passare da un lemma confuso alle sue accezioni numerate.

Nel 2024 Anthropic ha applicato il metodo a un modello di produzione, Claude 3 Sonnet, e ha trovato milioni di feature: concetti concreti, come un luogo o una lingua, e astratti, come l'adulazione, l'inganno, gli errori nel codice. E ha mostrato che queste feature non sono soltanto etichette: amplificando artificialmente quella legata al Golden Gate Bridge, il modello cominciava a ricondurre al ponte qualunque discorso. Le feature, insomma, **causano** il comportamento, non lo accompagnano soltanto.

### Ma non basta ancora

Fermatevi su questo punto, perché è il messaggio della lezione. Le feature trovate non spiegano **tutto** il comportamento del modello. La ricostruzione dei valori interni non è perfetta, e una parte del calcolo resta fuori dal dizionario. Gli strumenti esistono per alcuni modelli aperti e per i ricercatori che hanno accesso ai pesi; voi, quando usate Claude o Gemini da una chat o da un'API, non vedete i valori interni affatto.

Conclusione: oggi l'interpretabilità permette di vedere alcune cose con chiarezza e molte altre per niente. **Non è uno strumento di verifica che possiate applicare al vostro uso.** Se volete sapere se un modello legge bene A 31, dovete misurarlo da fuori. Il resto del modulo parte da qui.

### Verifica

<details><summary>Che cosa significa che un modello è «progettato al livello dell'architettura e appreso al livello del contenuto»?</summary>

Che gli ingegneri scelgono la struttura (strati, teste, dimensioni), ma i valori numerici dei pesi, che determinano che cosa il modello fa davvero, sono trovati dall'addestramento. Per questo conoscere la struttura non dice perché il modello dia una certa risposta.
</details>

<details><summary>Perché la superposizione funziona meglio per i concetti rari?</summary>

Perché concetti che compaiono raramente insieme interferiscono raramente. Se in un dato momento ne è attivo uno solo, l'interferenza con gli altri è piccola e si può filtrare; se ne sono attivi molti insieme, le loro direzioni oblique si sommano e la ricostruzione si sporca.
</details>

<details><summary>Che cosa vuol dire che un neurone è polisemantico, e perché è un problema?</summary>

Che si attiva per molti concetti diversi, perché partecipa a molte direzioni sovrapposte. È un problema perché guardare i neuroni uno per uno non rivela i concetti: il significato sta nelle direzioni, cioè in combinazioni di neuroni.
</details>

### Riepilogo in cinque righe

1. Conoscere l'architettura di un modello non basta a spiegare le sue risposte: i pesi sono appresi, non scelti.
2. L'interpretabilità meccanicistica cerca di ricostruire gli algoritmi appresi; ipotizza che i concetti siano direzioni (feature).
3. I concetti sono più delle dimensioni: il modello li sovrappone lungo direzioni quasi perpendicolari, sfruttando la loro rarità.
4. Per questo i singoli neuroni sono polisemantici, e il dictionary learning serve a districare le direzioni monosemantiche.
5. I risultati sono reali ma parziali: per il vostro uso la verifica deve venire da fuori, dalla misura.

## Livello 2 · Approfondito

### Riprendiamo i cinque concetti con i numeri

Nel laboratorio i cinque concetti stanno ai vertici di un pentagono, in un piano. Ogni concetto è una freccia lunga 1. Quanto due concetti si disturbano dipende dall'angolo fra le loro frecce, e si misura con il prodotto scalare, che per frecce di lunghezza 1 è il coseno dell'angolo.

| con «abbreviazione» | angolo | interferenza (coseno) |
|---|---|---|
| richiamo | 72° | +0,31 |
| maiuscola | 144° | −0,81 |
| latinismo | 216° | −0,81 |
| cassatura | 288° | +0,31 |

Ora il modello deve **codificare** (cinque valori, uno per concetto, diventano due numeri) e poi **decodificare** (dai due numeri si torna a cinque). Se è attiva solo «abbreviazione», la decodifica restituisce 1 per lei e un'eco di +0,31 per richiamo e cassatura, −0,81 per gli altri due.

Le eco negative sono facili da eliminare: basta una funzione che azzera i numeri sotto zero, la **ReLU** del modulo 2. Le eco positive no. Allora si sottrae a tutti una piccola soglia, b = −0,3. L'eco di 0,31 diventa 0,01, praticamente nulla, e il concetto attivo scende da 1 a 0,7: lo si riconosce ancora benissimo. Ecco l'output reale:

```
solo 'abbreviazione' attivo -> [0.7, 0.01, 0.0, 0.0, 0.01]
```

### La soglia è un compromesso

Che cosa succede se cambiate la soglia? Il laboratorio lo fa, e i numeri sono istruttivi.

| soglia b | un solo concetto attivo | errore, concetti rari (p = 0,1) | errore, concetti frequenti (p = 0,5) |
|---|---|---|---|
| 0 | [1,0; 0,31; 0; 0; 0,31] | 0,028 | 0,231 |
| −0,3 | [0,7; 0,01; 0; 0; 0,01] | **0,024** | 0,285 |
| −0,6 | [0,4; 0; 0; 0; 0] | 0,043 | 0,360 |

Leggete la colonna dei concetti rari. La soglia −0,3 è la migliore: pulisce l'interferenza senza spegnere troppo il segnale. Con −0,6 il rumore sparisce del tutto, ma anche il concetto attivo si indebolisce, e l'errore sale. È lo scambio classico fra rumore e perdita di segnale.

Ora guardate la colonna dei concetti frequenti. Qui vince la soglia zero, e la ragione è che quando molti concetti sono attivi insieme la soglia toglie qualcosa a ciascuno. Ma tutti gli errori di quella colonna sono **dieci volte** più grandi di quelli della colonna accanto. Nessuna soglia salva la superposizione quando i concetti si affollano. Il modello la usa, quindi, solo per ciò che è raro.

### Più concetti, più interferenza

Ora mettete sette concetti nello stesso piano, aggiungendo «accento» e «geminata». Le frecce vicine si stringono a circa 51°, e l'interferenza fra vicine sale da 0,31 a **0,62**. Con un solo concetto attivo, le due vicine ricevono 0,32 anche dopo la soglia: la ricostruzione è sporca. L'errore con concetti rari passa da 0,024 a 0,045, quasi il doppio.

Il messaggio è che due dimensioni sono troppo poche. Ma, come vedremo al livello 3, in mille dimensioni le cose cambiano radicalmente.

### Un neurone, molti significati

Il programma stampa anche quanto la prima coordinata, il «neurone 1», risponde a ciascun concetto:

```
abbreviazione +1.00  richiamo +0.31  maiuscola -0.81  latinismo -0.81  cassatura +0.31
```

Se foste un ricercatore che guarda solo il neurone 1, lo vedreste accendersi per abbreviazione, un po' meno per richiamo e cassatura, e spegnersi per maiuscola e latinismo. Che cosa «significa» il neurone 1? Niente di preciso. È polisemantico in miniatura. Il significato si legge solo nelle cinque direzioni, cioè in combinazioni dei due neuroni.

### Nel vostro lavoro: un profilo di abitudini, non un'ispezione

Notate un parallelo con uno strumento che già usate. Il [profilo del testimone](REPO:profili/BCP-2-Qq-A-31.md) elenca le abitudini della mano di A 31 con attestazioni e conteggi: `fù` 15 volte, `fu` una sola, a c. 4r r. 15. È una descrizione dall'esterno, fondata su osservazioni, che non pretende di sapere che cosa avesse in testa la scrivente.

Allo stesso modo, quello che sapete dei modelli che usate è un profilo di abitudini osservate: Gemini scrive `segno` per `segne` due volte su due; tutte e quattro le passate dell'unità 5 scrivono `fù` per `fu`; lo stesso modello riduce la geminata di `Colleggio` sia leggendo l'immagine sia applicando la norma. Sono feature viste da fuori. L'interpretabilità un giorno forse dirà quale direzione interna produce quell'abitudine. Oggi non lo dice, e il vostro log è l'unica fonte di conoscenza affidabile sul comportamento dei modelli su questo testimone.

### Verifica

<details><summary>Perché con b = −0,6 l'errore sui concetti rari è più alto che con b = −0,3?</summary>

Perché la soglia più forte, oltre a cancellare l'interferenza, toglie 0,6 anche al concetto attivo, che scende a 0,4. Si guadagna in pulizia ma si perde segnale, e l'errore complessivo cresce.
</details>

<details><summary>Che cosa succede all'interferenza fra direzioni vicine passando da cinque a sette concetti nello stesso piano?</summary>

L'angolo fra vicine scende da 72° a circa 51°, e il coseno sale da 0,31 a 0,62: le direzioni si disturbano il doppio.
</details>

<details><summary>Perché il profilo del testimone e il log editoriale sono, rispetto al modello, strumenti dello stesso tipo?</summary>

Perché entrambi descrivono abitudini dall'esterno, a partire da osservazioni documentate, senza pretendere di leggere il meccanismo interno. Sul modello, in assenza di strumenti di interpretabilità applicabili, è l'unica conoscenza verificabile disponibile.
</details>

## Livello 3 · Esperto

### Perché in alta dimensione c'è tanto spazio

Due direzioni casuali in d dimensioni hanno un coseno che, in valore assoluto, vale in media circa √(2 / (π·d)). In due dimensioni è grande; in mille è piccolissimo. Il secondo programma del laboratorio lo misura su 200 direzioni casuali:

| d | coseno medio | coseno massimo fra 19.900 coppie |
|---|---|---|
| 2 | 0,636 | 1,000 |
| 10 | 0,259 | 0,938 |
| 100 | 0,080 | 0,394 |
| 1000 | 0,025 | 0,137 |

Per d = 100 la formula dà 0,0798, per d = 1000 dà 0,0252: coincide con la misura. Il fatto di fondo è un risultato classico, legato al lemma di Johnson-Lindenstrauss: il numero di direzioni che si possono disporre con coseni tutti sotto una soglia ε cresce **esponenzialmente** con d, all'incirca come exp(c · ε² · d) per una costante c. Con migliaia di dimensioni, lo spazio per direzioni «quasi perpendicolari» è enorme. È questo che rende plausibile la superposizione su larga scala.

### Il modello giocattolo

Elhage e altri (2022) formalizzano il fenomeno con un modello minimo. Un vettore di feature x, con n componenti, ognuna attiva con probabilità p e con un'importanza propria, viene compresso e ricostruito:

h = W · x  (d numeri, con d < n)
x̂ = ReLU(Wᵀ · h + b)

e W, b si addestrano minimizzando l'errore pesato fra x e x̂. Il risultato principale è una **transizione di fase**: quando le feature sono dense (p grande), il modello rappresenta soltanto le d più importanti, una per dimensione, e ignora le altre; quando diventano sparse, a un certo punto conviene rappresentarne di più in superposizione, e le direzioni si organizzano in figure geometriche regolari (coppie opposte, triangoli, pentagoni). Il nostro programma usa un pentagono scelto a mano, ma è una delle configurazioni che l'addestramento trova davvero.

### L'autoencoder sparso

Il dictionary learning cerca, per le attivazioni a di uno strato, una codifica f = ReLU(W_e · a + b_e) con molte più componenti di a, e una ricostruzione â = W_d · f, minimizzando

perdita = |a − â|² + λ · Σᵢ |fᵢ|

Il primo termine chiede fedeltà, il secondo, con peso λ, chiede sparsità: poche fᵢ diverse da zero. Le colonne di W_d sono le direzioni del dizionario. Bricken e altri (2023) lo hanno applicato a un transformer a un solo strato; Templeton e altri (2024) a Claude 3 Sonnet, con dizionari fino a decine di milioni di feature, trovando feature multilingui e multimodali (la stessa feature si accende per un concetto scritto in lingue diverse e per la sua immagine). Restano problemi aperti: quante feature «esistono» dipende dalla dimensione del dizionario, alcune si scindono in varianti più fini all'aumentare del dizionario, e l'errore di ricostruzione non è trascurabile.

### Dai concetti ai circuiti

Il passo successivo è capire come le feature collaborano. I **grafi di attribuzione** (Lindsey e altri, 2025, su Claude 3.5 Haiku) tracciano, per un singolo prompt, quali feature contribuiscono a quali altre fino alla risposta. Hanno mostrato passaggi intermedi interpretabili, per esempio un ragionamento in due salti o la pianificazione della rima prima di scrivere il verso. Gli autori stessi dichiarano che il metodo cattura in modo soddisfacente solo una parte dei prompt esaminati. È la misura dello stato dell'arte: finestre aperte su alcune stanze, non una pianta completa.

### Letture del livello 3

- Elhage e altri, *Toy Models of Superposition*, Anthropic, 2022.
- Bricken e altri, *Towards Monosemanticity: Decomposing Language Models With Dictionary Learning*, Anthropic, 2023.
- Templeton e altri, *Scaling Monosemanticity: Extracting Interpretable Features from Claude 3 Sonnet*, Anthropic, 2024.
- Lindsey e altri, *On the Biology of a Large Language Model*, Anthropic, 2025.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | 3Blue1Brown, *How might LLMs store facts* (YouTube, serie sul deep learning, capitolo 7), parte finale | 25 min | la discussione delle direzioni quasi perpendicolari in alta dimensione | che rapporto c'è fra la sua figura e la tabella del livello 3? |
| 2 | [Olah e altri, *Zoom In: An Introduction to Circuits*, Distill, 2020](https://distill.pub/2020/circuits/zoom-in/) | 40 min | le tre ipotesi su feature, circuiti, universalità; i neuroni polisemantici | perché gli autori parlano di «feature» e non di «neuroni»? |
| 3 | [Elhage e altri, *Toy Models of Superposition*](https://transformer-circuits.pub/2022/toy_model/index.html), sezioni introduttive e figure del pentagono | 60 min | il ruolo della sparsità; la transizione di fase | in quali condizioni il modello giocattolo rinuncia a rappresentare una feature? |
| 4 | [Templeton e altri, *Scaling Monosemanticity*](https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html), esempi di feature e sezione sui limiti | 60 min | le feature su sicurezza e adulazione; il paragrafo sulle feature non trovate | che cosa non riesce a spiegare il dizionario? |
| 5 | [Neuronpedia](https://www.neuronpedia.org/), esplorazione libera di feature di un modello aperto | 30 min | una feature legata alla lingua italiana o a un testo antico | la feature che trovate è davvero monosemantica, guardando gli esempi che la attivano? |

## Percorsi trasversali che passano da qui

- **Capire perché il modello regolarizza e allucina** (moduli 3 → 5 → 6 → 12): qui il percorso si chiude con un limite. Sappiamo descrivere statisticamente perché un modello scrive `segno`, non sappiamo ancora indicarne il meccanismo interno; per questo la regolarizzazione si studia dall'esterno, con il log.
- **La matematica minima** (moduli 1 → 3 → 4 → 12): il prodotto scalare come misura di interferenza, la ReLU come filtro, la perdita con un termine di sparsità: tre strumenti già visti, usati qui per guardare dentro il modello.

## Laboratorio 12.1 · Cinque concetti in due dimensioni

**Che cosa vi serve**: Python 3, nient'altro. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Salvate il programma in `superposizione.py` ed eseguitelo con `python3 superposizione.py`.

```python
# Superposizione in miniatura: n "concetti" rappresentati in uno spazio di sole 2 dimensioni.
# Uso: python3 superposizione.py [n] [b]     (default: n = 5, b = -0.3)
# Ogni concetto è una direzione (vertici di un poligono regolare). Se i concetti sono rari
# (pochi attivi insieme) si ricostruiscono quasi bene; se sono frequenti, interferiscono.
import math, random, sys

n = int(sys.argv[1]) if len(sys.argv) > 1 else 5
b = float(sys.argv[2]) if len(sys.argv) > 2 else -0.3
d = 2
W = [(math.cos(2 * math.pi * i / n), math.sin(2 * math.pi * i / n)) for i in range(n)]
nomi = ["abbreviazione", "richiamo", "maiuscola", "latinismo", "cassatura",
        "accento", "geminata", "titulus", "et", "h"][:n]

def codifica(x):            # n valori -> 2 numeri: h = Σ xᵢ·wᵢ
    return [sum(x[i] * W[i][k] for i in range(n)) for k in range(d)]

def decodifica(h):          # 2 numeri -> n valori: x̂ᵢ = ReLU(wᵢ·h + b)
    return [max(0.0, W[i][0] * h[0] + W[i][1] * h[1] + b) for i in range(n)]

print(f"n = {n} concetti in d = {d} dimensioni, soglia b = {b}")
print("interferenza con 'abbreviazione' (prodotto scalare):")
for i in range(1, n):
    print(f"  {nomi[i]:<9} {W[0][0]*W[i][0] + W[0][1]*W[i][1]:+.2f}")

print("neurone 1 (prima coordinata): quanto risponde a ciascun concetto")
print("  " + "  ".join(f"{nomi[i]} {W[i][0]:+.2f}" for i in range(n)))

random.seed(3)
for p in (0.1, 0.5):        # probabilità che ciascun concetto sia attivo
    errore = 0.0
    for _ in range(2000):
        x = [1.0 if random.random() < p else 0.0 for _ in range(n)]
        xh = decodifica(codifica(x))
        errore += sum((a - c) ** 2 for a, c in zip(x, xh)) / n
    print(f"concetti attivi con prob. {p}: errore medio di ricostruzione {errore/2000:.3f}")

x = [1.0] + [0.0] * (n - 1)
print("solo 'abbreviazione' attivo ->", [round(v, 2) for v in decodifica(codifica(x))])
```

Dovete ottenere esattamente questo:

```
n = 5 concetti in d = 2 dimensioni, soglia b = -0.3
interferenza con 'abbreviazione' (prodotto scalare):
  richiamo  +0.31
  maiuscola -0.81
  latinismo -0.81
  cassatura +0.31
neurone 1 (prima coordinata): quanto risponde a ciascun concetto
  abbreviazione +1.00  richiamo +0.31  maiuscola -0.81  latinismo -0.81  cassatura +0.31
concetti attivi con prob. 0.1: errore medio di ricostruzione 0.024
concetti attivi con prob. 0.5: errore medio di ricostruzione 0.285
solo 'abbreviazione' attivo -> [0.7, 0.01, 0.0, 0.0, 0.01]
```

Domanda: perché maiuscola e latinismo, che hanno l'interferenza più forte in valore assoluto, non disturbano affatto la ricostruzione di «abbreviazione»?

<details><summary>Risposta</summary>

Perché la loro interferenza è negativa (−0,81), e la ReLU azzera i valori negativi. Le direzioni opposte sono le più facili da gestire; il problema vero sono le vicine, con interferenza positiva, che la soglia deve togliere.
</details>

### Passo 2. Muovete la soglia

Eseguite `python3 superposizione.py 5 0` e poi `python3 superposizione.py 5 -0.6`. Le ultime tre righe devono essere:

```
concetti attivi con prob. 0.1: errore medio di ricostruzione 0.028
concetti attivi con prob. 0.5: errore medio di ricostruzione 0.231
solo 'abbreviazione' attivo -> [1.0, 0.31, 0.0, 0.0, 0.31]
```

e

```
concetti attivi con prob. 0.1: errore medio di ricostruzione 0.043
concetti attivi con prob. 0.5: errore medio di ricostruzione 0.360
solo 'abbreviazione' attivo -> [0.4, 0.0, 0.0, 0.0, 0.0]
```

Domanda: quale soglia scegliereste se sapeste che i concetti sono rari? E se fossero frequenti?

<details><summary>Risposta</summary>

Con concetti rari, −0,3 (errore 0,024, il più basso). Con concetti frequenti vince 0 (0,231), ma è un primato magro: tutti gli errori con p = 0,5 sono un ordine di grandezza più alti. La soglia non risolve l'affollamento; la superposizione conviene solo se i concetti sono rari.
</details>

### Passo 3. Stipate più concetti

Eseguite `python3 superposizione.py 7`. Dovete leggere fra l'altro:

```
  richiamo  +0.62
...
concetti attivi con prob. 0.1: errore medio di ricostruzione 0.045
concetti attivi con prob. 0.5: errore medio di ricostruzione 0.317
solo 'abbreviazione' attivo -> [0.7, 0.32, 0.0, 0.0, 0.0, 0.0, 0.32]
```

Domanda: che cosa succede se provate `python3 superposizione.py 10`? Prevedete il risultato prima di eseguirlo.

<details><summary>Risposta</summary>

Con dieci direzioni in un piano l'angolo fra vicine scende a 36° e l'interferenza sale a +0,81: la soglia −0,3 non basta più a pulire, e con un solo concetto attivo le due vicine ricevono 0,51 (l'output reale è `[0.7, 0.51, 0.01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.01, 0.51]`). L'errore con concetti rari sale a 0,082, più del triplo rispetto ai cinque concetti. Due dimensioni non bastano: per stipare molti concetti con poca interferenza servono molte dimensioni, che è il tema del passo seguente.
</details>

### Passo 4. Lo spazio in alta dimensione

Salvate ed eseguite questo secondo programma, `quasi_ortogonali.py`. Impiega circa un secondo.

```python
# Quante direzioni "quasi perpendicolari" stanno in d dimensioni?
# Si estraggono 200 direzioni a caso e si misura il coseno più grande (in valore assoluto)
# fra tutte le coppie: più è piccolo, meno le direzioni interferiscono.
import math, random

def direzione(d):
    v = [random.gauss(0, 1) for _ in range(d)]
    norma = math.sqrt(sum(x * x for x in v))
    return [x / norma for x in v]

random.seed(1)
quante = 200
print(f"{quante} direzioni casuali: interferenza fra le coppie")
print("   d   coseno medio |.|   coseno massimo |.|")
for d in (2, 10, 100, 1000):
    D = [direzione(d) for _ in range(quante)]
    coseni = [abs(sum(a * b for a, b in zip(D[i], D[j])))
              for i in range(quante) for j in range(i + 1, quante)]
    print(f"{d:>4}   {sum(coseni)/len(coseni):>16.3f}   {max(coseni):>18.3f}")
```

Output atteso:

```
200 direzioni casuali: interferenza fra le coppie
   d   coseno medio |.|   coseno massimo |.|
   2              0.636                1.000
  10              0.259                0.938
 100              0.080                0.394
1000              0.025                0.137
```

Domanda: duecento concetti in mille dimensioni, scelti addirittura a caso, interferiscono al massimo per 0,137. Che cosa vi dice questo sui modelli reali, che hanno migliaia di dimensioni e direzioni scelte dall'addestramento?

<details><summary>Risposta</summary>

Che in alta dimensione c'è spazio per moltissimi concetti con interferenza piccola, anche senza ottimizzare; un addestramento che sceglie le direzioni può fare di meglio. La superposizione è dunque geometricamente plausibile su larga scala, ed è proprio per questo che i neuroni dei modelli reali sono polisemantici.
</details>

### Passo 5. Una prova con un dizionario vero (facoltativo)

Aprite [Neuronpedia](https://www.neuronpedia.org/), che pubblica dizionari di feature ottenuti con autoencoder sparsi su alcuni modelli aperti. Cercate una feature legata all'italiano, al latino o alle scritture antiche, e guardate i testi che la attivano di più. Annotate: la feature è monosemantica? Si accende anche su testi che non c'entrano?

<details><summary>Che cosa osservare</summary>

Spesso troverete feature chiare negli esempi più forti e più confuse negli esempi deboli. È la misura concreta della parzialità di cui parla la lezione: il dizionario separa molto, non tutto. Ricordate anche che quelle feature appartengono a un modello aperto preciso, non a Claude né a Gemini: non dicono nulla di diretto sui modelli che usate per A 31.
</details>
