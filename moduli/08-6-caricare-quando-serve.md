# Lezione 8.6 · Caricare quando serve: recupero, caricamento progressivo, isolamento

**Parte**: Modulo 8 · Contesto e memoria · lezione 6 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, un'ora · laboratorio, un'ora
**Percorsi**: P3, P6

## Dove eravamo rimasti

Nella lezione 8.5 ci siamo chiesti che cosa *tenere*: abbiamo visto la compattazione, che riduce il contesto scegliendo ciò che non è rigenerabile, e la memoria su file, che porta fuori dal contesto ciò che deve durare. Avevamo lasciato in sospeso la domanda complementare: se tante cose stanno fuori dal contesto, su file, **come e quando** entrano?

È la domanda di oggi, ed è l'ultima del modulo. Vedremo tre tecniche: il recupero al bisogno, il caricamento progressivo e l'isolamento. Poi metteremo insieme tutto quello che abbiamo imparato in sei lezioni per progettare, pezzo per pezzo, il contesto di una passata del vostro protocollo.

## Livello 1 · Essenziale

### Il bibliotecario e lo scaffale aperto

Torniamo per l'ultima volta allo studioso senza memoria della lezione 8.1. Finora abbiamo discusso quali carte mettergli sul tavolo prima che si sieda. Ma c'è un'alternativa: dargli un **catalogo** e il permesso di andare a prendere i volumi da solo, quando gli servono.

Pensate a come lavorate voi in una biblioteca di conservazione. Non vi fate portare al tavolo tutto il fondo dei manoscritti gesuitici prima di cominciare: consultate l'inventario, chiedete il pezzo che vi serve, lo studiate, lo restituite, ne chiedete un altro. Il tavolo resta sgombro, e ogni volta ci sta sopra solo ciò che riguarda la domanda del momento.

Per un modello, questo è possibile da quando esistono gli strumenti del modulo 7. Un modello che può chiamare uno strumento «cerca» o «leggi il file» non ha bisogno di avere tutto nel contesto: ha bisogno di sapere **che cosa esiste** e **come trovarlo**.

### Prima tecnica: il recupero al bisogno

La prima tecnica si chiama **recupero al bisogno**, in inglese *just-in-time*, «appena in tempo». Invece di caricare in anticipo tutti i documenti, si dà al modello un modo per cercarli, e lui li legge solo quando gli servono.

Claude Code ne è l'esempio più vicino a voi. Quando gli chiedete di lavorare in un repository, non legge tutti i file: all'inizio ha nel contesto le istruzioni del progetto, il file `CLAUDE.md`, e poi usa strumenti di ricerca, per nome di file e per contenuto, per trovare ciò che serve. Anthropic, nel suo articolo del 2025 sulla progettazione del contesto, descrive proprio questa combinazione: alcune cose caricate subito, il resto recuperato al momento.

Per il vostro protocollo, pensate alla *Nota al testo*: più di tremila parole, nove classi. Una passata che deve decidere come trattare un `et` davanti a vocale ha bisogno della classe N5, poche righe; non ha bisogno della N8 sulle maiuscole, che è la più lunga. Nel laboratorio costruite un recupero minimo che, data una domanda, carica solo la classe pertinente: per «come tratto et davanti a vocale?» trova la N5 e carica 22 parole invece di 3.259.

### Seconda tecnica: il caricamento progressivo

La seconda tecnica è una variante raffinata della prima. Si chiama **caricamento progressivo** (*progressive disclosure*, letteralmente «rivelazione progressiva»), ed è il modo in cui funzionano le **skill**, le competenze che si possono aggiungere a Claude.

L'idea è questa. Nel contesto entra all'inizio, per ogni documento disponibile, **una riga**: il nome e una breve descrizione di che cosa contiene e quando serve. Il testo completo entra solo quando il compito lo richiede. E il testo completo può a sua volta rimandare ad altri file, che si caricano solo se servono anche quelli. Come un catalogo a più livelli: prima la scheda, poi il volume, poi l'allegato.

I vostri prompt, dice il README del repository, sono «pronti-skill»: sono scritti in modo da poter diventare competenze di questo tipo. Nel laboratorio misurate che cosa cambia. I cinque documenti principali del vostro protocollo fanno insieme circa 14.000 parole. Il loro catalogo, una riga per documento, ne fa 31. Una passata B, che ha bisogno del Prompt B e del profilo, carica il catalogo più quei due documenti: circa 5.400 parole, il 39% del totale. Una passata A ne carica il 24%. Il resto resta disponibile, ma fuori dal tavolo.

### Terza tecnica: l'isolamento

La terza tecnica è diversa: invece di scegliere che cosa caricare, si sceglie **dove** fare il lavoro. Si chiama **isolamento**, e si realizza con i **sotto-agenti** (*sub-agents*).

Un agente principale, quando ha un compito circoscritto, per esempio «confronta queste due passate e dimmi le righe divergenti», lo affida a un sotto-agente. Il sotto-agente ha un **contesto suo**, nuovo: riceve solo il compito e il materiale necessario, lavora, legge file, fa tentativi, e alla fine restituisce all'agente principale un **risultato breve**. Tutti i suoi passaggi intermedi restano nel suo contesto, e non sporcano quello principale.

Il vostro protocollo usa già l'isolamento, ma per un altro scopo. Le passate delle unità 1-4 sono state eseguite, dicono le note, «in contesti indipendenti (sub-agenti)». Lì lo scopo non era tenere pulito un contesto principale, ma impedire che una passata vedesse l'altra: l'**indipendenza delle osservazioni**. Il meccanismo è lo stesso; l'obiettivo cambia. E la lezione 8.4 ci ha insegnato il limite: l'isolamento rende indipendenti le letture, non le attese.

### Mettere tutto insieme: progettare un contesto

Siamo arrivati alla fine del modulo, e possiamo raccogliere le regole che abbiamo trovato lezione per lezione in un unico schema. Un contesto ben progettato, per una passata o per un agente, ha questa forma:

1. **in testa, ciò che è stabile e non deve mai essere violato**: il ruolo, il criterio-limite, le regole rafforzate. Sta all'inizio perché lì si usa meglio (8.3) e perché lì il caching funziona (8.2);
2. **i riferimenti, caricati al bisogno**: la classe della *Nota* che serve, il profilo, non tutto e non sempre (8.6);
3. **lo stato del lavoro**, preso dai file e non dalla conversazione precedente: le decisioni già prese, i punti aperti (8.5);
4. **in fondo, il compito immediato**: il segmento da elaborare, la domanda, e, se serve, un richiamo in una riga delle regole che non vanno violate (8.3).

E due regole che non sono posizioni ma principi. Ciò che deve sopravvivere alla sessione non sta mai **solo** nel contesto (8.1, 8.5). E ogni pezzo del contesto è anche un'**attesa**, oltre che un'informazione: prima di aggiungerlo, chiedetevi in quale direzione sposterà la lettura (8.4).

### Verifica

<details><summary>Che differenza c'è fra recupero al bisogno e caricamento progressivo?</summary>

Nel recupero al bisogno il modello cerca i documenti con uno strumento quando gli servono. Nel caricamento progressivo il contesto contiene fin dall'inizio un catalogo (una riga per documento) e il testo completo viene caricato solo quando il compito lo richiede, eventualmente a più livelli. Il secondo è un caso organizzato del primo: il catalogo dice al modello che cosa esiste.
</details>

<details><summary>Che cosa isola un sotto-agente, e che cosa non isola?</summary>

Isola il contesto: i suoi passaggi intermedi non entrano nel contesto principale, e due sotto-agenti non si vedono fra loro. Non isola le attese, che vengono dai parametri: due sotto-agenti dello stesso modello possono sbagliare nello stesso modo.
</details>

<details><summary>In quale posizione del contesto mettereste il segmento di diplomatico da normalizzare, e perché?</summary>

In fondo: è ciò che cambia a ogni chiamata (quindi va dopo la parte stabile, per il caching) ed è il compito immediato (quindi va vicino alla fine, dove si usa meglio).
</details>

### Riepilogo in cinque righe

1. Recupero al bisogno: il modello cerca e legge i documenti quando servono, invece di averli tutti sul tavolo.
2. Caricamento progressivo: un catalogo di una riga per documento, il testo completo solo quando serve.
3. Isolamento: i sotto-agenti lavorano in contesti propri e restituiscono un risultato breve.
4. Schema di un contesto: stabile in testa, riferimenti al bisogno, stato dai file, compito in fondo.
5. Ogni pezzo di contesto è anche un'attesa: va scelto per l'informazione che dà e per la direzione in cui sposta.

## Livello 2 · Approfondito

### Quando il recupero sbaglia

Il recupero del laboratorio è volutamente rozzo: conta le parole che la domanda ha in comune con il testo di ciascuna classe, tolte le parole vuote come «a», «di», «che». Funziona su domande che usano le parole della norma. Ma guardate che cosa succede con altre domande, sul testo vero della *Nota al testo*:

| domanda | classe caricata | giusta? |
|---|---|---|
| come tratto et davanti a vocale? | N5 | sì |
| che faccio di havea e huomo? | N3 | sì |
| devo unire o separare gentil uomo? | N3 | no: è N7 |
| Casa Professa va maiuscolo? | N8 | sì |
| come rendo la nota tironiana? | N1 | no: nessuna parola in comune |

Il terzo caso è istruttivo. La domanda riguarda l'unione e la separazione delle parole, classe N7. Ma «unire» non è «unione», «separare» non è «separazione», e invece «uomo» compare nella N3, nell'esempio `huomo` > *uomo*. La classe sbagliata vince per una parola d'esempio. Se si accorciano le parole alle prime cinque lettere, per far coincidere «separare» e «separazione», succede una cosa ancora più curiosa: la N7 prende un punto, ma lo prende anche la N8, che contiene la frase «il criterio che **separa** le due liste». Tre classi a pari merito, e il programma sceglie la prima.

Il quinto caso è il più pericoloso. Nessuna parola in comune: il recupero non ha trovato niente, ma carica comunque una classe, la prima. Il modello riceverà nel contesto la N1 sulle abbreviazioni, e la tratterà come pertinente, perché tutto ciò che sta nel contesto, come sappiamo dalla lezione 8.3, tende a essere usato.

### Tre rimedi

**Una soglia.** Se nessuna classe supera un punteggio minimo, il recupero non carica niente e lo dice. Un «non ho trovato la norma» è un'informazione; una norma sbagliata è un'attesa sbagliata.

**Recupero per significato.** Il confronto lessicale fallisce quando domanda e norma usano parole diverse per lo stesso concetto. Il recupero per *embedding*, che confronta vettori di significato come quelli del modulo 3, supera molti di questi casi; lo vediamo nel modulo 11.

**Un agente che riformula.** Qui l'agente del modulo 7 mostra il suo vantaggio su una catena fissa. Una catena fissa cerca una volta e prende ciò che trova. Un agente legge il risultato, si accorge che la N3 parla di *h* etimologica e non di separazioni, e riprova con altre parole, oppure apre l'indice della *Nota*. È il recupero che fa Claude Code quando cerca in un repository: tentativi successivi, guidati da ciò che ha appena letto.

### Il costo dell'isolamento

L'isolamento non è gratuito. Un sotto-agente rilegge da capo istruzioni e materiale, e se ne lanciate cinque pagate cinque volte. Anthropic, descrivendo nel 2025 un proprio sistema di ricerca con più agenti, ha riportato che consuma molti più token di una normale conversazione: circa quindici volte tanto, un ordine di grandezza in più (un singolo agente, circa quattro volte). Conviene quando il compito si divide in parti davvero indipendenti, e quando tenere pulito il contesto principale vale più dei token spesi.

E c'è un rischio che conoscete dalla lezione 8.5. Il risultato breve che il sotto-agente restituisce è un **riassunto**, scritto da un modello. Ha gli stessi rischi di ogni compattazione: può perdere ciò che conta e conservare ciò che è sbagliato. Un sotto-agente che confronta due passate e riferisce «nessuna divergenza rilevante» ha già deciso che cosa è rilevante.

### Nel vostro lavoro: il contesto di una passata B nel lotto 2

Proviamo a disegnare il contesto di una passata B per il lotto 2, mettendo insieme lo schema del livello 1 e i vostri materiali. È una proposta da discutere, non una prescrizione.

| posizione | che cosa | perché lì |
|---|---|---|
| testa | Prompt B v2.3, con il § 1 sul criterio-limite | stabile, essenziale, in memoria fra le chiamate |
| testa | profilo del testimone, nella versione del lotto | stabile dentro il lotto; dopo il Prompt B, perché la norma prevale sul profilo |
| mezzo, al bisogno | la classe della *Nota* richiesta da un caso dubbio | solo se serve, per non diluire |
| verso la fine | decisioni di lettura già registrate per le carte vicine (dal log) | stato del lavoro, preso dal file |
| fine | il segmento di diplomatico validato, con la carta seguente o il suo inizio | compito immediato; la carta seguente evita il caso `B-011` |
| fine | una riga: «criterio-limite e prova di controllo prevalgono su tutto» | richiamo vicino al compito |

Notate due scelte. La carta seguente, o almeno il suo inizio, entra nel contesto: è la lezione di `B-011`, la frase chiusa con un punto perché il seguito non c'era. E le note editoriali **non** entrano: sono materiale quasi pertinente, ricco di eccezioni, e la lezione 8.4 ci ha detto in quale direzione spostano l'attesa.

### Verifica

<details><summary>Perché, per la domanda su «gentil uomo», il recupero carica la N3?</summary>

Perché il confronto è lessicale: «unire» e «separare» non compaiono nella N7 in quella forma, mentre «uomo» compare nella N3 come esempio di `huomo` > *uomo*. Una parola d'esempio fa vincere la classe sbagliata.
</details>

<details><summary>Perché caricare una classe a caso è peggio che non caricarne nessuna?</summary>

Perché il modello tende a usare ciò che trova nel contesto: una norma non pertinente diventa una falsa pista e un'attesa sbagliata. Un recupero che non trova niente dovrebbe dirlo.
</details>

<details><summary>Nella proposta di contesto per il lotto 2, perché le note editoriali restano fuori?</summary>

Perché sono un catalogo di eccezioni: come contesto spostano l'attesa verso l'irregolarità (lezione 8.4) e sono materiale quasi pertinente che diluisce l'attenzione (lezione 8.3). Le decisioni che servono entrano già dal log, con il loro luogo.
</details>

## Livello 3 · Esperto

### Dal recupero rozzo al RAG

Il recupero del laboratorio è l'antenato di una famiglia di tecniche che va sotto il nome di **generazione aumentata dal recupero** (*retrieval-augmented generation*, RAG), dal titolo di un lavoro di Lewis e altri del 2020. Lo schema è quello che avete costruito: si spezza la documentazione in pezzi, si sceglie quali pezzi sono pertinenti alla domanda, li si mette nel contesto. Le varianti stanno nel modo di scegliere: per parole, con funzioni di punteggio classiche come BM25, che pesano le parole rare più di quelle comuni; per significato, con embedding; o con combinazioni dei due. Il modulo 11 ne costruisce una versione per embedding.

Una tendenza recente, nei sistemi ad agenti, è affiancare o sostituire l'indice precostruito con la **ricerca agentica**: il modello usa strumenti semplici (cerca per nome, cerca per contenuto, leggi) e decide da sé come proseguire. Nell'articolo di Anthropic sulla progettazione del contesto, Claude Code è descritto proprio così: i file `CLAUDE.md` caricati all'inizio, gli strumenti di ricerca usati al momento per navigare l'ambiente. Il vantaggio è che non c'è un indice da tenere aggiornato e che la ricerca si adatta; il costo è un numero maggiore di passi, e quindi di contesto accumulato (lezione 8.2).

### Le skill come caricamento a tre livelli

Le skill descritte da Anthropic nel 2025 realizzano il caricamento progressivo su tre livelli. Al primo, nel contesto stanno solo il nome e la descrizione di ogni skill, presi dall'intestazione del file principale. Al secondo, quando il compito lo richiede, entra il testo del file principale. Al terzo, il testo principale può rimandare ad altri file, script o riferimenti, che entrano solo se servono. La conseguenza pratica è che il primo livello, la descrizione, è un prompt a tutti gli effetti, come la descrizione di uno strumento nel modulo 7: se è vaga, la skill non verrà caricata quando serve, o verrà caricata quando non serve.

### Isolamento e indipendenza, ancora

L'isolamento ha due usi che conviene distinguere con cura, perché il vostro protocollo li usa entrambi. Il primo è **ingegneristico**: proteggere il contesto principale dal rumore dei passaggi intermedi. Il secondo è **epistemico**: ottenere osservazioni che non si influenzino a vicenda. Per il primo basta separare i contesti. Per il secondo no: come abbiamo visto con la formula di n_eff nella lezione 8.4, osservazioni con errori correlati valgono meno di quanto il loro numero suggerisca, e lo stesso modello in due contesti separati produce errori correlati. L'indipendenza epistemica si costruisce variando ciò che produce le attese: modelli diversi, contesti deliberatamente diversi, e alla fine l'originale.

### Letture del livello 3

- Lewis e altri, *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*, 2020.
- [Anthropic, *Effective context engineering for AI agents*](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), 2025: le sezioni sul recupero al momento e sulle architetture con sotto-agenti.
- Anthropic, *Equipping agents for the real world with Agent Skills*, 2025: il caricamento progressivo delle skill.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | [Anthropic, *Effective context engineering for AI agents*](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), 2025, lettura integrale | 45 min | le tecniche dell'articolo e il loro ordine | quali tecniche del modulo 8 l'articolo nomina, e quali no? |
| 2 | Anthropic, *Equipping agents for the real world with Agent Skills*, 2025 | 30 min | i tre livelli del caricamento progressivo | come scrivereste la descrizione di una skill per il vostro Prompt B? |
| 3 | [Documentazione di Claude Code](https://code.claude.com/docs), pagine su skill e sotto-agenti | 30 min | come si definisce un sotto-agente e che cosa riceve | potreste affidare il confronto di due passate a un sotto-agente? con quali istruzioni? |
| 4 | Anthropic, *Building effective agents*, 2024 | 30 min | gli schemi di composizione con più chiamate | quale schema corrisponde alle vostre passate parallele? |
| 5 | Lewis e altri, 2020, introduzione e figura 1 | 30 min | lo schema recupero più generazione | che cosa sarebbe, nel vostro caso, la «base di conoscenza»? |

## Percorsi trasversali che passano da qui

- **Costruire un agente per la trascrizione** (moduli 7 → 8 → 9): questa lezione chiude la progettazione del contesto e prepara il modulo 9, dove sotto-agenti, strumenti e protocolli diventano un'architettura.
- **L'AI in un progetto di ricerca** (moduli 8 → 11 → 12): recupero, skill e sotto-agenti hanno costi diversi in token e in complessità; scegliere fra loro è una decisione di progetto, con conseguenze sul bilancio e sulla verificabilità.

## Laboratorio 8.6 · Il catalogo e lo scaffale

**Che cosa vi serve**: Python 3, la cartella del repository del protocollo. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Copiate il programma in `recupero.py` ed eseguitelo passando la cartella del repository: `python3 recupero.py /percorso/del/repository`.

```python
# Caricare solo ciò che serve: catalogo progressivo e recupero di una classe della norma.
# Uso: python3 recupero.py CARTELLA_DEL_REPOSITORY
import re, sys
from pathlib import Path

radice = Path(sys.argv[1])
def parole(t):
    return len(t.split())

# 1. Caricamento progressivo. Nel contesto entra una riga per documento;
#    il testo intero entra solo quando il compito lo chiede.
catalogo = {
    "prompt-A": ("prompts/prompt-A-diplomatica.md", "trascrizione diplomatica da immagine"),
    "prompt-B": ("prompts/prompt-B-interpretativa.md", "normalizzazione dal diplomatico validato"),
    "nota":     ("docs/Nota_al_testo.md", "criteri dell'edizione interpretativa, classi N1-N9"),
    "profilo":  ("profili/BCP-2-Qq-A-31.md", "abitudini grafiche della mano di A 31"),
    "note-ed":  ("data/trascrizioni/A31_note-editoriali.md", "esiti validati e confronto dei modelli"),
}
testi = {k: (radice / f).read_text(encoding="utf-8") for k, (f, _) in catalogo.items()}
tutto = sum(parole(t) for t in testi.values())
indice = sum(parole(f"{k}: {d}") for k, (_, d) in catalogo.items())
compito = ["prompt-B", "profilo"]          # che cosa serve per una passata B
progressivo = indice + sum(parole(testi[k]) for k in compito)
print(f"tutto nel contesto:       {tutto:>6} parole")
print(f"solo il catalogo:         {indice:>6} parole")
print(f"catalogo + {' + '.join(compito)}: {progressivo:>6} parole ({progressivo / tutto:.0%})")

# 2. Recupero al bisogno: dalla Nota si carica solo la classe pertinente alla domanda.
nota = testi["nota"]
classi = dict(re.findall(r"^### (N\d) · .*?\n(.*?)(?=^##)", nota, re.S | re.M))
VUOTE = {"a", "di", "e", "che", "il", "la", "lo", "le", "un", "una", "o", "va", "si",
         "non", "in", "per", "come", "del", "della", "devo", "faccio", "è"}
def bag(t):
    return {w for w in re.findall(r"\w+", t.lower()) if w not in VUOTE}

def recupera(domanda):
    q = bag(domanda)
    punti = {c: len(q & bag(t)) for c, t in classi.items()}
    migliore = max(punti, key=punti.get)
    return migliore, punti[migliore], parole(classi[migliore])

print(f"\nla Nota intera: {parole(nota)} parole; classi trovate: {', '.join(classi)}")
for d in ["come tratto et davanti a vocale?",
          "che faccio di havea e huomo?",
          "devo unire o separare gentil uomo?",
          "Casa Professa va maiuscolo?",
          "come rendo la nota tironiana?"]:
    c, p, n = recupera(d)
    print(f"  {d:<36} -> {c} ({p} parole in comune; carico {n} parole)")
```

Con il repository nello stato in cui lo leggiamo, dovete ottenere:

```
tutto nel contesto:        14014 parole
solo il catalogo:             31 parole
catalogo + prompt-B + profilo:   5419 parole (39%)

la Nota intera: 3259 parole; classi trovate: N1, N2, N3, N4, N5, N6, N7, N8, N9
  come tratto et davanti a vocale?     -> N5 (3 parole in comune; carico 22 parole)
  che faccio di havea e huomo?         -> N3 (2 parole in comune; carico 91 parole)
  devo unire o separare gentil uomo?   -> N3 (1 parole in comune; carico 91 parole)
  Casa Professa va maiuscolo?          -> N8 (2 parole in comune; carico 265 parole)
  come rendo la nota tironiana?        -> N1 (0 parole in comune; carico 52 parole)
```

Domanda: per la quinta domanda il programma carica la N1 con zero parole in comune. Perché proprio la N1?

<details><summary>Risposta</summary>

Perché tutte le classi hanno punteggio zero e `max` restituisce, a parità, la prima chiave del dizionario, che è N1. Il programma non ha trovato niente, ma si comporta come se avesse trovato qualcosa. È il difetto del livello 2: manca una soglia.
</details>

### Passo 2. Radici e titoli

Due modifiche. Nella funzione `bag`, cambiate `{w for w in` in `{w[:5] for w in`, così che si confrontino le prime cinque lettere delle parole («separare» e «separazione» diventano entrambe «separ»). E nella riga di `classi`, cambiate `r"^### (N\d) · .*?\n(.*?)(?=^##)"` in `r"^### (N\d) · (.*?)(?=^##)"`, così che anche il titolo della classe entri nel confronto. Le righe del recupero devono diventare:

```
  come tratto et davanti a vocale?     -> N5 (3 parole in comune; carico 24 parole)
  che faccio di havea e huomo?         -> N3 (2 parole in comune; carico 93 parole)
  devo unire o separare gentil uomo?   -> N3 (1 parole in comune; carico 93 parole)
  Casa Professa va maiuscolo?          -> N8 (3 parole in comune; carico 268 parole)
  come rendo la nota tironiana?        -> N1 (0 parole in comune; carico 53 parole)
```

Domanda: il titolo della N7 è «Unione e separazione delle parole». Perché la domanda su «gentil uomo» va ancora alla N3?

<details><summary>Risposta</summary>

Lo scoprite al passo 3: la N7 ora prende un punto per «separ», ma non è la sola. Le classi caricate crescono di poche parole perché ora includono il titolo.
</details>

### Passo 3. Guardate tutti i punteggi

Tenendo le modifiche del passo 2, aggiungete in fondo al programma:

```python
q = bag("devo unire o separare gentil uomo?")
print({c: len(q & bag(t)) for c, t in classi.items()})
```

Dovete ottenere, nell'ultima riga:

```
{'N1': 0, 'N2': 0, 'N3': 1, 'N4': 0, 'N5': 0, 'N6': 0, 'N7': 1, 'N8': 1, 'N9': 0}
```

Domanda: da dove viene il punto della N8, che parla di maiuscole?

<details><summary>Risposta</summary>

Dalla frase della N8 «il criterio che **separa** le due liste»: con le radici a cinque lettere, «separa» e «separare» coincidono. N3 (per «uomo»), N7 (per «separazione») e N8 (per «separa») sono a pari merito, e vince la prima. Le radici hanno risolto un problema e ne hanno creato un altro: è il limite del confronto per parole, che il recupero per significato del modulo 11 attenua.
</details>

### Passo 4. Una domanda formulata meglio

Aggiungete ancora, in fondo:

```python
print(recupera("devo separare egli?"))
```

Dovete ottenere `('N7', 2, 93)`. Ripetete la prova sul programma originale del passo 1, senza le modifiche: dovete ottenere `('N7', 2, 88)`. Domanda: che cosa insegna questo risultato su chi deve formulare la domanda?

<details><summary>Risposta</summary>

Che il recupero lessicale funziona quando la domanda usa le parole della norma: «egli» compare nella N7 come esempio (`egli` > *e gli*). Un agente che riformula la domanda dopo un primo risultato sbagliato, per esempio usando un esempio concreto invece di un verbo generico, ottiene la classe giusta anche con uno strumento rozzo. È il vantaggio della ricerca agentica sul recupero a colpo singolo.
</details>

### Passo 5. Il catalogo per una passata A

Tornate al programma originale. Cambiate `compito = ["prompt-B", "profilo"]` in `compito = ["prompt-A", "profilo"]`. La terza riga deve diventare:

```
catalogo + prompt-A + profilo:   3336 parole (24%)
```

Poi scrivete, su carta, il contesto completo di una passata A del lotto 2 secondo lo schema del livello 1: che cosa in testa, che cosa al bisogno, che cosa in fondo. Domanda: il profilo, in una passata A cieca, ci va o no?

<details><summary>Che cosa considerare</summary>

Dipende da quale fonte state costruendo, ed è la lezione 8.4 applicata. Se la passata deve essere una fonte cieca, il profilo non ci va: la sua attesa è quella della lingua standard, e il suo valore sta proprio nell'essere diversa dalla sessione informata. Se la passata deve essere la sessione primaria, il profilo ci va, con la sua regola d'uso in testa («allarga ciò che accetti, non restringe ciò che leggi»), e la passata va dichiarata come fonte con il suo bias. Il catalogo vi dice quanto costa caricare un documento; non vi dice se caricarlo. Quella è una decisione di metodo, e resta vostra.
</details>
