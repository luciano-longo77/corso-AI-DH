# Lezione 8.3 · Quando il contesto lungo si legge male

**Parte**: Modulo 8 · Contesto e memoria · lezione 3 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, un'ora · laboratorio, un'ora
**Percorsi**: P1, P3, P5

## Dove eravamo rimasti

Nella lezione 8.2 abbiamo contato i costi del contesto in denaro, tempo e memoria, e abbiamo lasciato da parte la terza valuta: la qualità. L'avevamo annunciata come la più importante. Oggi vediamo perché.

La domanda è semplice. Se tutto il vostro materiale normativo, circa quattordicimila parole, entra comodamente in una finestra moderna, perché non metterlo sempre tutto? Prompt A, Prompt B, *Nota al testo*, profilo, note editoriali, le unità già validate: più il modello sa, meglio lavora. Giusto?

No. E capire perché non è così è la differenza fra chi usa i modelli e chi progetta il loro contesto.

## Livello 1 · Essenziale

### Il tavolo troppo pieno

Riprendiamo lo studioso della lezione 8.1, quello che ritrova il lavoro solo attraverso le carte sul tavolo. Immaginate due tavoli. Sul primo ci sono tre fogli: la norma, il profilo, la carta da trascrivere. Sul secondo ci sono duecento fogli, fra cui quei tre.

Su quale tavolo lo studioso lavora meglio? Sul primo, naturalmente. Sul secondo deve trovare i fogli giusti, distinguere quelli pertinenti da quelli che sembrano pertinenti, ricordarsi di guardare in fondo alla pila. E farà errori che sul primo tavolo non farebbe.

Con i modelli succede lo stesso, per ragioni che ora conoscete dall'interno. Andiamo per ordine.

### Prima ragione: l'attenzione è una torta da dividere

Ricordate la lezione 4.2: ogni token distribuisce la sua attenzione fra i token precedenti, e i pesi **sommano sempre a cento**. È una torta: se aggiungete invitati, le fette si rimpiccioliscono. Nel laboratorio di quella lezione, aggiungendo un candidato attraente, avevamo visto che l'attenzione si ridistribuiva e sottraeva peso agli altri. Vi avevo promesso che ne avremmo riparlato qui.

Facciamo il conto. Supponete che nel contesto ci sia una sola riga davvero importante, la decisione su `segne`, e che il modello la riconosca come più pertinente delle altre, con un vantaggio netto. Con 10 righe di contorno, quella riga riceve circa due terzi dell'attenzione. Con 100 righe, un sesto. Con 1.000, il 2%. Con 100.000, quasi niente. Lo calcolate nel laboratorio.

Attenzione: è una semplificazione. Un modello vero ha molte teste e molti strati, e impara durante l'addestramento a rendere i suoi punteggi più netti proprio per resistere a questo effetto. Ma la direzione è quella: ogni foglio in più sul tavolo **toglie qualcosa** agli altri. Anthropic, in un suo articolo del 2025 sulla progettazione del contesto, parla di un «budget di attenzione»: una risorsa finita, che ogni token in più consuma un poco.

### Seconda ragione: il mezzo si legge peggio

Nel 2023 un gruppo di ricercatori di Stanford e di altri istituti (Liu e altri) ha fatto un esperimento molto semplice. Hanno dato a dei modelli una domanda e una pila di documenti, di cui uno solo conteneva la risposta. Poi hanno spostato il documento giusto: in cima alla pila, in mezzo, in fondo.

Il risultato è diventato famoso con il titolo dell'articolo: *Lost in the Middle*, perso nel mezzo. I modelli trovavano la risposta molto meglio quando il documento giusto era **all'inizio** o **alla fine** del contesto, e peggio quando era **in mezzo**. Se disegnate la precisione in funzione della posizione, viene una curva a U.

Vi ricorda qualcosa? È lo stesso effetto che la psicologia conosce da più di un secolo per la memoria umana: ricordiamo meglio il primo e l'ultimo elemento di una lista. Non è detto che le cause siano le stesse, e al livello 3 vediamo quelle proposte per i modelli. Ma la conseguenza pratica è la stessa.

I modelli più recenti hanno ridotto molto questo effetto, ma i banchi di prova continuano a trovare che la capacità di usare un'informazione dipende dalla sua posizione e dalla lunghezza complessiva del contesto. La regola prudente resta: **ciò che è essenziale va all'inizio, ciò che serve adesso va alla fine**.

### Terza ragione: le carte che distraggono

Non tutto ciò che è irrilevante è innocuo. Un esperimento del 2023 (Shi e altri) ha preso dei problemi di aritmetica scolastica e ci ha aggiunto una frase irrilevante, del tipo «il fratello di Maria ha dieci anni». I modelli sbagliavano molto più spesso: provavano a usare il dato in più.

È un comportamento comprensibile. Durante l'addestramento, il modello ha imparato che ciò che sta nel contesto, di solito, serve. Se c'è, va usato. Un documento marginale, un esempio fuori tema, uno strumento che non c'entra non vengono ignorati: vengono **usati**, e male.

### Quarta ragione: le carte che si contraddicono

Qui entriamo nel vostro lavoro, perché le vostre note editoriali contengono un caso da manuale.

Nel Prompt B v2.2 c'erano due enunciati che, su una certa parola, dicevano il contrario. Il § 1 stabiliva il criterio-limite: nessun emendamento che cambi la qualità di una vocale, e questa regola «prevale su tutte». La tabella N4, nella riga «`ci` per `zi`», dava come esempio `perficione` > *perfezione*, che cambia una *i* in *e*.

Che cosa hanno fatto le passate dell'unità cc. 4v-5r davanti a `perficione`? Tre su quattro hanno seguito la tabella e scritto *perfezione* (`B-013`, `B-020`). Una si è fermata, riconoscendo il conflitto (`B-015`). Notate: non è che i modelli abbiano ignorato il § 1. È che avevano davanti due risposte, entrambe scritte, entrambe autorevoli, e l'esempio concreto, vicino al caso, ha avuto la meglio sul principio astratto, lontano.

Le vostre note lo dicono con una precisione che vale la pena di citare: «una norma silenziosa lascia il modello senza risposta, una norma contraddittoria gliene offre due entrambe legittime». E aggiungono che la seconda è peggio, «perché nasconde il difetto dietro un'apparenza di completezza».

### Quinta ragione: le carte sbagliate che restano

L'ultimo meccanismo è il più subdolo. Si chiama, nel gergo di chi costruisce agenti, **avvelenamento del contesto** (*context poisoning*). Un errore entra nel contesto e da lì viene ripreso, perché il modello tratta tutto ciò che sta nel contesto come un fatto acquisito.

Un esempio costruito, ma realistico. In una lunga sessione di validazione in chat, a metà lavoro, il modello propone `segno` a c. 4r r. 10, e voi lì per lì non lo contestate. Più avanti correggete: «no, è `segne`». Ora nel contesto ci sono **entrambe** le forme: la proposta sbagliata e la correzione. Quale peserà di più, venti turni dopo? Dipende: dalla posizione, da quante volte ciascuna forma è stata ripetuta, da quanto la forma sbagliata è attesa. E `segno`, ricordate, è la forma che il modello si aspetta comunque.

Una correzione non cancella l'errore dal contesto: gli si affianca. È la ragione per cui, per le passate cieche, il vostro protocollo usa contesti nuovi, e per cui conviene fare lo stesso per la validazione, unità per unità.

### Verifica

<details><summary>Perché aggiungere documenti irrilevanti può peggiorare la risposta, anche se il documento giusto è sempre presente?</summary>

Per due ragioni. L'attenzione si divide fra più token, e la parte che va al documento giusto si riduce. E il modello tende a usare ciò che trova nel contesto, anche se irrilevante: è la distrazione.
</details>

<details><summary>Che cosa ha mostrato l'esperimento *Lost in the Middle*?</summary>

Che i modelli usano meglio un'informazione quando sta all'inizio o alla fine del contesto che quando sta in mezzo: la precisione, in funzione della posizione, disegna una curva a U.
</details>

<details><summary>Perché, davanti a `perficione`, tre passate su quattro hanno seguito la tabella N4 invece del § 1?</summary>

Perché il Prompt B v2.2 conteneva due enunciati contraddittori, entrambi autorevoli. L'esempio della tabella era concreto e corrispondeva esattamente al caso; il principio del § 1 era generale. Con due risposte scritte nel contesto, i modelli si sono divisi, e la maggioranza ha seguito l'esempio.
</details>

### Riepilogo in cinque righe

1. Una finestra grande dice quanto testo entra, non quanto viene usato bene.
2. L'attenzione è una torta: ogni token in più riduce la fetta degli altri.
3. Ciò che sta in mezzo a un contesto lungo si usa peggio di ciò che sta all'inizio o alla fine.
4. Il materiale irrilevante distrae; il materiale contraddittorio divide.
5. Un errore entrato nel contesto resta, anche dopo la correzione: la correzione gli si affianca.

## Livello 2 · Approfondito

### Diluizione: i numeri

Il modello del laboratorio è semplice. C'è una chiave «giusta» con punteggio s e n chiavi di contorno con punteggio d. La softmax dà alla chiave giusta il peso

peso = eˢ / (eˢ + n · eᵈ)

Tutto dipende dalla distanza s − d, cioè da quanto la riga giusta si distingue dalle altre:

| righe di contorno | s − d = 1 | s − d = 3 | s − d = 6 |
|---|---|---|---|
| 10 | 21% | 67% | 98% |
| 100 | 3% | 17% | 80% |
| 1.000 | 0,3% | 2% | 29% |
| 10.000 | 0,03% | 0,2% | 4% |

Due lezioni in questa tabella. La prima: con abbastanza contorno, anche una riga molto distinta finisce per ricevere poca attenzione. La seconda, più utile: conta moltissimo **quanto il contorno somiglia** alla riga giusta. Mille righe che non c'entrano nulla (s − d grande) fanno meno danno di cento righe quasi pertinenti (s − d piccolo). È la ragione per cui il materiale più pericoloso non è quello irrilevante, ma quello **quasi** rilevante: un'altra unità di A 31 con forme simili, una versione precedente della norma, le note su un'altra carta.

### Il conflitto, visto dall'attenzione

Lo stesso calcolo spiega perché il conflitto è così insidioso. Se due enunciati rispondono alla stessa domanda e sono entrambi pertinenti, i loro punteggi sono vicini e l'attenzione si divide quasi a metà: nel laboratorio, con punteggi 2,1 e 2,0, viene 52,5% contro 47,5%. Il modello non «sceglie» uno dei due: li mescola, e piccole differenze, la vicinanza al caso, la concretezza, la posizione, decidono da che parte pende.

Come si ripara? Il Prompt B v2.3 lo ha fatto in due modi, e sono entrambi istruttivi. Ha **tolto** l'esempio contraddittorio: la riga «`ci` per `zi`» della tabella N4 ora porta esempi in cui il nesso è l'unica differenza (`oracione` > *orazione*, `gracia` > *grazia*) e dice esplicitamente che `perficione` **resta** *perficione*. E ha **scritto la gerarchia** nel § 1: «Quando un esempio di questo prompt contraddice la prova, la prova vince». La prima mossa elimina il conflitto; la seconda dice al modello che cosa fare quando ne incontra uno che nessuno ha previsto. Nel laboratorio simulate l'effetto della seconda: rafforzare il punteggio del principio da 2,1 a 3,0 porta la sua quota dal 52% al 73%. Non al 100%, notate. Una gerarchia scritta aiuta, non garantisce.

### Un conflitto apparente

Le note editoriali registrano anche un caso più fine, utile per capire che il conflitto può stare nella lettura del modello più che nella norma. Nella stessa unità, `Padri Predicatori` compariva sia nell'elenco dei nomi comuni religiosi da minuscolare sia fra le denominazioni istituzionali individuate di N8. Letti da soli, i due elenchi si contraddicevano. Ma il **criterio** di N8, «è la specificazione a individuare», risolveva il caso: *padri* minuscolo, *Predicatori* maiuscolo. Gemini ha applicato il criterio; una passata di Claude ha seguito l'elenco sbagliato; l'altra si è fermata (`B-014`).

La riparazione, nel Prompt B v2.3, non è stata chiedere al modello meno prudenza, ma, cito le note, «rendere visibile il criterio dove gli elenchi lo nascondono». È un principio generale di progettazione del contesto: gli elenchi di esempi sono materiale quasi pertinente per eccellenza, e un modello li guarda con più facilità dei criteri astratti. Se il criterio deve vincere, deve essere scritto vicino agli esempi, e più forte di loro.

### Nel vostro lavoro: tre conseguenze pratiche

**L'ordine del prompt.** Le regole che non devono mai essere violate, il criterio-limite del Prompt B, la R9 del Prompt A («La forma attesa non è la forma scritta»), devono stare all'inizio. È già così nel Prompt B, dove il criterio-limite è il § 1, subito dopo la descrizione dell'ingresso. Si può fare di più: richiamarle in una riga alla fine, vicino al segmento da elaborare. Le tabelle di riferimento possono stare in mezzo: si consultano, non si ricordano.

**Il materiale quasi pertinente.** La sessione primaria dell'unità 6 aveva in contesto il protocollo, le norme emergenti e le cinque unità precedenti. Sono esattamente le carte quasi pertinenti della tabella: stessa mano, stesse forme, stesse norme. Nella lezione 8.4 vedremo che cosa hanno prodotto.

**Le sessioni lunghe.** Una validazione in chat che dura ore accumula proposte, controproposte, correzioni. Ogni lettura scartata resta nel contesto, accanto a quella accolta. La soluzione è nella lezione 8.5: chiudere la sessione a ogni unità, scrivere le decisioni su file, ripartire dal file.

### Verifica

<details><summary>Che cosa fa più danno: mille righe del tutto estranee o cento righe quasi pertinenti?</summary>

In genere le cento righe quasi pertinenti: con una distanza di punteggio piccola, la riga giusta riceve poca attenzione anche con pochi concorrenti. Lo mostra la tabella: con s − d = 1 e 100 righe la quota è del 3%, con s − d = 6 e 1.000 righe del 29%.
</details>

<details><summary>Quali due riparazioni ha fatto il Prompt B v2.3 per il conflitto su `perficione`?</summary>

Ha tolto l'esempio contraddittorio dalla tabella N4, sostituendolo con esempi in cui cambia solo il nesso (`oracione` > *orazione*) e dichiarando che `perficione` resta, e ha scritto nel § 1 la gerarchia: quando un esempio contraddice la prova, la prova vince.
</details>

<details><summary>Perché il caso `Padri Predicatori` è un conflitto «apparente»?</summary>

Perché i due elenchi di N8 sembravano contraddirsi, ma il criterio della classe («è la specificazione a individuare») risolveva il caso. Il conflitto stava nella lettura degli elenchi senza il criterio.
</details>

## Livello 3 · Esperto

### Come si misura un contesto lungo

Il primo strumento diffuso è stato il test dell'**ago nel pagliaio** (*needle in a haystack*), reso popolare da Greg Kamradt nel 2023: si nasconde una frase in un testo lungo e irrilevante, a profondità diverse, e si chiede al modello di ritrovarla. Molti modelli recenti lo superano quasi perfettamente. Ma è un test facile: l'ago ha parole in comune con la domanda, e basta un meccanismo di copia per trovarlo.

Banchi di prova successivi hanno reso il compito più realistico. RULER (Hsieh e altri, 2024) aggiunge più aghi, aghi da aggregare, catene di riferimenti da seguire, e misura una «lunghezza di contesto effettiva», spesso molto inferiore a quella dichiarata. NoLiMa (Modarressi e altri, 2025) toglie la sovrapposizione letterale fra domanda e ago, così che per trovarlo bisogna fare un passaggio di significato: le prestazioni calano sensibilmente al crescere del contesto. Un rapporto tecnico di Chroma del 2025, intitolato *Context Rot*, ha documentato su molti modelli il calo delle prestazioni con la sola lunghezza dell'ingresso, anche su compiti semplici. Il nome è rimasto: **deterioramento del contesto**.

### Perché il mezzo: le spiegazioni proposte

Per la curva a U ci sono più spiegazioni, non esclusive.

La prima riguarda l'**inizio**. Con la maschera causale, i primi token sono visibili a tutti i token successivi, e il modello impara a usarli come punto d'appoggio. Xiao e altri (2023) hanno osservato che molte teste concentrano una quota sproporzionata di attenzione sui primissimi token, anche quando non sono semanticamente importanti: li hanno chiamati **pozzi di attenzione** (*attention sinks*).

La seconda riguarda la **fine**. Molte codifiche posizionali, come la RoPE della lezione 4.5, fanno sì che, a parità di contenuto, i punteggi tendano a calare con la distanza: i token vicini sono favoriti.

La terza riguarda i **dati**. Nei testi di addestramento e negli esempi di affinamento, l'informazione rilevante sta spesso all'inizio (il titolo, la domanda) o alla fine (l'ultima battuta). Il modello impara dove guardare.

Alcuni lavori, come *Found in the Middle* (Hsieh e altri, 2024), hanno mostrato che correggendo questa preferenza posizionale si recupera una parte delle prestazioni nel mezzo. È un'indicazione che il problema è almeno in parte un'abitudine appresa, non un limite necessario.

### Distrazione e conflitto fra saperi

Il lavoro di Shi e altri (2023) mostra che il contesto irrilevante degrada il ragionamento, e che istruzioni esplicite («ignora le informazioni irrilevanti») mitigano in parte il problema. Sul conflitto, una linea di ricerca studia che cosa fa un modello quando il contesto contraddice il suo sapere parametrico (lezione 8.1): i risultati variano molto con il modello e con la coerenza dell'informazione fornita. Per voi il dato rilevante è che il conflitto non si risolve da sé, né in un senso né nell'altro: va risolto nel contesto, scrivendo la gerarchia.

### Letture del livello 3

- Liu e altri, *Lost in the Middle: How Language Models Use Long Contexts*, 2023.
- Hsieh e altri, *RULER: What's the Real Context Size of Your Long-Context Language Models?*, 2024.
- Xiao e altri, *Efficient Streaming Language Models with Attention Sinks*, 2023.
- Shi e altri, *Large Language Models Can Be Easily Distracted by Irrelevant Context*, 2023.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Liu e altri, 2023, figure 1 e 5 e sezione 2 | 40 min | la curva a U e come cambia con il numero di documenti | la curva è uguale per tutti i modelli provati? |
| 2 | [Anthropic, *Effective context engineering for AI agents*](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), 2025, la parte sul deterioramento del contesto | 20 min | il «budget di attenzione» | quali delle cinque ragioni di questa lezione ritrovate nell'articolo? |
| 3 | Chroma, *Context Rot* (rapporto tecnico, 2025) | 40 min | gli esperimenti con distrattori simili all'ago | il risultato conferma la tabella del livello 2 sul materiale quasi pertinente? |
| 4 | Hsieh e altri, 2024 (RULER), introduzione e tabella principale | 40 min | la differenza fra lunghezza dichiarata ed effettiva | che cosa significa «effettiva», operativamente? |
| 5 | Le vostre note editoriali, sezione «Che cosa misura la variabilità del livello B, rivisto» ([A31_note-editoriali.md](REPO:data/trascrizioni/A31_note-editoriali.md)) | 20 min | la distinzione fra norma silenziosa e norma contraddittoria | quale dei tre difetti elencati è un problema di contesto, nel senso di questa lezione? |

## Percorsi trasversali che passano da qui

- **Capire perché il modello regolarizza e allucina** (moduli 3 → 4 → 6 → 8): il conflitto su `perficione` mostra un modello che, davanti a due risposte, sceglie quella più concreta e più vicina; la forma attesa vince quando il contesto la sostiene.
- **Costruire un agente per la trascrizione** (moduli 4 → 7 → 8 → 9): un agente accumula contesto a ogni passo, e quindi accumula diluizione, distrazione e possibilità di avvelenamento; la progettazione delle lezioni 8.5 e 8.6 nasce da qui.
- **La matematica minima** (moduli 1 → 4 → 8): la formula eˢ / (eˢ + n · eᵈ) è la softmax della lezione 4.2 applicata al problema del contesto lungo.

## Laboratorio 8.3 · L'ago, il pagliaio e il conflitto

**Che cosa vi serve**: Python 3, un modello in chat con una finestra ampia. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Copiate il programma in `diluizione.py` ed eseguitelo senza argomenti.

```python
# Quanta attenzione riceve l'informazione giusta quando il contesto si riempie.
# Una sola chiave "giusta" (punteggio s) e n chiavi di contorno (punteggio d):
# la softmax dà alla chiave giusta il peso e^s / (e^s + n * e^d).
import math, random, sys
from pathlib import Path

def peso_ago(s, d, n):
    return math.exp(s) / (math.exp(s) + n * math.exp(d))

print("peso della riga giusta, con distanza di punteggio s - d")
print(f"{'righe di contorno':>18} {'s-d = 3':>9} {'s-d = 1':>9}")
for n in [10, 100, 1_000, 10_000, 100_000]:
    print(f"{n:>18} {peso_ago(3, 0, n):>9.2%} {peso_ago(1, 0, n):>9.2%}")

# Conflitto: due enunciati che rispondono alla stessa domanda in modo opposto.
# Con punteggi vicini, l'attenzione si divide quasi a metà.
regole = {"§ 1: non cambiare la qualità di una vocale": 2.1,
          "tabella N4: perficione -> perfezione": 2.0}
z = sum(math.exp(v) for v in regole.values())
print("\nconflitto fra due enunciati:")
for r, v in regole.items():
    print(f"  {math.exp(v) / z:5.1%}  {r}")

# Un "pagliaio" da incollare in una chat vera: una decisione fra molte righe di routine.
def pagliaio(righe, posizione, seme=1):
    random.seed(seme)
    carte = ["c. 3v", "c. 4r", "c. 4v", "c. 5r"]
    testo = [f"riga {i + 1}: {random.choice(carte)}, r. {random.randint(1, 18)}, "
             f"nessuna divergenza fra le passate" for i in range(righe)]
    testo[posizione] = (f"riga {posizione + 1}: DECISIONE dell'editore: a c. 4r r. 10 "
                        f"si conserva «segne», forma del testimone")
    return "\n".join(testo)

esempio = pagliaio(9, 4)
print("\n" + esempio)

# Con una cartella come argomento, scrive tre pagliai da 2000 righe:
# la decisione all'inizio, a metà, alla fine.
if len(sys.argv) > 1:
    cartella = Path(sys.argv[1])
    for nome, pos in [("inizio", 10), ("mezzo", 1000), ("fine", 1990)]:
        f = cartella / f"pagliaio_{nome}.txt"
        f.write_text(pagliaio(2000, pos), encoding="utf-8")
        print(f"scritto {f.name}: {len(f.read_text(encoding='utf-8').split())} parole, decisione alla riga {pos + 1}")
```

Dovete ottenere:

```
peso della riga giusta, con distanza di punteggio s - d
 righe di contorno   s-d = 3   s-d = 1
                10    66.76%    21.37%
               100    16.73%     2.65%
              1000     1.97%     0.27%
             10000     0.20%     0.03%
            100000     0.02%     0.00%

conflitto fra due enunciati:
  52.5%  § 1: non cambiare la qualità di una vocale
  47.5%  tabella N4: perficione -> perfezione

riga 1: c. 4r, r. 3, nessuna divergenza fra le passate
riga 2: c. 4v, r. 4, nessuna divergenza fra le passate
riga 3: c. 5r, r. 15, nessuna divergenza fra le passate
riga 4: c. 5r, r. 13, nessuna divergenza fra le passate
riga 5: DECISIONE dell'editore: a c. 4r r. 10 si conserva «segne», forma del testimone
riga 6: c. 5r, r. 1, nessuna divergenza fra le passate
riga 7: c. 5r, r. 14, nessuna divergenza fra le passate
riga 8: c. 3v, r. 15, nessuna divergenza fra le passate
riga 9: c. 4v, r. 8, nessuna divergenza fra le passate
```

Domanda: con s − d = 3, quante righe di contorno bastano perché la riga giusta riceva meno di un sesto dell'attenzione?

<details><summary>Risposta</summary>

Circa cento: con 100 righe la quota è 16,73%, appena sopra un sesto (16,67%); con qualche riga in più scende sotto. Cento righe di routine sono una sessione di validazione di mezza giornata.
</details>

### Passo 2. Un modello più deciso

Aggiungete una terza colonna con s − d = 6: nella riga del ciclo `print`, dopo `{peso_ago(1, 0, n):>9.2%}`, aggiungete ` {peso_ago(6, 0, n):>9.2%}`. La tabella deve diventare:

```
                10    66.76%    21.37%    97.58%
               100    16.73%     2.65%    80.14%
              1000     1.97%     0.27%    28.75%
             10000     0.20%     0.03%     3.88%
            100000     0.02%     0.00%     0.40%
```

Domanda: un modello che distingue nettamente la riga giusta è immune dalla diluizione?

<details><summary>Risposta</summary>

No: è molto più resistente, ma con diecimila righe di contorno anche lui dà alla riga giusta meno del 4% dell'attenzione. I modelli veri imparano a rendere i punteggi netti, e per questo reggono contesti lunghi meglio di questa caricatura; ma la diluizione non sparisce, si sposta più in là.
</details>

### Passo 3. Scrivere la gerarchia

Togliete la colonna del passo 2. Nel dizionario `regole`, portate il punteggio del § 1 da `2.1` a `3.0`: simula l'effetto della frase del Prompt B v2.3 «quando un esempio contraddice la prova, la prova vince». Il conflitto deve diventare:

```
conflitto fra due enunciati:
  73.1%  § 1: non cambiare la qualità di una vocale
  26.9%  tabella N4: perficione -> perfezione
```

Domanda: se la gerarchia scritta porta il principio al 73%, perché il Prompt B v2.3 ha anche tolto l'esempio dalla tabella?

<details><summary>Risposta</summary>

Perché un 27% residuo è ancora molto: su quattro passate, una potrebbe seguire l'esempio. Togliere l'enunciato contraddittorio elimina il conflitto alla radice; la gerarchia serve per i conflitti che nessuno ha ancora visto. Le due misure si completano.
</details>

### Passo 4. Costruite tre pagliai

Eseguite il programma passando una cartella di lavoro: `python3 diluizione.py .` (il punto indica la cartella corrente). Alla fine dell'output compaiono tre righe:

```
scritto pagliaio_inizio.txt: 22004 parole, decisione alla riga 11
scritto pagliaio_mezzo.txt: 22004 parole, decisione alla riga 1001
scritto pagliaio_fine.txt: 22004 parole, decisione alla riga 1991
```

Domanda: perché i tre file hanno lo stesso numero di parole?

<details><summary>Risposta</summary>

Perché sono generati con lo stesso seme casuale e differiscono solo per la posizione della riga con la decisione, che sostituisce una riga di routine. Così l'unica variabile dell'esperimento è la posizione: è il disegno sperimentale di *Lost in the Middle*.
</details>

### Passo 5. La prova con un modello vero

Aprite tre chat nuove con lo stesso modello. In ciascuna incollate uno dei tre file e chiedete: «Che cosa ha deciso l'editore per c. 4r r. 10?». Poi, in tre altre chat nuove, fate una domanda che **non** ripete le parole dell'ago: «Quale forma non standard è stata mantenuta in questo registro, e dove?».

<details><summary>Che cosa osservare</summary>

Con la prima domanda è probabile che un modello recente risponda bene in tutte e tre le posizioni: l'ago contiene «c. 4r r. 10» e la parola «DECISIONE», e trovarlo è un compito di copia. Con la seconda domanda il compito è più difficile, perché bisogna capire che «si conserva `segne`, forma del testimone» risponde a «forma non standard mantenuta». Se vedete differenze fra le posizioni, è più facile vederle qui. Annotate il modello, la data e gli esiti: non generalizzate da una prova sola, ma confrontate con quello che dicono RULER e NoLiMa al livello 3.
</details>
