# Lezione 11.4 · Dare al modello i documenti giusti: embedding e RAG

**Parte**: Modulo 11 · L'ecosistema · lezione 4 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, 45 minuti · laboratorio, un'ora
**Percorsi**: P2, P3

## Dove eravamo rimasti

Le prime tre lezioni del modulo hanno risposto alla domanda «quale modello, dove, a che prezzo». Con questa lezione cominciamo a rispondere a un'altra domanda: **come si fa a far sapere a un modello qualcosa che non sa?** Le strade sono tre, e le vedremo in ordine: dargli i documenti al momento della domanda (oggi), cambiargli i pesi (lezione 11.5), e scegliere fra le due (lezione 11.6).

Il concetto centrale di oggi si chiama **RAG**, *Retrieval-Augmented Generation*, generazione aumentata dal recupero: prima di far rispondere il modello, si cercano nei vostri documenti i brani pertinenti e glieli si mette davanti. È un'idea semplice, che usa due cose che conoscete già: i vettori e la similarità coseno del modulo 3, e il contesto come unica memoria del modello del modulo 8.

## Livello 1 · Essenziale

### Il modello non ha letto la vostra Nota

Cominciamo da una domanda che un vostro collaboratore potrebbe fare a un modello in chat: «Nella *Nota al testo* di A 31, come si tratta la congiunzione `et` davanti a vocale?».

Il modello non ha mai letto la vostra *Nota*. Non era nei suoi dati di addestramento, e anche se lo fosse stata, lo sarebbe in una versione qualunque. Che cosa farà? Il modulo 6 ve l'ha insegnato: non si ferma, produce la continuazione più probabile. Probabilmente risponderà qualcosa di sensato sulla prassi editoriale italiana in generale, magari giusto per caso, magari no. Ma non vi sta citando la vostra norma. Sta indovinando.

È lo stesso meccanismo della regolarizzazione che conoscete: senza l'informazione specifica, il modello ripiega sul previsto.

### L'esame a libro aperto

Pensate alla differenza fra un esame a memoria e un esame a libro aperto. A memoria, lo studente risponde con quello che ricorda, e se non ricorda inventa qualcosa di plausibile. A libro aperto, prima cerca la pagina giusta, poi la legge, poi risponde. E può anche dire: «la risposta è a pagina 42».

Il RAG trasforma l'interrogazione del modello in un esame a libro aperto. Solo che il libro non lo apre il modello: lo apre un programma, prima, e gli porge le pagine giuste.

### La soluzione più semplice: dargli tutto il libro

Prima di costruire qualunque cosa, fatevi una domanda: il libro entra intero nel contesto? La *Nota al testo* 1.0 è di circa 3.300 parole: poche migliaia di token, una frazione minima della finestra di contesto dei modelli attuali. Il Prompt B, che è la *Nota* resa eseguibile, viene già dato intero al modello in ogni passata.

Quindi, per la *Nota* da sola, la risposta è: sì, mettetela tutta. Non serve nessun recupero, e non c'è il rischio di recuperare il brano sbagliato. Il RAG serve quando i documenti sono troppi per stare nel contesto, o quando metterli tutti costerebbe troppo a ogni domanda: il registro di tutte le decisioni editoriali di 120 manoscritti, le note di un intero corpus, la bibliografia di un progetto, migliaia di carte già validate.

### Come funziona, in sei passi

Il RAG è una catena di sei componenti. Li vediamo con il nostro esempio.

1. **Dividere** (*chunking*). I documenti si tagliano in brani di dimensione gestibile, per esempio 120 parole, o una sezione per brano. La *Nota* diventa 39 brani.
2. **Rappresentare** (*embedding*). Ogni brano diventa un vettore, una lista di numeri. Nel modulo 3 avete visto che testi di significato simile possono avere vettori vicini. Nel nostro laboratorio useremo una rappresentazione più semplice, basata sulle parole, ma il principio è lo stesso.
3. **Indicizzare.** I vettori si conservano in una struttura che permette di trovare in fretta i più vicini a un vettore dato. Per 39 brani basta una lista; per milioni si usano basi di dati apposite, dette vettoriali.
4. **Recuperare.** La domanda diventa anch'essa un vettore, e si prendono i brani con il vettore più simile, misurando la similarità con il coseno.
5. **Riordinare** (*reranking*), facoltativo. Un secondo modello, più lento e più preciso, rilegge i primi candidati e li rimette in ordine.
6. **Generare.** Si costruisce un prompt con i brani recuperati e la domanda, e si chiede al modello di rispondere **solo in base ai brani, citandoli**.

### Il nostro esempio, in numeri

Il laboratorio esegue i primi quattro passi e il sesto (senza la chiamata finale al modello) sulla *Nota al testo*. Alla domanda sulla congiunzione `et` risponde così:

```
39 brani (fisso, parole); domanda: come si tratta la congiunzione et davanti a vocale?
  0.431 | ### N5 · Congiunzione `et` Davanti a consonante > **e**; davanti a voc…
  0.162 | sola è nome comune e va minuscolo anche dove il contesto renda ovvio c…
  0.113 | ### N6 · Accenti, diacritici, apostrofo Si toglie l'accento superfluo …
```

Il primo brano è proprio la classe N5, con un punteggio di 0,431, quasi tre volte quello del secondo. Il secondo brano, che parla di maiuscole, è rumore: condivide con la domanda parole come «si tratta». Al modello arriverebbero i due brani migliori, numerati, e l'istruzione di rispondere citando il numero. La risposta giusta, «davanti a vocale *ed*», è nel brano 1, e voi potreste verificarla in un secondo.

### Che cosa il RAG risolve e che cosa no

Il RAG **riduce** le allucinazioni su ciò che sta nei documenti, perché il modello non deve più ricordare: deve leggere. E permette di aggiornare la conoscenza senza toccare il modello: cambiate la *Nota*, rifate l'indice, e il sistema risponde con la nuova versione.

Ma non le **elimina**, per due ragioni. Il recupero può portare il brano sbagliato, e allora il modello risponde bene alla domanda sbagliata. E il modello può mescolare il brano con ciò che si aspetta, esattamente come all'unità 5 mescolava l'immagine di `fu` con l'attesa di `fù`. Per questo la citazione puntuale non è un ornamento: è ciò che vi permette di controllare.

### Verifica

<details><summary>Quando conviene mettere un documento intero nel contesto invece di costruire un RAG?</summary>

Quando il documento entra comodamente nella finestra di contesto e il costo di inviarlo a ogni domanda è accettabile, come per la *Nota al testo* da sola. Si evita il rischio di recuperare il brano sbagliato.
</details>

<details><summary>Quali sono i sei passi del RAG?</summary>

Dividere i documenti in brani, rappresentarli come vettori, indicizzarli, recuperare i più simili alla domanda, facoltativamente riordinarli con un modello più preciso, e generare la risposta a partire dai brani, citandoli.
</details>

<details><summary>Perché il RAG non elimina le allucinazioni?</summary>

Perché il recupero può portare il brano sbagliato, e perché il modello può mescolare il contenuto del brano con le proprie attese. Le citazioni servono a controllare entrambe le cose.
</details>

### Riepilogo in cinque righe

1. Un modello non conosce i vostri documenti: senza di essi, ripiega sul previsto.
2. Se il documento entra nel contesto, il modo più semplice è darglielo tutto.
3. Il RAG serve quando i documenti sono troppi: si dividono, si trasformano in vettori, si recuperano i più vicini alla domanda.
4. Il modello risponde solo dai brani recuperati, citandoli.
5. Il RAG riduce le allucinazioni sui documenti, non le elimina: le citazioni servono a verificare.

## Livello 2 · Approfondito

### Quando il recupero sbaglia

Il laboratorio vi fa provare altre domande, e alcune falliscono in modo istruttivo. Chiedete: «che cosa si fa delle maiuscole reverenziali?».

```
39 brani (fisso, parole); domanda: che cosa si fa delle maiuscole reverenziali?
  0.174 | ## Indice - [1. Che cosa stai leggendo](#1-che-cosa-stai-leggendo) - […
  0.124 | criteri nella pratica delle edizioni digitali ad accesso aperto — che …
  0.075 | alcun suono** — la *h* di `havea`, la *u* di `haurebbe`, la seconda *t…
```

La sezione giusta è N8, che dice esplicitamente che la «maiuscola reverenziale» va alla minuscola. Non compare fra i primi tre. Perché? Ci sono due ragioni, e tutte e due sono tipiche.

La prima è **lessicale**. La rappresentazione del laboratorio confronta parole intere. La domanda dice «reverenziali», al plurale; la *Nota* dice «reverenziale», al singolare. Per il programma sono due parole diverse, e la parola più informativa della domanda non trova riscontro.

La seconda è di **divisione**. Il primo brano recuperato è l'indice della *Nota*: una lista di titoli che contiene un po' di tutto, e quindi somiglia un po' a ogni domanda. Un buon chunking toglie l'indice, o lo tratta a parte.

Provate ora con i **trigrammi di caratteri**: invece di confrontare parole intere, si confrontano pezzi di tre lettere (`rev`, `eve`, `ver`…). «Reverenziali» e «reverenziale» condividono quasi tutti i trigrammi. Risultato:

```
39 brani (fisso, trigrammi); domanda: che cosa si fa delle maiuscole reverenziali?
  0.263 | ### N8 · Maiuscole e minuscole Il testimone usa la maiuscola come segn…
```

Ora N8 è primo. E i trigrammi hanno un vantaggio speciale per voi: tollerano le grafie. Alla domanda «si scrive perfetione o perfezione?» il punteggio della sezione N4 sale da 0,162 con le parole a 0,400 con i trigrammi, perché `perfetione`, `perfettione` e `perfezione` condividono gran parte dei loro pezzi.

### Lessicale e semantico

I trigrammi aggiustano le varianti grafiche, ma non i sinonimi. «Come si sistemano le lettere grandi per rispetto?» non ha quasi nessuna parola, né trigramma, in comune con «maiuscola reverenziale». Qui serve una rappresentazione **semantica**: un **embedding neurale**, prodotto da un modello addestrato perché frasi di significato simile abbiano vettori vicini. Un tale modello sa, per averlo visto in milioni di testi, che «lettere grandi» e «maiuscole» stanno vicine.

Ma l'embedding neurale ha il difetto opposto: è meno preciso sulle forme esatte. Una sigla come `N4`, un nome come `Riglione`, una forma come `perficione` sono proprio il tipo di stringa che un modello semantico tende a confondere con le vicine. Per questo i sistemi seri usano la **ricerca ibrida**: un punteggio lessicale e uno semantico, combinati. Per un corpus filologico, dove le forme esatte sono il dato, la parte lessicale non è facoltativa.

### Il RAG cita fedelmente anche gli errori

Ecco l'esperimento più importante del laboratorio. Chiedete: «perficione va normalizzato?». Interrogate due indici: uno costruito sulla *Nota al testo* 1.0, uno sul Prompt B v2.3.

Dalla *Nota* il recupero porta la tabella N4, che nella versione 1.0 riporta ancora l'esempio `perficione` > *perfezione*. Dal Prompt B v2.3 porta la riga corretta: «`perficione` **resta** *perficione*, perché `perfezione` cambierebbe anche la vocale (§ 1)».

Le note editoriali raccontano la storia: all'unità 6 tre passate su quattro hanno seguito la tabella N4 e normalizzato, una si è fermata riconoscendo la contraddizione con il § 1, e l'esempio della tabella è stato riconosciuto come «il difetto» e corretto nel Prompt B v2.3. Un RAG costruito sulla *Nota* 1.0 riproporrebbe il difetto con tutta l'autorità di una citazione puntuale.

La lezione è generale: **il RAG non è più affidabile dei documenti che indicizza.** L'indice ha una versione, come il prompt e come il modello, e va dichiarata e rifatta quando i documenti cambiano.

### Nel vostro lavoro: due usi, e un'avvertenza

Per il protocollo il recupero ha due usi naturali.

Il primo è dare al modello, in ogni passata, i documenti che descrivono la mano: il profilo del testimone, e magari le carte già validate più vicine a quella da trascrivere. È ciò che il lotto 2 fa già con il profilo come «terzo input». Finché i documenti sono pochi, si mettono interi; quando le carte validate diventeranno centinaia, si sceglieranno con un recupero.

Il secondo è uno strumento di consultazione della norma per voi e per i collaboratori: una domanda in linguaggio naturale, una risposta che cita la sezione della *Nota* o la voce del registro delle decisioni. Qui le citazioni sono essenziali, e la versione dei documenti indicizzati va mostrata nella risposta.

E l'avvertenza, che viene dai vostri dati. La sessione primaria a contesto esteso, quella che ha in memoria protocollo, norme e unità precedenti, all'unità 6 ha scritto `Ygnatio` per `Ignatio` e `Compagnia` per `compagnia`: «più irregolarità di quanta ce ne sia sulla pagina». Le note concludono che il contesto non elimina il meccanismo dell'attesa, ne inverte il verso. Dare documenti al modello cambia ciò che il modello si aspetta. È utile, ma è un intervento sul modello, e va valutato come una fonte nuova, non presunto neutro.

### Verifica

<details><summary>Perché la domanda sulle «maiuscole reverenziali» fallisce con il confronto per parole intere?</summary>

Perché la *Nota* usa il singolare «reverenziale» e la domanda il plurale: per il programma sono parole diverse. In più l'indice della *Nota*, che contiene un po' di tutto, somiglia a ogni domanda e sale in classifica.
</details>

<details><summary>Perché per un corpus filologico la parte lessicale della ricerca ibrida è indispensabile?</summary>

Perché le forme esatte, le sigle e i nomi propri (`perficione`, `N4`, `Riglione`) sono il dato, e un embedding semantico tende a confonderli con forme vicine. La parte semantica aggiunge i sinonimi, non sostituisce la precisione.
</details>

<details><summary>Che cosa insegna il caso `perficione` sul rapporto fra RAG e versioni?</summary>

Che il RAG riproduce fedelmente i documenti indicizzati, difetti compresi: un indice costruito sulla *Nota* 1.0 riporta un esempio superato dal Prompt B v2.3. L'indice va versionato e rifatto quando i documenti cambiano.
</details>

## Livello 3 · Esperto

### Dal TF-IDF a BM25

Il laboratorio pesa ogni parola con il **TF-IDF**: frequenza nel brano per log((N + 1) / (df + 1)), dove N è il numero di brani e df quelli che contengono la parola. Le parole che compaiono ovunque, come *di* o *la*, pesano quasi zero; le parole rare e concentrate pesano molto. Il confronto è il coseno: cos(u, v) = (u · v) / (|u| · |v|).

Il metodo lessicale di riferimento nei motori di ricerca è **BM25** (Robertson e Zaragoza ne danno una trattazione completa nel 2009), che corregge il TF-IDF in due punti: la frequenza nel brano satura (la decima occorrenza di una parola conta meno della prima), e i brani lunghi sono penalizzati, perché contengono più parole per caso. Con k₁ e b parametri, per ogni parola t della domanda:

punteggio(t, D) = IDF(t) · f(t, D) · (k₁ + 1) / ( f(t, D) + k₁ · (1 − b + b · |D| / lunghezza media) )

dove f(t, D) è la frequenza di t nel brano D. Valori abituali sono k₁ fra 1,2 e 2 e b intorno a 0,75.

### Embedding densi e ricerca approssimata

Gli embedding neurali per il recupero sono in genere prodotti da **bi-encoder**: lo stesso modello, o due modelli gemelli, trasforma separatamente domanda e brano in un vettore, e li si confronta con il coseno. Sentence-BERT (Reimers e Gurevych, 2019) ha reso pratica questa architettura; DPR (Karpukhin e altri, 2020) l'ha applicata al recupero di brani per rispondere a domande. Il vantaggio è che i vettori dei brani si calcolano una volta sola.

Per milioni di vettori non si confronta la domanda con tutti: si usano indici di **ricerca approssimata dei vicini**, come HNSW (Malkov e Yashunin), un grafo a più livelli in cui si scende verso i vicini migliori con pochi salti, accettando di perdere raramente il vicino esatto.

Il **riordino** usa invece un **cross-encoder**: un modello che legge domanda e brano *insieme* e dà un punteggio di pertinenza. È molto più preciso, perché l'attenzione può confrontare ogni parola della domanda con ogni parola del brano, ma è troppo lento per tutto il corpus: si applica ai primi venti o cinquanta candidati.

### Che cosa sappiamo del RAG

L'articolo che ha dato il nome alla tecnica è Lewis e altri, 2020, che univa un recuperatore denso e un generatore addestrati insieme. Due risultati successivi vi riguardano.

Liu e altri, *Lost in the Middle* (2023), hanno mostrato che i modelli usano meglio l'informazione posta all'inizio o alla fine del contesto che quella in mezzo (ne avete parlato nel modulo 8). Per il RAG significa che l'ordine in cui si mettono i brani conta, e che dieci brani non sono automaticamente meglio di tre.

Nel 2024 Anthropic ha descritto il *contextual retrieval*: prima di indicizzare un brano, gli si premette una breve frase che lo situa nel documento («Questo brano è tratto dalla sezione N8 della *Nota al testo*, sulle maiuscole…»). È la soluzione tecnica del problema del brano isolato, e per una norma divisa in classi è quasi gratuita: il titolo della sezione è già il contesto.

La valutazione di un recuperatore si fa con misure come il **richiamo a k** (*recall@k*): su un insieme di domande di cui si conosce il brano giusto, in quale percentuale di casi il brano giusto è fra i primi k. È il primo numero da misurare, prima ancora della qualità delle risposte.

### Letture del livello 3

- Lewis e altri, *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*, 2020.
- Reimers e Gurevych, *Sentence-BERT*, 2019; Karpukhin e altri, *Dense Passage Retrieval for Open-Domain Question Answering*, 2020.
- Robertson e Zaragoza, *The Probabilistic Relevance Framework: BM25 and Beyond*, 2009.
- Liu e altri, *Lost in the Middle: How Language Models Use Long Contexts*, 2023.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Manning, Raghavan e Schütze, [*Introduction to Information Retrieval*](https://nlp.stanford.edu/IR-book/), capitolo 6 | 60 min | TF-IDF e modello vettoriale | il peso del laboratorio coincide con una delle varianti del libro? |
| 2 | Lewis e altri, 2020, introduzione e figura 1 | 30 min | come si combinano recuperatore e generatore | che cosa, nel loro sistema, viene addestrato e che cosa no? |
| 3 | Anthropic, *Introducing Contextual Retrieval* (2024), articolo sul sito di Anthropic | 30 min | la frase di contesto premessa ai brani; la combinazione con BM25 | come applichereste l'idea ai brani della *Nota*? |
| 4 | Liu e altri, *Lost in the Middle*, 2023, figure principali | 30 min | la curva a U | in che ordine mettereste tre brani recuperati? |
| 5 | Nel repository: [Nota al testo](REPO:docs/Nota_al_testo.md), N4, e [Prompt B](REPO:prompts/prompt-B-interpretativa.md), N4 | 15 min | l'esempio `perficione` nelle due versioni | quale dei due documenti dovrebbe indicizzare uno strumento di consultazione, e perché? |

## Percorsi trasversali che passano da qui

- **Dal manoscritto al modello** (moduli 3 → 4 → 6 → 11): i vettori del modulo 3 tornano come strumento di ricerca; qui il testo diventa vettore per essere ritrovato, non per essere generato.
- **Costruire un agente per la trascrizione** (moduli 7 → 8 → 9 → 11): il recupero è uno degli strumenti più comuni di un agente, ed è la forma pratica della memoria esterna del modulo 8.

## Laboratorio 11.4 · Un RAG sulla vostra norma

**Che cosa vi serve**: Python 3 e la copia del repository. Facoltativo: un modello in chat. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Salvate come `rag.py`. Si esegue dalla cartella del repository con il percorso del documento e la domanda fra virgolette; due argomenti facoltativi scelgono il taglio (`fisso` o `sezioni`) e la rappresentazione (`parole` o `trigrammi`).

```python
# Mini-RAG senza librerie sulla Nota al testo: chunking, indice TF-IDF, recupero, prompt aumentato.
# Uso: python3 -I rag.py Nota_al_testo.md "domanda" [fisso|sezioni] [parole|trigrammi]
import math, re, sys
from collections import Counter

percorso, domanda = sys.argv[1], sys.argv[2]
taglio = sys.argv[3] if len(sys.argv) > 3 else "fisso"
unita = sys.argv[4] if len(sys.argv) > 4 else "parole"
testo = open(percorso, encoding="utf-8").read()

# 1. chunking
brani = []
for blocco in re.split(r"\n(?=##+ )", testo):
    if taglio == "sezioni":
        brani.append(" ".join(blocco.split()))          # una sezione intera = un brano
    else:
        parole = blocco.split()
        for i in range(0, len(parole), 120):             # pezzi da 120 parole
            brani.append(" ".join(parole[i:i + 120]))

# 2. rappresentazione: parole intere oppure trigrammi di caratteri
def pezzi(s):
    parole = re.findall(r"[a-zàèéìòù]+", s.lower())
    if unita == "parole":
        return parole
    return [p[i:i + 3] for p in (f"_{w}_" for w in parole) for i in range(len(p) - 2)]

df = Counter(t for b in brani for t in set(pezzi(b)))
N = len(brani)
def vettore(s):
    tf = Counter(pezzi(s))
    return {t: c * math.log((N + 1) / (df.get(t, 0) + 1)) for t, c in tf.items()}
indice = [vettore(b) for b in brani]

def coseno(u, v):
    num = sum(u[t] * v.get(t, 0) for t in u)
    den = math.sqrt(sum(x * x for x in u.values())) * math.sqrt(sum(x * x for x in v.values()))
    return num / den if den else 0.0

# 3. recupero
q = vettore(domanda)
punteggi = sorted(((coseno(q, indice[i]), i) for i in range(N)), reverse=True)[:3]
print(f"{N} brani ({taglio}, {unita}); domanda: {domanda}")
for s, i in punteggi:
    print(f"  {s:.3f} | {brani[i][:70]}…")

# 4. prompt aumentato con i due brani migliori, numerati per poterli citare
contesto = "\n".join(f"[{k + 1}] {brani[i]}" for k, (s, i) in enumerate(punteggi[:2]))
prompt = ("Rispondi solo in base ai brani numerati della Nota al testo e cita il numero del brano.\n\n"
          + contesto + f"\n\nDomanda: {domanda}")
print(f"prompt aumentato: {len(prompt.split())} parole")
```

Eseguite `python3 rag.py docs/Nota_al_testo.md "come si tratta la congiunzione et davanti a vocale?"`. Uscita:

```
39 brani (fisso, parole); domanda: come si tratta la congiunzione et davanti a vocale?
  0.431 | ### N5 · Congiunzione `et` Davanti a consonante > **e**; davanti a voc…
  0.162 | sola è nome comune e va minuscolo anche dove il contesto renda ovvio c…
  0.113 | ### N6 · Accenti, diacritici, apostrofo Si toglie l'accento superfluo …
prompt aumentato: 87 parole
```

Domanda: perché il punteggio del primo brano è così nettamente più alto?

<details><summary>Risposta</summary>

Perché contiene le parole più rare e informative della domanda: `congiunzione`, `et`, `vocale` compaiono in pochissimi brani e hanno quindi un peso IDF alto. Le parole comuni (`come`, `si`, `la`) pesano poco e contribuiscono appena.
</details>

### Passo 2. Una domanda che fallisce

Eseguite con la domanda `"che cosa si fa delle maiuscole reverenziali?"`, prima con il taglio fisso e poi aggiungendo `sezioni` come terzo argomento. Uscite:

```
39 brani (fisso, parole); domanda: che cosa si fa delle maiuscole reverenziali?
  0.174 | ## Indice - [1. Che cosa stai leggendo](#1-che-cosa-stai-leggendo) - […
  0.124 | criteri nella pratica delle edizioni digitali ad accesso aperto — che …
  0.075 | alcun suono** — la *h* di `havea`, la *u* di `haurebbe`, la seconda *t…
prompt aumentato: 173 parole
```

```
23 brani (sezioni, parole); domanda: che cosa si fa delle maiuscole reverenziali?
  0.171 | ## Indice - [1. Che cosa stai leggendo](#1-che-cosa-stai-leggendo) - […
  0.101 | ## 11. Fonti dei criteri I criteri derivano dalla *Nota al testo* prem…
  0.061 | ### N7 · Unione e separazione delle parole `inalto` > *in alto* · `non…
prompt aumentato: 295 parole
```

Domanda: il taglio per sezioni non aiuta. Perché? Che cosa cambiereste nella divisione?

<details><summary>Risposta</summary>

Il problema non è il taglio ma la rappresentazione: «reverenziali» non coincide con «reverenziale», e senza quella parola N8 non ha abbastanza in comune con la domanda. In più l'indice della *Nota* vince in tutti e due i tagli, perché contiene i titoli di tutte le sezioni: va escluso dai brani (per esempio scartando il blocco che comincia con `## Indice`).
</details>

### Passo 3. I trigrammi

Ripetete la stessa domanda con `fisso trigrammi` come terzo e quarto argomento. Poi provate `"si scrive perfetione o perfezione?"` con `fisso parole` e con `fisso trigrammi`. Uscite (prime righe):

```
39 brani (fisso, trigrammi); domanda: che cosa si fa delle maiuscole reverenziali?
  0.263 | ### N8 · Maiuscole e minuscole Il testimone usa la maiuscola come segn…
  0.218 | ## Indice - [1. Che cosa stai leggendo](#1-che-cosa-stai-leggendo) - […

39 brani (fisso, parole); domanda: si scrive perfetione o perfezione?
  0.162 | ### N4 · Nessi e grafie latinizzanti | nel testimone | nel testo | occ…

39 brani (fisso, trigrammi); domanda: si scrive perfetione o perfezione?
  0.400 | ### N4 · Nessi e grafie latinizzanti | nel testimone | nel testo | occ…
```

Domanda: perché i trigrammi sono particolarmente adatti a un corpus di grafia antica?

<details><summary>Risposta</summary>

Perché le varianti grafiche (`perfetione`, `perfettione`, `perfezione`; `hauea`, `havea`, `avea`) differiscono per poche lettere e condividono la maggior parte dei trigrammi. Il confronto per parole intere le tratta come parole del tutto diverse.
</details>

### Passo 4. Due versioni della norma

Eseguite la domanda `"perficione va normalizzato?"` prima su `docs/Nota_al_testo.md` e poi su `prompts/prompt-B-interpretativa.md`. Uscite:

```
39 brani (fisso, parole); domanda: perficione va normalizzato?
  0.094 | sola è nome comune e va minuscolo anche dove il contesto renda ovvio c…
  0.082 | ### N4 · Nessi e grafie latinizzanti | nel testimone | nel testo | occ…
  0.051 | possa, in qualunque punto, ricostruire mentalmente che cosa stava sull…
prompt aumentato: 174 parole
```

```
40 brani (fisso, parole); domanda: perficione va normalizzato?
  0.145 | ### 4° — N4 Nessi e grafie latinizzanti | nel diplomatico | nel testo …
  0.083 | e titolature | *Vostra Reverenza*, *la venerabil madre* | Nessuna di q…
  0.038 | ## 2. Le nove classi, nell'ordine di applicazione Applica le classi **…
prompt aumentato: 176 parole
```

Aprite i due file alla classe N4 e leggete la riga `ci` per `zi`. Domanda: un collaboratore che consultasse il primo indice che cosa leggerebbe, e con quale conseguenza?

<details><summary>Risposta</summary>

Leggerebbe, nella tabella N4 della *Nota* 1.0, l'esempio `perficione` > *perfezione*, che il Prompt B v2.3 ha corretto perché contraddice il § 1 (vietato cambiare la qualità di una vocale). Riceverebbe quindi, con l'autorità di una citazione puntuale, la regola superata. Notate anche che nel primo indice N4 è solo secondo: il primo brano è rumore. L'indice va costruito sul documento corrente e la sua versione va dichiarata.
</details>

### Passo 5. Chiudete il ciclo con un modello

Modificate l'ultima riga del programma in `print(prompt)`, rieseguite la domanda del passo 1 e copiate il prompt stampato in una chat con un modello, nuova e senza altri documenti. Poi fate la stessa domanda nella stessa chat nuova ma senza i brani.

<details><summary>Che cosa osservare</summary>

Con i brani, la risposta dovrebbe dire *ed* davanti a vocale e citare il brano [1]: verificate che la citazione corrisponda davvero al testo. Senza i brani, osservate se il modello risponde comunque con sicurezza, e da dove dice di prendere la regola. Se risponde senza dichiarare che non conosce la vostra *Nota*, avete visto in piccolo il comportamento del livello 1: la continuazione più probabile al posto dell'informazione mancante.
</details>
