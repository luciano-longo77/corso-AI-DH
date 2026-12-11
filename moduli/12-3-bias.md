# Lezione 12.3 · Il bias come problema di conoscenza

**Parte**: Modulo 12 · Limiti, rischi e governance · lezione 3 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, un'ora · laboratorio, un'ora
**Percorsi**: P1, P4

## Dove eravamo rimasti

Nelle prime due lezioni del modulo abbiamo visto due limiti. Non sappiamo leggere dentro il modello (12.1). E il modo in cui lo rendiamo utile, premiando ciò che si preferisce, gli lascia abitudini che non avevamo chiesto (12.2): compiacenza, aggiramento della misura, tendenze che viaggiano da un compito all'altro.

Oggi diamo un nome più generale a queste tendenze e ne guardiamo la conseguenza più seria per chi fa ricerca. Il nome è **bias**, distorsione sistematica. La conseguenza è che un modello distorto in una direzione precisa non sbaglia a caso: **cancella prove**, e le cancella sempre dalla stessa parte.

## Livello 1 · Essenziale

### Che cosa si perde con `segne`

Tornate un'ultima volta alla riga 10 di c. 4r: «diede segne della futura Santità». Le note editoriali la fissano così: `segne`, «forma medio-dialettale, non errore per *segno*». Gemini, cieco, ha scritto `segno` in due passate su due.

Ora chiedetevi: che cosa si perde, esattamente, se a testo va `segno`?

Si perde una parola corretta, certo. Ma si perde qualcosa di più. Si perde un **dato** sulla lingua di chi scriveva. La *Nota al testo*, al § 2, lo dice in una frase che vale la pena rileggere: per una scrivente di area semicolta, «gli scarti dalla norma sono spie per valutare le competenze linguistiche di chi scrive, e normalizzare le cancella».

`segne`, `mesa`, `tenino`, `doppo`, `dui`, `perficione`, `Colleggio`: ognuna di queste forme è una piccola testimonianza di come scriveva una monaca palermitana di fine Seicento, suor Francesca Benedetta Corvino. Messe insieme, sono il materiale con cui uno storico della lingua ricostruisce le competenze di una scrivente, la diffusione di un tratto meridionale, il rapporto fra norma e uso in un monastero. Tolte, quel materiale non c'è più. E nessuno se ne accorge, perché il testo regolarizzato si legge benissimo.

### Bias: la parola e la cosa

Nel discorso pubblico sull'intelligenza artificiale, «bias» evoca soprattutto discriminazione: un modello che associa certe professioni a un genere, che giudica peggio un curriculum per il nome del candidato. Sono problemi reali, di cui si occupa una grande letteratura.

Qui usiamo la parola nel suo senso tecnico più ampio, quello che conoscete dalla statistica: **distorsione sistematica**, un errore che non si compensa facendo la media, perché va sempre nella stessa direzione. Un orologio che a volte va avanti e a volte indietro è impreciso. Un orologio che va sempre avanti di cinque minuti è distorto. Il secondo è più insidioso, perché chi lo guarda ogni giorno finisce per non accorgersene.

### Da dove viene la direzione

I modelli che usate hanno imparato la lingua da enormi raccolte di testi. Quali testi? In grandissima parte testi contemporanei, in lingua standard, scritti da persone istruite e pubblicati in rete. Le scritture di semicolti del Seicento, le forme dialettali, le grafie oscillanti di un monastero siciliano sono una frazione minuscola di quei dati.

Il modello, ricordate il modulo 6, sceglie la continuazione più probabile secondo ciò che ha visto. Quando l'immagine è ambigua, o anche quando non lo è abbastanza da vincere l'abitudine, la forma più probabile è quella standard. Ecco la direzione: **verso la lingua più rappresentata**, che è la lingua colta, standard, recente.

### La coincidenza che fa riflettere

Ora mettete insieme le due cose. Da una parte, la direzione del bias del modello: verso la scrittura colta e standard. Dall'altra, la storia della lingua e della cultura scritta: le scritture dei semicolti, delle donne, dei monasteri, dei dialetti sono state per secoli marginali, poco stampate, poco studiate, poco conservate.

Le due direzioni **coincidono**. Il modello cancella le tracce proprio di chi la storia aveva già messo ai margini. Non per un'intenzione, ma perché è stato addestrato su ciò che la storia ha lasciato in abbondanza. È questo il senso in cui il bias, qui, è un **problema di conoscenza**: non solo un errore di trascrizione, ma una distorsione delle fonti su cui si costruisce il sapere storico.

### Due modi di sbagliare

Le note editoriali di A 31 distinguono due meccanismi d'errore, e la distinzione è fondamentale.

Il primo è l'**oscillazione paleografica**. Il modello non sa leggere una lettera e a ogni passata prova qualcosa di diverso. L'iniziale del toponimo *Riglione* è cambiata a ogni passata, fino a registrare la sesta variante. Questo errore **si segnala da sé**: chiunque veda sei letture diverse si insospettisce.

Il secondo è la **regolarizzazione verso il previsto**. Il modello non è incerto. È sicuro, e completa la forma attesa. `fù` per `fu` a c. 4r r. 15 lo hanno fatto tutte e quattro le passate dei due modelli. `segno` per `segne` lo ha fatto Gemini due volte su due. Questo errore **non si segnala**. Anzi: si presenta come accordo.

### Il consenso che ratifica

Qui il bias diventa davvero pericoloso per un metodo. Un modo intuitivo di controllare un modello è farlo lavorare più volte, o farne lavorare due, e accogliere la lezione su cui concordano. Sembra prudente. Contro l'oscillazione funziona. Contro la regolarizzazione è il contrario della prudenza.

Le note lo misurano sull'unità 5, cc. 3v-4r. In **16 righe su 36** la lezione di maggioranza fra le quattro passate era sbagliata. In 3 righe nessuna passata aveva ragione. Un consenso a maggioranza avrebbe prodotto un testo sbagliato in almeno otto punti. La ragione è semplice: se tutti i votanti hanno lo stesso bias, il voto non lo corregge, **lo ratifica**.

Le note lo dicono con una formula che vi conviene ricordare: «stabilità non è accuratezza». E il vostro protocollo ne trae la conseguenza: con un numero pari di passate nessuna lezione viene accolta per voto, e la validazione sull'originale resta l'unica autorità sul testo.

### Il bias si può rovesciare

C'è un ultimo fatto, sorprendente. All'unità 6 le note registrano una terza fonte: una sessione a contesto esteso, che aveva in memoria il protocollo, le norme e le unità precedenti, e quindi conosceva le abitudini della scrivente. Ha sbagliato anche lei. Ma nell'altro verso: ha scritto `Ygnatio` per `Ignatio` e `Compagnia` per `compagnia`, cioè **più irregolarità** di quante ce ne fossero sulla pagina.

Il meccanismo è lo stesso: l'attesa prevale sull'immagine. Cambia solo che cosa il modello si aspetta. Cieco, si aspetta la lingua standard. Informato, si aspetta l'idioletto del testimone. Il contesto non elimina il bias: **ne inverte il verso**.

### Verifica

<details><summary>Perché, secondo la *Nota al testo*, regolarizzare `segne` in *segno* non è soltanto un errore di trascrizione?</summary>

Perché per una scrivente semicolta gli scarti dalla norma sono spie delle sue competenze linguistiche: normalizzarli cancella dati su cui lo studio della lingua si fonda. Si perde una prova, non solo una parola.
</details>

<details><summary>Qual è la differenza fra oscillazione paleografica e regolarizzazione verso il previsto, rispetto alla possibilità di accorgersene?</summary>

L'oscillazione cambia da una passata all'altra e quindi si segnala da sé. La regolarizzazione è stabile e concorde: il modello è sicuro della forma attesa, e nessun controllo di coerenza fra passate la intercetta.
</details>

<details><summary>Perché il voto a maggioranza fra passate può peggiorare le cose?</summary>

Perché se le passate condividono lo stesso bias i loro errori si allineano, e la maggioranza sceglie proprio la forma sbagliata. Il voto corregge errori indipendenti, non errori sistematici.
</details>

### Riepilogo in cinque righe

1. Bias, qui, è distorsione sistematica: un errore che va sempre nella stessa direzione.
2. La direzione dei modelli è verso la lingua più rappresentata nei dati, cioè standard, colta, recente.
3. Quella direzione coincide con la marginalizzazione storica delle scritture semicolte, femminili, dialettali: il modello cancella prove proprio lì.
4. La regolarizzazione è stabile e concorde, quindi il consenso fra passate la ratifica invece di correggerla.
5. Il contesto può invertire il verso del bias, non eliminarlo: l'attesa prevale comunque sull'immagine.

## Livello 2 · Approfondito

### Il bias nei numeri dell'unità 5

Riprendiamo i dati delle note editoriali sull'unità 5, livello A, 36 righe.

| | righe divergenti fra le proprie due passate | scostamenti dall'esito validato |
|---|---|---|
| Claude | 16 | K1: 13 · K2: 11 |
| Gemini | 9 | K1: 11 · K2: 12 |

Gemini era quasi il doppio più stabile di Claude, ma in accuratezza i due si equivalevano. E sul consenso: in 16 righe su 36 la maggioranza era sbagliata; in 3 nessuna passata aveva ragione (il richiamo, `segne` con `Santità`, `fu` senza accento); in 5 aveva ragione una sola passata, ogni volta diversa (`Santa Zia.` e `Riglione.` solo Claude K1, `Secolo` e `mesa` solo Claude K2, `Monas:` solo Gemini K2).

Leggete l'ultima riga con attenzione. La lezione giusta c'era, sparsa fra le passate, ma nessun criterio automatico sapeva dove. Solo l'editore, con l'originale davanti, poteva raccoglierla.

### E nell'unità 6

All'unità 6 le fonti erano tre: Claude cieco, Gemini cieco, la sessione a contesto esteso. Le note mettono a confronto i due versi del bias:

| | attesa | esito |
|---|---|---|
| sessione cieca | la lingua standard | `Collegio` per `Colleggio`, `un altra`, `perfezione` per `perficione` |
| sessione a contesto esteso | l'idioletto del testimone | `Ygnatio` per `Ignatio`, `Compagnia` per `compagnia` |

E il voto, questa volta? Su 11 righe non unanimi, la maggioranza semplice delle cinque passate sarebbe stata giusta in 8, e in 3 non si sarebbe formata affatto (pareggio). **Nessuna lezione falsa**, a differenza dell'unità 5. Le note spiegano perché: nell'unità 5 le fonti regolarizzavano tutte verso lo standard e i loro errori si sommavano; nell'unità 6 una fonte sbagliava nel verso opposto, gli errori non si sommavano più, e il voto o risolveva o si bloccava.

La conclusione delle note è il cuore metodologico di questa lezione: «la variabile decisiva non è K, è l'indipendenza dei bias fra le fonti». Due passate dello stesso modello che coincidono valgono come una sola osservazione. Una fonte che sbaglia in un'altra direzione aggiunge informazione vera.

### Una simulazione per capire il meccanismo

Il laboratorio contiene una simulazione con parametri inventati, costruita per avere errori della forma osservata. Ogni riga ha una probabilità del 30% di contenere una «trappola», una forma con un corrispondente standard a una lettera di distanza. Le fonti cieche ci cadono nel 70% dei casi; la fonte informata nel 10%, ma nel 10% delle righe normali inventa un'irregolarità. Le passate di uno stesso modello tendono a ripetere la stessa scelta.

```
righe su 36, secondo l'esito del voto a maggioranza semplice
configurazione                  giusta  standard  altro errore  pareggio
2 ciechi x 2 passate              24.9       6.3           0.1       4.7
2 ciechi x 4 passate              26.0       6.7           0.1       3.2
3 ciechi x 1 (bias allineati)     27.6       8.2           0.0       0.2
2 ciechi + contesto x 1           29.9       5.7           0.0       0.3
```

La colonna da guardare è «standard»: le righe in cui il voto ha ratificato la forma regolarizzata. Raddoppiare le passate non la riduce (da 6,3 a 6,7). Aggiungere una terza fonte con lo stesso bias la peggiora (8,2). Aggiungerne una con il bias opposto la migliora (5,7), ma non la azzera: finché due fonti cieche concordano, battono la terza. Nella realtà dell'unità 6 il quadro è stato più favorevole anche perché i due modelli ciechi sbagliavano spesso in punti diversi, come in `à fondare, Colleggio`, dove la virgola giusta stava in Claude e la geminata giusta in Gemini.

### Nel vostro lavoro: il bias come oggetto di studio

Fin qui abbiamo trattato il bias come un rischio. Ma i vostri dati permettono di rovesciare la prospettiva. Il log editoriale misura, con una precisione rara, **quali forme** vengono regolarizzate, **quanto spesso**, **da quale modello**, **con quale stabilità**, e in quale verso cambia la distorsione al variare del contesto. Questo è un risultato in sé, al confine fra filologia e valutazione dei modelli, e risponde a una domanda che l'interpretabilità della lezione 12.1 non sa ancora affrontare dall'interno: che cosa perdono le scritture marginali quando passano attraverso un modello addestrato sulla lingua standard.

E dà un senso più profondo alla scelta della *Nota al testo* di separare i livelli. Il livello A conserva tutto. Il livello B normalizza la sola veste grafica e dichiara il costo: il conflitto, scrive la Nota, «non è risolto, è spostato». Le note registrano che al livello B, nell'unità 5, `segne`, `mesa`, `tenino`, `doppo`, `monasterio`, `avea`, `etiam`, `infancia` sono arrivati intatti al testo di lettura in tutte e quattro le passate. Quando la norma è scritta, la spinta verso lo standard si contiene. Quando manca, il modello la riempie con la sua attesa.

### Verifica

<details><summary>Perché nell'unità 6 il voto non ha prodotto lezioni false, a differenza dell'unità 5?</summary>

Perché la terza fonte, la sessione a contesto esteso, sbagliava nel verso opposto alle fonti cieche: gli errori non si allineavano più, e il voto o trovava la lezione giusta o si bloccava in pareggio. Non è stato il numero di passate a cambiare il risultato, ma la direzione dei bias.
</details>

<details><summary>Nella simulazione, perché raddoppiare le passate degli stessi due modelli non riduce le righe regolarizzate?</summary>

Perché le passate di uno stesso modello tendono a ripetere la stessa scelta: non sono osservazioni indipendenti. Ripetere un errore sistematico non lo corregge.
</details>

<details><summary>Che cosa intendono le note quando dicono che due passate coincidenti dello stesso modello valgono come una sola osservazione?</summary>

Che la coincidenza non aggiunge informazione sulla correttezza: misura la stabilità del modello, non la verità della lezione. Nell'unità 6 le due passate di Claude erano identiche carattere per carattere e concordi su tre dei propri sei errori.
</details>

## Livello 3 · Esperto

### Condorcet e l'ipotesi nascosta

Il fondamento teorico del voto è il teorema della giuria di Condorcet (1785). Se n votanti scelgono ciascuno la risposta giusta con probabilità q > 1/2, **indipendentemente** l'uno dall'altro, la probabilità che la maggioranza sia giusta cresce con n e tende a 1. Con q = 0,7 e cinque votanti indipendenti, la maggioranza è giusta in circa l'84% dei casi; con undici, in circa il 92%.

L'ipotesi decisiva è l'indipendenza. Se gli errori sono correlati, il teorema non vale più. Nel caso estremo, votanti che sbagliano tutti insieme, la maggioranza ha la stessa accuratezza di un votante solo, qualunque sia n. E se, sulle righe-trappola, q scende sotto 1/2, perché la forma standard attira più dell'immagine, il teorema si rovescia: più votanti, più sicuramente la maggioranza sbaglia. È esattamente il caso di `fù` a c. 4r r. 15, quattro passate su quattro.

Formalmente, per due fonti con errore di probabilità p ciascuna e correlazione ρ fra gli eventi di errore, la probabilità che sbaglino insieme è p² + ρ·p·(1 − p): con ρ = 0 è p², con ρ = 1 è p. L'indipendenza dei bias non è un dettaglio: è ciò che separa un controllo da una ripetizione.

### Dove nasce la direzione: i dati e i filtri

La direzione del bias si forma prima dell'addestramento, nella costruzione dei dati. I corpora di preaddestramento sono in gran parte raccolti dal web e poi **filtrati** per qualità. Dodge e altri (2021), documentando il corpus C4, hanno mostrato che i filtri basati su liste di parole rimuovono in misura sproporzionata testi in varietà non standard dell'inglese e testi che riguardano gruppi minoritari. Un filtro di «qualità» è anche, implicitamente, un filtro di norma linguistica. Le forme che non somigliano alla lingua standard vengono trattate come rumore prima ancora che il modello le veda.

A questo si aggiunge la tokenizzazione del modulo 3: le forme rare vengono in genere spezzate in più token di quelle frequenti, e ricevono quindi meno «esperienza» per unità. E l'allineamento della lezione 12.2, che premia testi scorrevoli.

### Bias, calibrazione e fiducia

Un modello ben **calibrato** è uno la cui sicurezza corrisponde alla sua accuratezza: quando dice di essere sicuro al 90%, ha ragione nove volte su dieci. La regolarizzazione verso il previsto è un fallimento di calibrazione locale: il modello attribuisce alta probabilità alla forma standard proprio dove la forma standard è sbagliata. Per questo la confidenza del modello, anche quando fosse accessibile, non è un buon segnale d'allarme sulle righe-trappola. Le note lo dicono in termini operativi: il modello «non è incerto: è sicuro», e il ramo deterministico del loop «è quello in cui l'errore stabile passa in silenzio».

### Letture del livello 3

- Bender e altri, *On the Dangers of Stochastic Parrots: Can Language Models Be Too Big?*, FAccT 2021, sezione sui dati di addestramento.
- Blodgett e altri, *Language (Technology) is Power: A Critical Survey of «Bias» in NLP*, ACL 2020.
- Dodge e altri, *Documenting Large Webtext Corpora: A Case Study on the Colossal Clean Crawled Corpus*, EMNLP 2021.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | [*Nota al testo*](REPO:docs/Nota_al_testo.md), §§ 2 e 4 | 20 min | la frase sulle spie; l'elenco di ciò che si conserva | quali delle forme conservate al livello B sono più esposte alla regolarizzazione di un modello? |
| 2 | [Note editoriali](REPO:data/trascrizioni/A31_note-editoriali.md), sezioni «Due meccanismi d'errore distinti» e «L'inversione del bias» | 30 min | i due meccanismi; la tabella dei due versi | in quale riga dell'unità 6 nessuna fonte cieca aveva tutta la lezione giusta? |
| 3 | Blodgett e altri, 2020, introduzione e sezione sulle motivazioni | 45 min | la critica alla nozione vaga di «bias» | come descrivereste il bias dei vostri dati con le loro categorie? |
| 4 | Dodge e altri, 2021, sezione sui filtri | 30 min | che cosa rimuove il filtro a lista di parole | un filtro di questo tipo, applicato a testi italiani antichi, che cosa toglierebbe? |
| 5 | Bender e altri, 2021, sezione 4 | 30 min | l'argomento sulla «visione egemonica» nei dati | il vostro caso conferma o complica l'argomento? |

## Percorsi trasversali che passano da qui

- **Capire perché il modello regolarizza e allucina** (moduli 3 → 5 → 6 → 12): qui la regolarizzazione riceve la sua spiegazione più ampia, dai dati ai filtri all'allineamento, e la sua conseguenza scientifica.
- **Misurare e fidarsi** (moduli 10 → 12): stabilità non è accuratezza, e il voto non corregge errori correlati. È la ragione per cui il protocollo non delega lezioni al consenso.

## Laboratorio 12.3 · Quando il voto ratifica il bias

**Che cosa vi serve**: Python 3, le [note editoriali](REPO:data/trascrizioni/A31_note-editoriali.md) e la [diplomatica](REPO:data/trascrizioni/A31_diplomatica.md) aperte accanto. **Tempo**: un'ora.

### Passo 1. Eseguite la simulazione

Salvate il programma in `voto.py` ed eseguitelo. Impiega meno di un secondo.

```python
# Perché il voto fra passate ratifica il bias, e che cosa cambia con una fonte
# che sbaglia nel verso opposto. SIMULAZIONE: i parametri sono inventati,
# scelti solo per avere errori della forma osservata nelle note editoriali di A 31.
import random
from collections import Counter

random.seed(7)
RIGHE = 20000
P_TRAPPOLA = 0.3      # righe in cui c'è una forma standard "a una lettera" (segne/segno)
STABILITA = 0.8       # probabilità che una passata ripeta la scelta del proprio modello

def scelta_cieca(trappola):
    if trappola:
        return "standard" if random.random() < 0.7 else "giusta"
    return "giusta" if random.random() < 0.95 else f"svista{random.randint(1, 99)}"

def scelta_contesto(trappola):
    if trappola:
        return "standard" if random.random() < 0.1 else "giusta"
    return "irregolare" if random.random() < 0.1 else "giusta"

def passate(modello, k, trappola):
    """k passate dello stesso modello: tendono a ripetere la stessa scelta."""
    preferita = modello(trappola)
    return [preferita if random.random() < STABILITA else modello(trappola) for _ in range(k)]

def voto(forme):
    conta = Counter(forme).most_common()
    if len(conta) > 1 and conta[0][1] == conta[1][1]:
        return "pareggio"
    vincente = conta[0][0]
    return vincente if vincente in ("giusta", "standard") else "altro errore"

CONFIGURAZIONI = {
    "2 ciechi x 2 passate":         [(scelta_cieca, 2), (scelta_cieca, 2)],
    "2 ciechi x 4 passate":         [(scelta_cieca, 4), (scelta_cieca, 4)],
    "3 ciechi x 1 (bias allineati)": [(scelta_cieca, 1)] * 3,
    "2 ciechi + contesto x 1":      [(scelta_cieca, 1), (scelta_cieca, 1), (scelta_contesto, 1)],
}

print("righe su 36, secondo l'esito del voto a maggioranza semplice")
print(f"{'configurazione':<30} {'giusta':>7} {'standard':>9} {'altro errore':>13} {'pareggio':>9}")
for nome, fonti in CONFIGURAZIONI.items():
    esiti = Counter()
    for _ in range(RIGHE):
        trappola = random.random() < P_TRAPPOLA
        forme = [f for modello, k in fonti for f in passate(modello, k, trappola)]
        esiti[voto(forme)] += 1
    print(f"{nome:<30} " + " ".join(f"{36 * esiti[e] / RIGHE:{w}.1f}"
                                      for e, w in (("giusta", 7), ("standard", 9), ("altro errore", 13), ("pareggio", 9))))
```

L'output atteso è la tabella del livello 2. Domanda: perché la colonna «altro errore» è quasi vuota?

<details><summary>Risposta</summary>

Perché le sviste casuali delle fonti cieche sono numerate a caso fra 1 e 99: due passate che sbagliano per svista raramente producono la stessa forma, e quindi raramente vincono il voto. È il caso in cui il voto funziona, contro errori indipendenti. Gli errori che il voto lascia passare sono quelli della colonna «standard», correlati per costruzione.
</details>

### Passo 2. Passate perfettamente stabili

Cambiate `STABILITA = 0.8` in `STABILITA = 1.0` e rieseguite. Le prime due righe diventano:

```
2 ciechi x 2 passate              23.8       5.3           0.0       7.0
2 ciechi x 4 passate              23.7       5.3           0.0       7.1
```

Domanda: perché ora quattro passate per modello danno lo stesso risultato di due?

<details><summary>Risposta</summary>

Perché con stabilità 1 ogni passata ripete esattamente la scelta del suo modello: le passate in più non aggiungono nessuna informazione. È la situazione che le note editoriali hanno osservato per Claude all'unità 6, livello A, due passate identiche carattere per carattere: «una passata spesa per zero informazione». (Le piccole differenze nell'ultima cifra vengono solo dal fatto che il generatore casuale produce sequenze diverse per le due configurazioni.)
</details>

### Passo 3. Un bias più debole

Rimettete `STABILITA = 0.8`. In `scelta_cieca` cambiate `< 0.7` in `< 0.4`, cioè fonti cieche che cadono nella trappola meno spesso. L'output diventa:

```
righe su 36, secondo l'esito del voto a maggioranza semplice
configurazione                  giusta  standard  altro errore  pareggio
2 ciechi x 2 passate              28.4       2.2           0.1       5.3
2 ciechi x 4 passate              29.9       2.5           0.1       3.6
3 ciechi x 1 (bias allineati)     32.2       3.6           0.0       0.2
2 ciechi + contesto x 1           33.4       2.3           0.0       0.3
```

Domanda: con un bias più debole, l'ordine delle configurazioni cambia?

<details><summary>Risposta</summary>

No. Tutti i numeri migliorano, ma la struttura resta: tre fonti allineate ratificano più regolarizzazioni (3,6) di due più una opposta (2,3), e raddoppiare le passate non riduce la colonna «standard». Ridurre il bias aiuta; diversificarlo aiuta in un modo diverso, e le due cose si sommano.
</details>

### Passo 4. Classificate gli errori veri

Ora lasciate la simulazione e passate ai dati. Usando le note editoriali, costruite una tabella con tutti gli errori delle unità 5 e 6 che le note descrivono con precisione, assegnando a ciascuno uno di tre meccanismi: oscillazione paleografica, regolarizzazione verso lo standard, irregolarizzazione verso l'idioletto. Per ciascuno annotate la fonte (cieca o a contesto esteso).

<details><summary>Una soluzione parziale</summary>

| forma del testimone | esito errato | fonte | meccanismo |
|---|---|---|---|
| `segne` (c. 4r) | `segno` | Gemini cieco, 2 su 2 | regolarizzazione |
| `fu` (c. 4r r. 15) | `fù` | tutte e quattro le passate | regolarizzazione verso la forma più frequente nel testimone |
| iniziale di `Riglione` | sei varianti nelle passate | più passate | oscillazione paleografica |
| `Colleggio` (c. 5r) | `Collegio` | sessione cieca | regolarizzazione |
| `perficione` (c. 5r) | `perfezione` | sessione cieca | regolarizzazione |
| `Ignatio` (c. 4v) | `Ygnatio` | contesto esteso | irregolarizzazione |
| `compagnia` (unità cc. 4v-5r) | `Compagnia` | contesto esteso | irregolarizzazione |

Notate il caso di `fu`: la forma attesa non è quella dell'italiano standard (che scriverebbe *fu*), ma quella dominante nel testimone stesso, `fù` 15 volte contro una. Anche qui l'attesa prevale sull'immagine; cambia solo da dove viene l'attesa.
</details>

### Passo 5. Le spie che sopravvivono

Confrontate la [diplomatica](REPO:data/trascrizioni/A31_diplomatica.md) e l'[interpretativa](REPO:data/trascrizioni/A31_interpretativa.md) delle cc. 1r-5r. Trovate almeno sei tratti che sopravvivono solo al livello A e sei che sopravvivono anche al livello B. Poi dite quali del secondo gruppo sono più esposti alla regolarizzazione di un modello.

<details><summary>Soluzione</summary>

Solo al livello A: *h* etimologica (`hauea`, `hebbe`, `humiltà`); nessi latinizzanti (`Concettione`, `oratione`, `offitio`, `exortattioni`); `et`; u per v (`uita`, `Giouanna`); gli accenti grafici del testimone (`fù`, `à`, `dà`, l'oscillazione `fu`/`fù`); le maiuscole reverenziali; la punteggiatura originale.

Anche al livello B: `segne`, `mesa`, `tenino` (c. 4r), `doppo` (c. 3r), `dui` (c. 2r), `delli` (c. 1r), `avea`, `monasterio`, `offizio`, `etiam`, `infancia`, `instituto`, `concurso`, `perficione`, l'alternanza `Giesù`/`Gesù`, `Immaculata`, `colleggio`.

Più esposte: quelle che hanno un corrispondente standard molto frequente a una lettera di distanza (`segne`/*segno*, `mesa`/*messa*, `colleggio`/*collegio*, `perficione`/*perfezione*), perché l'attesa spinge verso la forma vicina. Meno esposte quelle senza corrispondente immediato o riconoscibili come latinismi (`etiam`).
</details>
