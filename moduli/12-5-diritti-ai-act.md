# Lezione 12.5 · Diritti, dati e regole: dalle immagini all'AI Act

**Parte**: Modulo 12 · Limiti, rischi e governance · lezione 5 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, un'ora · laboratorio, un'ora
**Percorsi**: P6, P3

## Dove eravamo rimasti

Le prime quattro lezioni del modulo hanno parlato di rischi tecnici: che cosa non sappiamo del modello, quali abitudini ha, in quale direzione distorce, come può essere manipolato. Erano tutti problemi che si affrontano con il metodo: misure, controlli, permessi.

Oggi passiamo alle regole che vengono **da fuori** del vostro metodo: il diritto sui beni culturali, la protezione dei dati, il regolamento europeo sull'intelligenza artificiale. Non è una lezione di diritto, e non sostituisce il parere dell'ufficio legale della vostra istituzione. È una mappa: quali domande deve sapersi porre un progetto come il vostro, e dove si trovano le risposte. La lezione successiva, l'ultima, tratterà le regole della comunità scientifica, che sono di natura diversa.

## Livello 1 · Essenziale

### Che cosa esce dal vostro computer

Partiamo da un gesto che fate ogni volta che lavorate su A 31: caricate l'immagine di una coppia di carte in una chat con Claude o con Gemini. Fermatevi un momento su quel gesto. Che cosa è successo?

Una riproduzione di un manoscritto conservato alla Biblioteca Comunale di Palermo è uscita dal vostro computer ed è arrivata sui server di un'azienda privata, probabilmente in un altro paese. Lì è stata elaborata, forse conservata per un certo tempo, secondo condizioni che avete accettato quando vi siete iscritti al servizio.

Non c'è niente di illecito in sé. Ma ci sono tre domande, e un progetto di ricerca serio deve saper rispondere a ciascuna per iscritto.

1. Avevo il diritto di inviare quella riproduzione a un servizio terzo?
2. Che cosa ne fa il servizio?
3. Il testo che pubblicherò, nato in parte da quel servizio, porta obblighi particolari?

La prima riguarda i **diritti sui beni culturali**. La seconda la **gestione dei dati**. La terza ci porta all'**AI Act**.

### Prima domanda: le immagini del manoscritto

Il testo di A 31, scritto alla fine del Seicento, non è protetto da diritto d'autore: è di pubblico dominio da secoli. Ma il manoscritto è un **bene culturale** di proprietà pubblica, e in Italia la sua riproduzione è regolata dal Codice dei beni culturali e del paesaggio (decreto legislativo 42 del 2004), in particolare dagli articoli 107 e 108, e dai regolamenti dell'istituto che lo conserva.

In termini generali, il Codice distingue fra usi diversi: per lo studio e la ricerca senza scopo di lucro il regime è più libero, mentre la pubblicazione e gli usi commerciali possono richiedere autorizzazioni o canoni. I confini precisi sono cambiati più volte nel tempo e dipendono anche dal tipo di bene e dalle scelte dell'istituto.

Per voi la conseguenza pratica è semplice: **prima di inviare immagini di A 31 a un servizio esterno, e prima di pubblicarle, verificate le condizioni della Biblioteca Comunale di Palermo**, e conservate per iscritto la risposta o il riferimento al regolamento. Non è detto che ci siano ostacoli. È detto che la domanda va posta.

### Seconda domanda: che cosa fa il fornitore dei vostri dati

Ogni servizio ha condizioni proprie su due punti che vi riguardano:

- per **quanto tempo conserva** ciò che gli inviate;
- se lo **usa per addestrare** modelli futuri.

Le risposte cambiano da un fornitore all'altro, e spesso anche fra le versioni dello stesso servizio. In genere i servizi per aziende e l'accesso tramite API hanno condizioni diverse da quelle delle app gratuite per il pubblico, e molte app offrono un'impostazione per escludere i propri dati dall'addestramento. Ma «in genere» non basta per un progetto: dovete leggere le condizioni del servizio che usate, annotare la data in cui le avete lette, e scegliere di conseguenza.

Per un manoscritto del Seicento la questione è soprattutto di diritti sulle riproduzioni. Cambia natura se lavorate su materiale che contiene **dati personali**: un carteggio del Novecento, un registro con nomi di persone viventi o morte da poco, documenti con informazioni sanitarie o religiose. Lì entra in gioco il Regolamento generale sulla protezione dei dati, il GDPR (regolamento UE 2016/679), con i suoi principi di minimizzazione e di base giuridica del trattamento. E l'**esecuzione locale** di un modello, di cui abbiamo parlato nel modulo 11, diventa la scelta prudente: i dati non escono dal vostro computer.

Attenzione però a un equivoco, che il laboratorio vi farà toccare con mano: eseguire un modello in locale risolve la domanda sul fornitore, non quella sui dati personali. Il GDPR si applica al trattamento, chiunque lo faccia, anche voi sul vostro portatile.

### Terza domanda: l'AI Act

Il **Regolamento (UE) 2024/1689**, noto come *AI Act*, è la prima legge generale sull'intelligenza artificiale approvata dall'Unione europea. È un testo lungo e complesso, e qui ne diamo solo l'architettura, in termini generali.

L'idea di fondo è un approccio **per livelli di rischio**. Immaginate una piramide.

- In cima, poche **pratiche vietate**: usi considerati inaccettabili, per esempio certe forme di manipolazione o di sorveglianza.
- Sotto, i **sistemi ad alto rischio**: quelli usati in ambiti dove un errore può incidere gravemente sulla vita delle persone, come l'istruzione e la valutazione degli studenti, il lavoro e la selezione del personale, l'accesso a servizi essenziali, la giustizia. Per questi gli obblighi sono stringenti.
- Poi, alcuni **obblighi di trasparenza**: per esempio, sapere che si sta parlando con una macchina, o che un contenuto è stato generato artificialmente.
- Alla base, la grande maggioranza degli usi, con obblighi minimi.

Accanto alla piramide c'è una categoria a parte: i **modelli per finalità generali** (*general-purpose AI models*), come quelli che usate. Per questi gli obblighi di documentazione e trasparenza ricadono soprattutto su chi li **fornisce**, cioè le aziende che li sviluppano, non su chi li usa.

### E il vostro progetto?

Usare un modello di un fornitore per trascrivere manoscritti a fini di ricerca non rientra fra gli usi ad alto rischio, e non è una pratica vietata. Il regolamento distingue fra il **fornitore** di un sistema e il **deployer**, chi lo usa sotto la propria autorità per un'attività professionale: voi, e la vostra istituzione, siete in questa seconda posizione, per un uso che non comporta gli obblighi pesanti.

Questo non significa che il regolamento non vi riguardi affatto. Due punti meritano attenzione, e li vediamo al livello 2: l'**ambito di applicazione** e le esclusioni per la ricerca, e la **trasparenza** dei testi generati. Conoscerli serve soprattutto a scrivere con cognizione di causa la sezione etica di una proposta europea, come una candidatura Marie Skłodowska-Curie, dove l'uso dell'AI è ormai una domanda esplicita.

### Verifica

<details><summary>Perché il fatto che il testo di A 31 sia di pubblico dominio non basta a rendere libera la circolazione delle sue immagini?</summary>

Perché il manoscritto è un bene culturale pubblico, e la sua riproduzione è regolata dal Codice dei beni culturali e dai regolamenti dell'istituto che lo conserva, indipendentemente dal diritto d'autore sul testo.
</details>

<details><summary>Eseguire un modello in locale risolve ogni questione di protezione dei dati?</summary>

No. Risolve la questione di che cosa faccia il fornitore dei dati, perché i dati non escono. Ma se il materiale contiene dati personali, il GDPR si applica comunque al trattamento che fate voi.
</details>

<details><summary>Nell'architettura dell'AI Act, su chi ricadono soprattutto gli obblighi relativi ai modelli per finalità generali?</summary>

Su chi li fornisce, cioè sulle aziende che li sviluppano e li immettono sul mercato. Chi li usa in un sistema non ad alto rischio ha obblighi molto più limitati.
</details>

### Riepilogo in cinque righe

1. Ogni volta che inviate un'immagine a un servizio esterno, si pongono tre domande: diritti, dati, obblighi sul risultato.
2. Le riproduzioni di un manoscritto pubblico sono regolate dal Codice dei beni culturali e dall'istituto: verificate e conservate la risposta.
3. Conservazione e uso per l'addestramento dipendono dal servizio e dalla sua versione: leggete le condizioni e datatele.
4. Con dati personali si applica il GDPR, anche in esecuzione locale.
5. L'AI Act procede per livelli di rischio; la trascrizione per ricerca non è ad alto rischio, ma ambito e trasparenza vanno conosciuti.

## Livello 2 · Approfondito

### L'ambito: la ricerca è esclusa?

L'articolo 2 del regolamento definisce l'ambito di applicazione, e prevede fra l'altro un'esclusione per i sistemi e i modelli di AI **sviluppati e messi in servizio specificamente al solo scopo di ricerca e sviluppo scientifici**, e per le attività di ricerca e prova svolte prima dell'immissione sul mercato.

Leggete con attenzione le parole, perché è qui che serve prudenza. L'esclusione riguarda sistemi e modelli *sviluppati* per la sola ricerca. Un modello commerciale di uso generale, sviluppato da un'azienda per il mercato e usato da voi in un progetto di ricerca, non è evidentemente un sistema sviluppato al solo scopo di ricerca. Se e come l'esclusione si applichi a un uso di ricerca di un sistema commerciale è una questione di interpretazione, che non tocca a questa lezione risolvere.

Per il vostro caso, per fortuna, la questione ha poche conseguenze pratiche: anche se il regolamento si applicasse pienamente, il vostro uso non è ad alto rischio, e gli obblighi che restano sono limitati. Ma in una proposta europea non scrivete «l'AI Act non si applica perché è ricerca». Scrivete che cosa fate, con quali sistemi, in quale categoria di rischio vi collocate e perché.

### La trasparenza dei testi generati

L'articolo 50 riguarda gli obblighi di trasparenza per alcuni sistemi e per i contenuti generati o manipolati artificialmente. Fra le sue disposizioni c'è un obbligo, per chi usa un sistema che genera o manipola testo pubblicato allo scopo di informare il pubblico su questioni di interesse pubblico, di rendere noto che il testo è stato generato artificialmente. E l'obbligo non si applica, fra l'altro, quando il contenuto è stato sottoposto a **revisione umana o a controllo editoriale** e una persona fisica o giuridica ne detiene la **responsabilità editoriale** (art. 50, paragrafo 4).

Non serve stabilire qui se un'edizione critica rientri nella prima ipotesi. Notate piuttosto che il vostro protocollo è costruito esattamente come il caso che il regolamento tratta in modo specifico: ogni lezione verificata sull'originale, la norma e l'apparato decisi dall'editore, la responsabilità editoriale dichiarata. E notate che, comunque si legga l'articolo, la vostra dichiarazione d'uso, di cui parleremo nella lezione 12.6, va oltre ciò che il regolamento potrebbe chiedere. La ragione per cui la scrivete non è giuridica, è scientifica.

### L'alfabetizzazione

Un ultimo punto generale. Il regolamento contiene una disposizione, all'articolo 4, sull'**alfabetizzazione in materia di AI**: chi fornisce e chi usa sistemi di AI deve adottare misure per assicurare che il personale che li usa abbia competenze adeguate. Il regolamento di modifica del 2026 (si veda il paragrafo sul calendario) ha riformulato l'articolo: l'obbligo resta, ma senza imporre un livello determinato di competenza, e vi si affianca un compito di promozione per la Commissione e gli Stati membri. È una disposizione formulata in termini ampi, che riguarda soprattutto le istituzioni. Ma ha un'eco interessante per voi: un corso come questo, e un protocollo che documenta come i modelli sbagliano, sono esattamente il tipo di competenza di cui la norma parla.

### Il calendario, con prudenza

Il regolamento è entrato in vigore il 1° agosto 2024, ma le sue disposizioni si applicano **per scaglioni**: dal febbraio 2025 i divieti e l'alfabetizzazione, dall'agosto 2025 gli obblighi per i modelli per finalità generali, dall'agosto 2026 la maggior parte delle altre regole, compresi gli obblighi di trasparenza dell'articolo 50. La Commissione europea ha accompagnato l'applicazione con linee guida e con un codice di buone pratiche per i fornitori di modelli per finalità generali. Nel novembre 2025 ha poi proposto un pacchetto di semplificazione, il cosiddetto *omnibus digitale* sull'AI, adottato nel 2026 come regolamento (UE) 2026/1744: fra l'altro rinvia gli obblighi per i sistemi ad alto rischio (secondo le sintesi ufficiali, al dicembre 2027 per gli ambiti dell'allegato III e all'agosto 2028 per i prodotti dell'allegato I) e riformula l'articolo 4. Per questo, quando scrivete una proposta o una sezione etica, **verificate lo stato al momento in cui scrivete**, sul testo consolidato e sulle pagine ufficiali della Commissione, e citate la data della verifica.

### Nel vostro lavoro: diritti sul vostro testo

Resta una domanda che di solito si dimentica: di chi è il testo che pubblicate?

Il testo del manoscritto è di pubblico dominio. Le bozze generate dai modelli sono materiale di lavoro, la cui condizione giuridica è in molti ordinamenti ancora discussa, e che in ogni caso le condizioni dei fornitori in genere attribuiscono all'utente. L'edizione, cioè il testo validato con la sua norma e il suo apparato, è lavoro editoriale vostro, e la legge italiana sul diritto d'autore prevede una tutela specifica, di durata limitata, per le edizioni critiche e scientifiche di opere di pubblico dominio.

Il vostro repository ha già fatto una scelta esplicita: documenti, schema e dati sotto licenza CC BY 4.0, i prompt sotto licenza MIT, come dichiarato nei file `LICENSE`. È una scelta coerente con la scienza aperta. Ricordate però che una licenza copre ciò di cui avete i diritti: se in futuro pubblicaste nel repository anche immagini del manoscritto, la loro condizione dipenderebbe dall'istituto, non dalla vostra licenza.

### Verifica

<details><summary>Perché è imprudente scrivere in una proposta che «l'AI Act non si applica perché è ricerca»?</summary>

Perché l'esclusione dell'articolo 2 riguarda sistemi e modelli sviluppati e messi in servizio specificamente al solo scopo di ricerca; un modello commerciale usato in un progetto di ricerca non è evidentemente tale. È meglio descrivere l'uso, la categoria di rischio e le ragioni.
</details>

<details><summary>Che rapporto c'è fra il vostro protocollo e il trattamento che l'articolo 50 riserva ai testi sottoposti a controllo editoriale?</summary>

Il protocollo prevede proprio revisione umana di ogni lezione e responsabilità editoriale dichiarata, che sono gli elementi che l'articolo considera. La dichiarazione d'uso del progetto, comunque, va oltre l'obbligo giuridico, per ragioni scientifiche.
</details>

<details><summary>Se pubblicaste nel repository le immagini di A 31, la licenza CC BY 4.0 del repository basterebbe?</summary>

No. La licenza copre ciò di cui il progetto ha i diritti. Le condizioni di riproduzione e pubblicazione delle immagini dipendono dal Codice dei beni culturali e dall'istituto che conserva il manoscritto.
</details>

## Livello 3 · Esperto

### Come leggere il regolamento

Il testo dell'AI Act ha una struttura che conviene conoscere prima di cercarvi qualcosa. In testa stanno i **considerando**, numerati, che spiegano le ragioni delle norme e sono la prima risorsa per interpretarle. Seguono gli **articoli**, raggruppati in capi, e infine gli **allegati**, dove stanno, fra l'altro, gli elenchi degli ambiti ad alto rischio. Molte definizioni decisive, come quelle di sistema di AI, fornitore, deployer, modello per finalità generali, stanno nell'articolo 3. Un buon metodo di lettura è: trovare la definizione nell'articolo 3, l'obbligo nell'articolo pertinente, la ragione nei considerando, l'elenco negli allegati.

Il testo è disponibile in tutte le lingue ufficiali dell'Unione, e le versioni linguistiche fanno ugualmente fede. La versione italiana usa per esempio il termine inglese *deployer*, senza tradurlo.

### Il rapporto con le altre norme

L'AI Act non sostituisce le altre norme: vi si aggiunge. Per un progetto come il vostro le più rilevanti restano:

- il **GDPR**, per qualunque trattamento di dati personali, con o senza AI;
- la **direttiva (UE) 2019/790** sul diritto d'autore nel mercato unico digitale, che contiene fra l'altro eccezioni per l'estrazione di testo e di dati (*text and data mining*) a fini di ricerca, e una disposizione, l'articolo 14, secondo cui le riproduzioni di opere delle arti visive di pubblico dominio non sono protette, salvo che siano esse stesse creazioni originali. Il modo in cui questa regola si combina con il Codice dei beni culturali nel recepimento italiano è oggetto di discussione fra i giuristi;
- il **Codice dei beni culturali** e i regolamenti degli istituti;
- le regole dei finanziatori, come i programmi quadro europei, che nell'autovalutazione etica pongono domande sull'uso di sistemi di AI.

### Dove il diritto finisce e comincia il metodo

C'è un limite strutturale in tutto questo quadro, e conviene dirlo. Le norme giuridiche regolano **chi** può fare **che cosa** con **quali dati**, e quali informazioni vanno date. Non dicono nulla sulla **qualità** epistemica del risultato: se `segne` è stato conservato o regolarizzato, se il consenso fra passate è stato scambiato per accuratezza, se la versione del modello è dichiarata. Un progetto perfettamente conforme all'AI Act e al GDPR può pubblicare un testo pieno di regolarizzazioni silenziose.

Quella parte la regolano altre norme, non giuridiche ma della comunità scientifica: i codici di integrità della ricerca. Sono l'argomento della prossima lezione.

### Letture del livello 3

- [Regolamento (UE) 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj), versione italiana: articoli 2, 3, 4 e 50, con i considerando corrispondenti; e il [regolamento (UE) 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj), che lo modifica (leggete il testo consolidato).
- [Regolamento (UE) 2016/679 (GDPR)](https://eur-lex.europa.eu/eli/reg/2016/679/oj), articoli 5 e 6 sui principi e sulle basi giuridiche.
- Direttiva (UE) 2019/790, articoli 3, 4 e 14.
- Decreto legislativo 22 gennaio 2004, n. 42, *Codice dei beni culturali e del paesaggio*, articoli 107 e 108, nel testo vigente.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | [AI Act su EUR-Lex](https://eur-lex.europa.eu/eli/reg/2024/1689/oj), versione italiana, articolo 3 | 30 min | le definizioni di «fornitore», «deployer», «modello di IA per finalità generali» | in quale definizione vi collocate, come ricercatori che usano un servizio commerciale? |
| 2 | Stesso testo, articolo 2 e considerando sulla ricerca scientifica | 30 min | la formulazione esatta dell'esclusione per la ricerca | l'esclusione riguarda il sistema o l'attività? |
| 3 | Stesso testo, articolo 50 | 30 min | il paragrafo sui testi pubblicati e l'eccezione per la revisione umana | quali elementi del vostro protocollo corrispondono alle condizioni dell'eccezione? |
| 4 | [Pagina della Commissione europea sul quadro normativo per l'AI](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai) | 20 min | il calendario di applicazione aggiornato | ci sono modifiche o rinvii rispetto al testo originario? |
| 5 | Regolamento o condizioni di riproduzione della Biblioteca Comunale di Palermo | 30 min | le condizioni per riproduzioni a fini di studio, per l'invio a terzi, per la pubblicazione | quale delle tre domande del livello 1 trova qui risposta, e quale no? |
| 6 | Condizioni d'uso e informativa sulla privacy dei servizi che usate (Claude, Gemini) | 30 min | conservazione dei dati, uso per l'addestramento, impostazioni di esclusione | le condizioni sono le stesse per l'app e per l'API? Annotate la data |

## Percorsi trasversali che passano da qui

- **L'AI in un progetto di ricerca** (moduli 11 → 12 → 13): dopo i costi e le scelte tecniche del modulo 11, qui entrano i vincoli esterni. Ogni scelta di servizio (chat, API, locale) è anche una scelta di diritti e di dati.
- **Costruire un agente per la trascrizione** (moduli 9 → 12): un agente che invia immagini, legge cataloghi e scrive file attraversa ognuna delle tre domande di questa lezione; l'inventario dei flussi è parte del progetto dell'agente.

## Laboratorio 12.5 · L'inventario dei flussi

**Che cosa vi serve**: Python 3; un browser per EUR-Lex. **Tempo**: un'ora.

### Passo 1. Eseguite l'inventario

Il programma elenca i flussi di dati del progetto e, per ciascuno, le domande a cui il progetto deve saper rispondere. Non dà risposte giuridiche: trasforma le caratteristiche di un flusso in domande. Salvatelo in `flussi.py` ed eseguitelo.

```python
# Inventario dei flussi di dati di un progetto, e domande da chiudere per ciascuno.
# Non dà risposte giuridiche: trasforma le caratteristiche di ogni flusso in domande
# a cui il progetto deve saper rispondere per iscritto, con la fonte della risposta.
FLUSSI = [
    # nome, che cosa esce, verso dove, caratteristiche
    ("F1", "immagini di A 31", "Claude (servizio esterno)", {"immagini_istituto", "esterno"}),
    ("F2", "immagini di A 31", "Gemini (servizio esterno)", {"immagini_istituto", "esterno"}),
    ("F3", "diplomatica validata", "Claude e Gemini, livello B", {"esterno"}),
    ("F4", "trascrizioni, log, prompt", "repository pubblico", {"pubblicazione"}),
    ("F5", "lettere del Novecento (ipotesi)", "servizio esterno", {"dati_personali", "esterno"}),
]

DOMANDE = {
    "immagini_istituto": "Le condizioni dell'istituto consentono di inviare le riproduzioni a un servizio terzo? Dove è scritto?",
    "esterno": "Il fornitore conserva i dati, e per quanto? Li usa per addestrare? Con quale contratto o impostazione l'avete escluso?",
    "pubblicazione": "Con quale licenza si pubblica, e chi ne detiene i diritti? Il materiale pubblicato contiene riproduzioni dell'istituto?",
    "dati_personali": "Ci sono dati di persone viventi o di categorie particolari? Base giuridica, minimizzazione, alternativa locale?",
}

for codice, cosa, dove, tratti in FLUSSI:
    print(f"{codice}  {cosa} -> {dove}")
    for tratto in sorted(tratti):
        print(f"      [{tratto}] {DOMANDE[tratto]}")
conteggio = {t: sum(t in f[3] for f in FLUSSI) for t in DOMANDE}
print("\nflussi per tipo di domanda:", conteggio)
```

L'output inizia così e termina con il conteggio:

```
F1  immagini di A 31 -> Claude (servizio esterno)
      [esterno] Il fornitore conserva i dati, e per quanto? Li usa per addestrare? Con quale contratto o impostazione l'avete escluso?
      [immagini_istituto] Le condizioni dell'istituto consentono di inviare le riproduzioni a un servizio terzo? Dove è scritto?
...
flussi per tipo di domanda: {'immagini_istituto': 2, 'esterno': 4, 'pubblicazione': 1, 'dati_personali': 1}
```

Domanda: il flusso F3 invia ai modelli solo testo, la diplomatica già validata, non immagini. Perché ha comunque una domanda?

<details><summary>Risposta</summary>

Perché la diplomatica validata è lavoro editoriale vostro, non ancora pubblicato, che esce verso un servizio esterno: le domande su conservazione e addestramento valgono per qualunque dato inviato, non solo per le immagini. Non ha invece la domanda sull'istituto, perché il testo trascritto non è una riproduzione fotografica del bene.
</details>

### Passo 2. Aggiungete la domanda sulla trasparenza

Nel dizionario `DOMANDE`, prima di `"dati_personali"`, aggiungete:

```python
    "testo_generato": "Il testo pubblicato nasce da bozze generate? Chi ne ha la responsabilità editoriale, e dove lo si dichiara?",
```

e nel flusso F4 cambiate `{"pubblicazione"}` in `{"pubblicazione", "testo_generato"}`. Rieseguite. Sotto F4 deve comparire:

```
F4  trascrizioni, log, prompt -> repository pubblico
      [pubblicazione] Con quale licenza si pubblica, e chi ne detiene i diritti? Il materiale pubblicato contiene riproduzioni dell'istituto?
      [testo_generato] Il testo pubblicato nasce da bozze generate? Chi ne ha la responsabilità editoriale, e dove lo si dichiara?
```

Domanda: a quale articolo dell'AI Act corrisponde, in termini generali, questa domanda, e dove trova risposta nel vostro repository?

<details><summary>Risposta</summary>

All'articolo 50, sulla trasparenza dei contenuti generati, e in particolare al trattamento dei testi sottoposti a revisione umana con responsabilità editoriale. Nel repository la risposta sta nelle note editoriali (esiti validati, decisioni dell'editore) e nella *Nota al testo*, § 9, che elenca i casi decisi dall'editore; la lezione 12.6 la trasforma in una dichiarazione rivolta al lettore.
</details>

### Passo 3. L'equivoco del modello locale

Aggiungete alla lista `FLUSSI`, dopo F5, il flusso:

```python
    ("F6", "lettere del Novecento (ipotesi)", "modello locale", set()),
```

Rieseguite. F6 compare senza nessuna domanda. Domanda: è giusto?

<details><summary>Risposta</summary>

No. Il modello locale toglie la domanda sul fornitore (`esterno`), ma le lettere contengono ancora dati personali, e il GDPR si applica al trattamento che fate voi. Correggete il flusso in `{"dati_personali"}` e rieseguite: sotto F6 compare la domanda sui dati personali, e il conteggio finale diventa `'dati_personali': 2`. Un inventario è utile solo se le caratteristiche sono assegnate con onestà: il programma non può accorgersi dell'errore.
</details>

### Passo 4. Rispondete per iscritto

Per ciascuna domanda dei flussi F1-F4, scrivete una riga di risposta con la sua **fonte** e la **data** in cui l'avete verificata: il regolamento della biblioteca, le condizioni del servizio, il file `LICENSE`, le note editoriali. Dove non avete una risposta, scrivete «aperta» e chi può darvela.

<details><summary>Che cosa osservare</summary>

Probabilmente alcune risposte sono già nel repository (licenze, responsabilità editoriale), altre no (condizioni della biblioteca per l'invio a servizi terzi, condizioni dei fornitori alla data delle sessioni). Le domande aperte sono il risultato più utile dell'esercizio: sono quelle che un valutatore della sezione etica di una proposta potrebbe porvi.
</details>

### Passo 5. Leggete tre articoli

Aprite l'AI Act su EUR-Lex nella versione italiana. Leggete l'articolo 3 (solo le definizioni di fornitore, deployer, modello di IA per finalità generali), l'articolo 2 (cercate la ricerca scientifica) e l'articolo 50. Per ciascuno scrivete due righe: che cosa dice, in termini generali; che cosa implica per il vostro progetto, con le cautele del caso.

<details><summary>Che cosa osservare</summary>

Notate la distanza fra la formulazione del testo e le sintesi che circolano. Le definizioni sono precise e a volte controintuitive; le esclusioni hanno condizioni; l'articolo 50 distingue fra soggetti e casi diversi. Se una vostra riga contiene un «quindi non si applica» senza condizioni, rileggetela: in un documento di progetto è meglio descrivere l'uso e la categoria di rischio che dichiarare esclusioni.
</details>
