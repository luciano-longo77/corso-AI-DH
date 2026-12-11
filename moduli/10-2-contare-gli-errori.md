# Lezione 10.2 · Contare gli errori: CER, WER e la tassonomia

**Parte**: Modulo 10 · Valutare modelli e agenti · lezione 2 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, 45 minuti · laboratorio, un'ora e mezza
**Percorsi**: P4, P2

## Dove eravamo rimasti

Nella lezione precedente abbiamo imparato a diffidare dei numeri degli altri. Un benchmark generale dice il livello di un modello, non il suo valore sul vostro compito; e per il vostro compito serve una valutazione costruita apposta, con cinque ingredienti: un riferimento, una metrica, un'interpretazione corretta della ripetizione, una stima dell'incertezza, un giudizio controllato.

Il riferimento ce l'avete: la diplomatica validata sull'originale. Oggi costruiamo il secondo ingrediente, la metrica. La domanda è in apparenza banale: date due righe, quella giusta e quella del modello, *quanti errori ci sono?* Vedrete che contare gli errori richiede già una piccola teoria, e che il numero che ne esce, da solo, può essere molto fuorviante.

## Livello 1 · Essenziale

### Una riga di c. 4r

Partiamo da una riga vera. La diplomatica validata di c. 4r dice:

> diede segne della futura Santità

Immaginate che un modello abbia scritto:

> diede segno della futura Santità

È un errore documentato: le vostre note editoriali registrano che Gemini, all'unità cc. 3v-4r, ha scritto `segno` per `segne` due volte su due. Ora la domanda: quanto è grave questo errore, espresso con un numero?

Una prima risposta: è sbagliata una parola su cinque. Venti per cento. Una seconda risposta: è sbagliata una lettera su trentadue. Tre per cento. Entrambe sono corrette, e misurano cose diverse. La prima è il **tasso di errore sulle parole**, WER (*word error rate*); la seconda il **tasso di errore sui caratteri**, CER (*character error rate*). Sono le due misure standard per chi valuta il riconoscimento automatico della scrittura, l'HTR (*handwritten text recognition*), e prima ancora il riconoscimento del parlato, da cui viene il WER.

### Che cosa vuol dire «contare gli errori»

Con una riga sola e un errore solo è facile. Ma provate con questa coppia, anch'essa costruita con errori documentati nelle note di cc. 4v-5r:

> RIF: Gesù, à fondare, Colleggio e Casa /
> MOD: Gesù, à fondare Collegio e Casa /

Che cosa è successo? Manca una virgola dopo `fondare`, e manca una `g` in `Colleggio`. Due errori. Ma come fa una macchina a saperlo? Non può confrontare il primo carattere con il primo, il secondo con il secondo, e così via: appena manca la virgola, tutti i caratteri successivi risultano «spostati» di una posizione e sembrerebbero tutti sbagliati.

Serve un'idea migliore, e l'idea è questa: **chiedersi qual è il numero minimo di operazioni elementari che trasforma una riga nell'altra.** Le operazioni elementari sono tre:

- **sostituire** un carattere con un altro (`e` diventa `o`);
- **cancellare** un carattere (la virgola sparisce);
- **inserire** un carattere (compare una lettera in più).

Il numero minimo di queste operazioni si chiama **distanza di modifica**, o **distanza di Levenshtein**, dal matematico sovietico che la descrisse negli anni Sessanta. Fra `segne` e `segno` la distanza è 1: una sostituzione. Fra le due righe di c. 5r è 2: due cancellazioni.

Pensatela come il lavoro di un correttore di bozze. Il correttore non riscrive la riga: fa il minimo di segni necessari per raddrizzarla. La distanza di modifica conta i segni del correttore.

### Dal conteggio al tasso

Un numero assoluto di errori non basta, perché due errori in una riga di trenta caratteri non sono come due errori in una pagina. Si divide allora per la lunghezza del riferimento:

CER = (sostituzioni + cancellazioni + inserzioni) ÷ numero di caratteri del riferimento

Il WER è la stessa cosa fatta sulle parole invece che sui caratteri: si spezza il testo in parole, e una parola diversa conta come una sostituzione intera.

Per le nostre righe, il programma del laboratorio dà questi valori:

| riga di riferimento | riga del modello | CER | WER |
|---|---|---|---|
| diede segne della futura Santità | diede segno della futura Santità | 3,1% | 20,0% |
| cose di deuotione, fu sempre diuotis/ | cose di deuotione, fù sempre diuotis/ | 2,7% | 16,7% |
| Gesù, à fondare, Colleggio e Casa / | Gesù, à fondare Collegio e Casa / | 5,7% | 28,6% |
| maritarla in compagnia di un'altra / | maritarla in compagnia di un altra / | 2,8% | 33,3% |

Guardate la differenza fra le due colonne. Il CER è piccolo, perché un errore tocca un carattere su trenta. Il WER è grande, perché un carattere sbagliato rende sbagliata un'intera parola, e le righe hanno poche parole. Nessuna delle due è «quella vera». Il CER è più adatto a misurare la *lettura*, segno per segno; il WER è più vicino all'esperienza di chi deve *usare* il testo, per cercarlo o indicizzarlo, dove una parola con una lettera sbagliata è una parola persa.

Fate una prova adesso, prima di andare avanti: il calcolatore di CER della pagina accetta due testi, calcola CER e WER ed evidenzia le differenze. Incollate la riga di riferimento e quella del modello di una delle righe della tabella, e controllate di ritrovare gli stessi numeri. Poi provate a togliere o aggiungere uno spazio, e guardate come si muove il WER.

### Due errori dello stesso peso, e del peso più diverso

Ed eccoci al cuore della lezione. Aggiungiamo una quinta coppia, anche questa con un errore documentato nelle vostre note, il «Biata» delle unità 1-4:

> RIF: francesco Riata della Compagnia
> MOD: francesco Biata della Compagnia

CER 3,2%. Praticamente lo stesso di `segne` → `segno`, che faceva 3,1%. Per il CER sono errori equivalenti: una sostituzione di una lettera in una riga di trenta caratteri.

Per voi sono equivalenti? No, e il motivo è scritto nelle vostre note editoriali con grande precisione. Sono due **meccanismi d'errore distinti**. `Biata` per `Riata` è un'oscillazione paleografica: la `R` e la `B` si somigliano nella mano, il modello è incerto, e spesso l'incertezza si vede, perché passate diverse danno lezioni diverse. `segno` per `segne` è una **regolarizzazione verso il previsto**: il modello non è incerto, è sicuro, e scrive la forma attesa al posto di quella del testimone. Le note lo dicono così: «Nessun controllo di coerenza può intercettarli, perché l'errore è esattamente ciò su cui i modelli concordano».

E c'è di più. `segne` è una forma medio-dialettale del testimone: regolarizzarla cancella un dato linguistico. Un editore che non la ricontrolla perde proprio l'informazione per cui si fa un'edizione diplomatica.

Il CER non vede niente di tutto questo. Conta i segni del correttore, non il loro significato.

### Per questo serve una tassonomia

La soluzione non è buttare il CER, che resta utilissimo per confrontare modelli e per seguire l'andamento nel tempo. La soluzione è affiancargli una **tassonomia degli errori**: un vocabolario chiuso di tipi, ciascuno con il suo significato editoriale. Il vostro protocollo ce l'ha già. È il campo `TIPO_ERRORE` del log, con valori come `confusione_grafica`, `accentazione_errata`, `maiuscola_minuscola_errata`, `normalizzazione_indebita`, `grafia_errata`. E ha una metrica costruita su quella tassonomia: la **densità di intervento**, D = interventi ÷ (parole/1000), calcolata per classe e per modello.

Notate la differenza di filosofia. Il CER risponde alla domanda: *quanto è lontano il testo del modello da quello giusto?* La densità di intervento risponde a un'altra domanda: *quanto lavoro editoriale resta, e di che tipo?* La prima è una misura di distanza fra stringhe. La seconda è una misura del lavoro dell'editore. Vi servono entrambe, e nel laboratorio scriverete una prima, grossolana, tassonomia automatica che fa da ponte fra le due.

### Verifica

<details><summary>Che cos'è la distanza di Levenshtein, detta con l'immagine del correttore di bozze?</summary>

È il numero minimo di segni di correzione (sostituire, cancellare, inserire un carattere) necessari per trasformare la riga del modello in quella giusta.
</details>

<details><summary>Perché nella stessa riga il WER è molto più alto del CER?</summary>

Perché un solo carattere sbagliato rende sbagliata un'intera parola, e una riga contiene molti caratteri ma poche parole. Lo stesso errore pesa per un carattere su trenta e per una parola su cinque.
</details>

<details><summary>`Biata` per `Riata` e `segno` per `segne` hanno quasi lo stesso CER. Perché per l'editore non sono equivalenti?</summary>

Il primo è un'oscillazione paleografica, spesso visibile perché le passate divergono. Il secondo è una regolarizzazione sicura e stabile, su cui i modelli concordano, che cancella una forma del testimone. Il CER conta i caratteri, non il meccanismo né il peso editoriale.
</details>

### Riepilogo in cinque righe

1. La distanza di modifica è il numero minimo di sostituzioni, cancellazioni e inserzioni fra due testi.
2. CER e WER dividono quella distanza per la lunghezza del riferimento, in caratteri o in parole.
3. Lo stesso errore dà un CER piccolo e un WER grande: misurano la lettura e l'usabilità.
4. Errori con lo stesso CER possono avere meccanismi e pesi editoriali opposti.
5. Per questo il CER va affiancato da una tassonomia, come il `TIPO_ERRORE` del vostro log, e da una misura del lavoro editoriale, come la densità D.

## Livello 2 · Approfondito

### Il CER di un brano intero

Per un brano non si fa la media dei CER delle righe. Si sommano le distanze e si divide per il totale dei caratteri. Per le prime quattro righe della tabella: 5 operazioni su 140 caratteri, CER 3,6%. La differenza conta quando le righe hanno lunghezze molto diverse: la media dei CER darebbe a una riga di tre caratteri lo stesso peso di una di quaranta.

Una conseguenza meno nota: il CER **può superare il 100%**. Se il modello inserisce molto testo che non c'è (una riga allucinata, una riga ripetuta) le inserzioni si sommano senza limite, mentre il denominatore resta la lunghezza del riferimento. Un CER sopra il 100% non è un errore di calcolo: è il segno che il modello ha scritto più di quanto c'era da leggere.

### La normalizzazione cambia il numero

Prima di calcolare un CER bisogna decidere che cosa conta come differenza. Maiuscole e minuscole contano? La punteggiatura? Le barre `/` che nella vostra diplomatica segnano il fine riga? Gli spazi doppi?

Nel laboratorio applichiamo una normalizzazione tipica dei confronti HTR, tutto minuscolo e senza punteggiatura, e il CER del brano scende dal 3,6% al 3,0%. Non è cambiato il modello: è cambiata la regola. Per la vostra diplomatica questa normalizzazione sarebbe sbagliata, perché il Prompt A prescrive «punteggiatura, maiuscole e unione/separazione originali», e il lotto 1 ha `maiuscola_minuscola_errata` come classe peggiore del livello A, con D = 25,8. Normalizzare le maiuscole vorrebbe dire non misurare il problema principale.

La regola pratica: **un CER senza la sua normalizzazione dichiarata non è confrontabile con nessun altro CER.** Quando leggete che un modello HTR ha un certo CER, chiedete come è stato calcolato.

### Il WER e la segmentazione

Guardate la quarta riga della tabella: `un'altra` contro `un altra`. Il CER è 2,8%: un apostrofo diventato spazio, una sostituzione. Il WER è 33,3%: per le parole, `un'altra` è una parola e `un altra` sono due, quindi il programma trova un'inserzione e una sostituzione, due errori su sei parole.

È un caso tipico della classe `unione_separazione_errata` del vostro vocabolario. E mostra che il WER è molto sensibile alle decisioni di segmentazione, che nel vostro testo sono frequenti e delicate: `o vero` e `overo`, `gentil'uomo` e `gentil uomo`, la parola spezzata a fine riga e quella ricomposta al confine di carta.

### Nel vostro lavoro: CER e densità sullo stesso lotto

Proviamo un confronto d'ordine di grandezza. Il lotto 1, al livello A, ha 68 interventi su punti distinti in 969 parole: D = 70,2, cioè un intervento ogni 22 parole circa. Supponete, per semplicità, che una parola della diplomatica occupi in media sei caratteri spazio compreso: il lotto avrebbe allora circa 5.800 caratteri. Se la maggior parte degli interventi tocca un solo carattere (un accento, una maiuscola, una lettera), il CER corrispondente sarebbe intorno all'uno per cento. È una stima, non una misura, ma basta per l'argomento.

Un CER dell'uno per cento, nel mondo dell'HTR, suona come un ottimo risultato. Eppure, per il vostro protocollo, D = 70 è quattordici volte la soglia θ = 5, e nessuna classe del lotto 1 è stabilizzata. Le due misure non si contraddicono: dicono cose diverse. Il CER dice che il testo è *quasi giusto*. La densità dice che l'editore deve intervenire *ogni 22 parole*, e che quindi la trascrizione non è delegabile. È la conclusione di PARAMETRI.md: «l'applicazione della norma è delegabile, la lettura dall'immagine no».

### Nel vostro lavoro: dove la tassonomia supera la stringa

C'è un altro punto in cui la tassonomia fa ciò che nessuna distanza fra stringhe può fare. Le vostre note registrano che lo stesso modello ha ridotto la geminata di `Colleggio` due volte nella stessa unità: al livello A leggendo dall'immagine (`A-044`) e al livello B applicando la norma (`B-012`). Per il CER sono due errori di un carattere, in due file diversi, senza relazione. Per la tassonomia, con il campo `NOTE` e la `DECISIONE_EDITORIALE`, sono la stessa attesa che agisce due volte. È questa connessione, non il numero, a dire all'editore dove guardare nel lotto successivo.

### Verifica

<details><summary>Perché il CER di un brano non è la media dei CER delle righe?</summary>

Perché la media darebbe lo stesso peso a righe di lunghezza molto diversa. Il CER di un brano si calcola sommando le operazioni e dividendo per il totale dei caratteri del riferimento.
</details>

<details><summary>Che cosa succede al CER del vostro lotto se si ignorano le maiuscole?</summary>

Scende, ma smette di misurare la classe peggiore del livello A, `maiuscola_minuscola_errata`. Per una diplomatica che conserva le maiuscole originali questa normalizzazione non è ammissibile.
</details>

<details><summary>Un CER dell'1% e una densità di 70 interventi per mille parole possono descrivere lo stesso testo?</summary>

Sì. Il primo misura la distanza in caratteri, il secondo il numero di interventi editoriali per parola. Pochi caratteri sbagliati, sparsi su molte parole, danno un CER basso e una densità alta.
</details>

## Livello 3 · Esperto

### L'algoritmo

La distanza di Levenshtein si calcola con la **programmazione dinamica**, nella forma nota come algoritmo di Wagner e Fischer (1974). Si costruisce una tabella D di (n + 1) × (m + 1) caselle, dove n e m sono le lunghezze delle due stringhe. La casella D[i][j] contiene la distanza fra i primi i caratteri del riferimento e i primi j del modello. La prima riga e la prima colonna valgono 0, 1, 2, …, perché trasformare una stringa vuota in una di j caratteri richiede j inserzioni. Ogni altra casella si riempie così:

D[i][j] = min( D[i−1][j] + 1, D[i][j−1] + 1, D[i−1][j−1] + c )

dove c vale 0 se i due caratteri sono uguali e 1 se sono diversi. Il primo termine è una cancellazione, il secondo un'inserzione, il terzo una sostituzione o una corrispondenza. La distanza è la casella in basso a destra. Ripercorrendo la tabella all'indietro, dalla casella finale verso l'origine, si ricostruisce l'**allineamento**, cioè quali operazioni sono state fatte e dove: è quello che fa il programma del laboratorio, e quello che il calcolatore di CER della pagina usa per evidenziare le differenze.

Il costo è proporzionale a n × m. Per una riga è nulla; per una pagina intera trattata come un'unica stringa di qualche migliaio di caratteri sono milioni di caselle, ancora gestibili. Per questo il CER si calcola in genere riga per riga, quando l'allineamento delle righe è noto, e si sommano i risultati.

### Allineamenti equivalenti

L'allineamento minimo non è sempre unico. Per `un'altra` contro `un altra`, a livello di parole, il programma trova «inserzione di `un` + sostituzione di `un'altra` con `altra`», ma «sostituzione di `un'altra` con `un` + inserzione di `altra`» costa lo stesso. La distanza è la stessa, l'evidenziazione cambia. Se costruite una tassonomia automatica sopra l'allineamento, come nel passo 4 del laboratorio, ricordate che la classificazione dipende da quale allineamento l'algoritmo sceglie fra quelli equivalenti.

### Unicode: la stessa lettera, due codifiche

Un dettaglio tecnico che riguarda direttamente il vostro testo, pieno di accenti: in Unicode la `ù` si può scrivere come un solo carattere, oppure come `u` seguita da un accento grave «combinante». A schermo sono identiche. Per il confronto no: nel laboratorio una riga di tredici caratteri, «dieci fù mesa», confrontata con sé stessa in forma scomposta, dà CER 15,4%, due operazioni. La soluzione è normalizzare entrambe le stringhe nella stessa **forma canonica**, di solito quella composta (NFC), prima di confrontarle. È una normalizzazione che non cambia il testo ma solo la sua codifica, e va fatta sempre.

### Distanze pesate e misure senza ordine

Due estensioni utili. La prima è la **distanza pesata**: si assegna a ogni operazione un costo diverso secondo la classe, per esempio 0,5 per un accento e 2 per una lettera di un nome proprio. È un modo di portare un po' di tassonomia dentro la distanza, ma i pesi sono una scelta editoriale e vanno dichiarati. La seconda riguarda l'**ordine di lettura**. Se un modello trascrive le righe giuste in ordine sbagliato, o mette il richiamo nel posto sbagliato, il CER a livello di pagina esplode, perché l'allineamento lineare non sa spostare blocchi. Per questo nelle valutazioni HTR si usano anche misure che confrontano i testi come insiemi di parole, senza ordine, così da separare l'errore di lettura dall'errore di ordinamento.

### Letture del livello 3

- Wagner e Fischer, *The String-to-String Correction Problem*, Journal of the ACM, 1974.
- Neudecker e altri, *A Survey of OCR Evaluation Tools and Metrics*, 2021: una rassegna delle misure usate per OCR e HTR, con le loro varianti.
- La documentazione della libreria Python `jiwer`, che calcola WER e CER: leggete quali trasformazioni applica al testo prima del confronto.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Il calcolatore di CER della pagina, con le cinque coppie della tabella | 20 min | come sono evidenziate le differenze | l'evidenziazione corrisponde alle operazioni stampate dal programma? |
| 2 | Wikipedia, voce *Levenshtein distance* (in inglese), sezione sull'algoritmo iterativo con matrice completa | 30 min | la tabella riempita per un esempio | sapreste riempirla a mano per `segne` e `segno`? |
| 3 | La documentazione di Transkribus sul CER dei modelli | 30 min | come la piattaforma riporta il CER di un modello sul set di validazione | quale normalizzazione applica? |
| 4 | Neudecker e altri, 2021 | 60 min | le misure diverse dal CER | quale misura separa l'errore di lettura dall'errore di ordine? |
| 5 | Nel repository: [data dictionary](REPO:schema/data-dictionary.md), «Vocabolari controllati» e «Metrica» | 30 min | il vocabolario di `TIPO_ERRORE` e la regola di deduplica | perché il numeratore di D è l'intervento distinto e non l'evento registrato? |

## Percorsi trasversali che passano da qui

- **Misurare e fidarsi (valutazione)** (moduli 6 → 10 → 12 → 13): qui si costruisce la metrica; nel progetto finale la userete sulle cc. 5v-6r.
- **Dal manoscritto al modello (token, vettori, generazione, visione)** (moduli 3 → 4 → 6 → 10): nel modulo 6 avete visto come il modello legge un'immagine e dove sbaglia; qui si impara a contare quegli sbagli e a distinguerne i meccanismi.

## Laboratorio 10.2 · Un calcolatore di CER, e i suoi limiti

**Che cosa vi serve**: Python 3, il calcolatore di CER della pagina. **Tempo**: un'ora e mezza.

### Passo 1. Eseguite il programma

Copiate il programma in `cer_wer.py` ed eseguitelo con `python3 cer_wer.py`.

```python
# CER e WER con la distanza di Levenshtein, e l'allineamento che la giustifica.
# Le righe di riferimento sono della diplomatica validata di A 31 (c. 4r, c. 5r).
# Le righe "del modello" sono COSTRUITE mettendo insieme errori documentati
# nelle note editoriali (segno per segne, fù per fu, Collegio, un altra...).

def allinea(ref, hyp):
    """Distanza di Levenshtein fra due sequenze e lista delle operazioni."""
    n, m = len(ref), len(hyp)
    D = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        D[i][0] = i
    for j in range(m + 1):
        D[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            costo = 0 if ref[i - 1] == hyp[j - 1] else 1
            D[i][j] = min(D[i - 1][j] + 1,          # cancellazione
                          D[i][j - 1] + 1,          # inserzione
                          D[i - 1][j - 1] + costo)  # sostituzione o uguale
    # ripercorre la tabella all'indietro per ricostruire le operazioni
    ops, i, j = [], n, m
    while i > 0 or j > 0:
        if i > 0 and j > 0 and D[i][j] == D[i - 1][j - 1] + (ref[i - 1] != hyp[j - 1]):
            if ref[i - 1] != hyp[j - 1]:
                ops.append(("S", ref[i - 1], hyp[j - 1]))
            i, j = i - 1, j - 1
        elif i > 0 and D[i][j] == D[i - 1][j] + 1:
            ops.append(("C", ref[i - 1], "")); i -= 1
        else:
            ops.append(("I", "", hyp[j - 1])); j -= 1
    return D[n][m], ops[::-1]

def cer(ref, hyp):
    d, ops = allinea(list(ref), list(hyp))
    return d / len(ref), ops

def wer(ref, hyp):
    d, ops = allinea(ref.split(), hyp.split())
    return d / len(ref.split()), ops

coppie = [
    ("diede segne della futura Santità", "diede segno della futura Santità"),
    ("cose di deuotione, fu sempre diuotis/", "cose di deuotione, fù sempre diuotis/"),
    ("Gesù, à fondare, Colleggio e Casa /", "Gesù, à fondare Collegio e Casa /"),
    ("maritarla in compagnia di un'altra /", "maritarla in compagnia di un altra /"),
]
for ref, hyp in coppie:
    c, ops_c = cer(ref, hyp)
    w, ops_w = wer(ref, hyp)
    print(f"RIF  {ref}\nMOD  {hyp}")
    print(f"     CER {c:.1%}  operazioni {ops_c}")
    print(f"     WER {w:.1%}  operazioni {ops_w}\n")

# Il CER di un intero brano: si sommano le distanze e si divide per i caratteri.
tot_d = sum(allinea(list(r), list(h))[0] for r, h in coppie)
tot_n = sum(len(r) for r, h in coppie)
print(f"brano di 4 righe: {tot_d} operazioni su {tot_n} caratteri, CER {tot_d / tot_n:.1%}")
```

Dovete ottenere:

```
RIF  diede segne della futura Santità
MOD  diede segno della futura Santità
     CER 3.1%  operazioni [('S', 'e', 'o')]
     WER 20.0%  operazioni [('S', 'segne', 'segno')]

RIF  cose di deuotione, fu sempre diuotis/
MOD  cose di deuotione, fù sempre diuotis/
     CER 2.7%  operazioni [('S', 'u', 'ù')]
     WER 16.7%  operazioni [('S', 'fu', 'fù')]

RIF  Gesù, à fondare, Colleggio e Casa /
MOD  Gesù, à fondare Collegio e Casa /
     CER 5.7%  operazioni [('C', ',', ''), ('C', 'g', '')]
     WER 28.6%  operazioni [('S', 'fondare,', 'fondare'), ('S', 'Colleggio', 'Collegio')]

RIF  maritarla in compagnia di un'altra /
MOD  maritarla in compagnia di un altra /
     CER 2.8%  operazioni [('S', "'", ' ')]
     WER 33.3%  operazioni [('I', '', 'un'), ('S', "un'altra", 'altra')]

brano di 4 righe: 5 operazioni su 140 caratteri, CER 3.6%
```

Domanda: nella terza riga, perché il WER conta `fondare,` contro `fondare` come una parola sbagliata?

<details><summary>Risposta</summary>

Perché `split()` spezza solo sugli spazi, e la virgola resta attaccata alla parola. Per il WER `fondare,` e `fondare` sono due parole diverse. È una scelta di segmentazione: molti strumenti separano la punteggiatura prima di calcolare il WER, e il risultato cambia.
</details>

### Passo 2. Normalizzate e guardate il numero cambiare

In fondo al programma aggiungete:

```python
import string
def normalizza(s):
    s = s.lower()
    return "".join(ch for ch in s if ch not in string.punctuation + "/")
tot_d = sum(allinea(list(normalizza(r)), list(normalizza(h)))[0] for r, h in coppie)
tot_n = sum(len(normalizza(r)) for r, h in coppie)
print(f"normalizzato: {tot_d} operazioni su {tot_n} caratteri, CER {tot_d / tot_n:.1%}")
```

L'ultima riga stampata deve essere `normalizzato: 4 operazioni su 133 caratteri, CER 3.0%`. Domanda: quale errore è sparito, e perché questa normalizzazione non va usata per la vostra diplomatica?

<details><summary>Risposta</summary>

È sparita la virgola mancante dopo `fondare`, perché la punteggiatura è stata tolta da entrambe le righe. Anche l'apostrofo di `un'altra` è stato tolto, e lo spazio che lo sostituiva nella riga del modello resta un'operazione: per questo le operazioni passano da 5 a 4 e non a 3. La diplomatica conserva punteggiatura e maiuscole originali: normalizzarle vorrebbe dire non misurare classi intere del vostro log, a cominciare da `maiuscola_minuscola_errata` e `punteggiatura_errata`.
</details>

### Passo 3. Due errori, lo stesso CER

Aggiungete alla lista `coppie`, come ultimo elemento:

```python
    ("francesco Riata della Compagnia", "francesco Biata della Compagnia"),
```

e nella riga di stampa del brano sostituite `brano di 4 righe` con `brano di {len(coppie)} righe`. Eseguite. La nuova coppia deve dare `CER 3.2%  operazioni [('S', 'R', 'B')]` e `WER 25.0%`, e le due righe finali diventano:

```
brano di 5 righe: 6 operazioni su 171 caratteri, CER 3.5%
normalizzato: 5 operazioni su 164 caratteri, CER 3.0%
```

Domanda: confrontate `Riata` → `Biata` con `segne` → `segno`. Quale dei due errori vi preoccupa di più per un lotto futuro, e perché il CER non può dirvelo?

<details><summary>Risposta</summary>

Preoccupa di più `segno`, perché è una regolarizzazione stabile: le note registrano che Gemini l'ha prodotta due volte su due, e un errore su cui le passate concordano non viene segnalato da nessun controllo di coerenza. `Biata` è un'oscillazione paleografica, che tende a variare fra le passate e quindi a farsi notare. Il CER vede in entrambi i casi una sostituzione di un carattere: non sa nulla della stabilità, né del fatto che `segne` è una forma del testimone da proteggere.
</details>

### Passo 4. Una tassonomia automatica

In fondo al programma aggiungete:

```python
import unicodedata
from collections import Counter

def base(ch):
    return "".join(c for c in unicodedata.normalize("NFD", ch)
                   if not unicodedata.combining(c))

def classe(op):
    tipo, r, h = op
    segni = set(string.punctuation + " /")
    if r in segni or h in segni:
        return "punteggiatura o spazio"
    if tipo == "S" and base(r) == base(h) and r != h:
        return "accento"
    if tipo == "S" and r.lower() == h.lower():
        return "maiuscola"
    return "lettera"

conteggio = Counter()
for r, h in coppie:
    for op in allinea(list(r), list(h))[1]:
        conteggio[classe(op)] += 1
print(dict(conteggio))
```

L'ultima riga deve essere `{'lettera': 3, 'accento': 1, 'punteggiatura o spazio': 2}`. Domanda: quali classi del vostro `TIPO_ERRORE` questa tassonomia riesce a distinguere, e quale distinzione essenziale le sfugge del tutto?

<details><summary>Risposta</summary>

Riesce ad avvicinare `accentazione_errata`, `maiuscola_minuscola_errata` e, grossolanamente, `punteggiatura_errata` e `unione_separazione_errata`. Mette invece nella stessa classe «lettera» `segno` per `segne`, `Collegio` per `Colleggio` e `Biata` per `Riata`: non distingue la `confusione_grafica` dalla `grafia_errata` né dalla regolarizzazione. Quella distinzione richiede di sapere *perché* il modello ha sbagliato, e la decide l'editore guardando l'originale e il comportamento delle passate. Una tassonomia automatica è un primo smistamento, non una classificazione.

Una nota tecnica: in una versione precedente di questa funzione il controllo era scritto `h in string.punctuation + " /"`. Con `h` vuoto, cioè una cancellazione, l'espressione è sempre vera, perché la stringa vuota è contenuta in ogni stringa; la `g` cancellata di `Colleggio` finiva così fra la punteggiatura. Usare un insieme, `set(...)`, evita l'errore. Controllate sempre una tassonomia automatica su qualche caso noto.
</details>

### Passo 5. Due codifiche della stessa lettera

Aggiungete in fondo:

```python
ref = "dieci fù mesa"
hyp = unicodedata.normalize("NFD", ref)      # ù scritta come u + accento combinante
print(len(ref), len(hyp), ref == hyp)
print(cer(ref, hyp))
print(cer(unicodedata.normalize("NFC", ref), unicodedata.normalize("NFC", hyp)))
```

Le tre righe stampate devono essere `13 14 False`, poi una tupla che comincia con `(0.15384615384615385,` seguita da due operazioni, e infine `(0.0, [])`. Domanda: in quale situazione reale del vostro lavoro può capitare che due testi identici a schermo abbiano codifiche diverse?

<details><summary>Risposta</summary>

Quando i testi vengono da fonti diverse: l'uscita di un modello copiata da un'interfaccia web, un file salvato da un editor su un altro sistema operativo, un testo estratto da un PDF o da un XML. Bastano due strumenti che scelgono forme diverse per lo stesso accento. Per questo, prima di ogni confronto, si normalizzano entrambe le stringhe in NFC.
</details>

### Passo 6. Confrontate con il calcolatore della pagina

Incollate nel calcolatore di CER della pagina, come riferimento, le cinque righe della diplomatica una sotto l'altra, e come testo del modello le cinque righe costruite. Confrontate il CER con il 3,5% del programma, e le differenze evidenziate con le operazioni stampate. Annotate eventuali scarti e provate a spiegarli.

<details><summary>Che cosa osservare</summary>

Se il calcolatore tratta il testo come un'unica stringa, gli a capo contano come caratteri e il totale del denominatore cambia di qualche unità, quindi il CER può differire di qualche decimo. Se applica una normalizzazione (spazi, maiuscole, punteggiatura) lo scarto è maggiore. È lo stesso insegnamento del passo 2, visto da fuori: due strumenti onesti possono dare CER diversi sullo stesso testo, e ciascun numero va riportato con le regole che lo hanno prodotto.
</details>
