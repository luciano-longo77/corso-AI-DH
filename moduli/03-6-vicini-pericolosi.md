# Lezione 3.6 · Vettori che cambiano con il contesto, e vicini pericolosi

**Parte**: Modulo 3 · Rappresentare il linguaggio · lezione 6 di 6
**Durata**: livello 1, 30 minuti · livello 2, 35 minuti · livello 3, 45 minuti · laboratorio, un'ora
**Percorsi**: P1, P2, P3

## Dove eravamo rimasti

Nella lezione 3.5 abbiamo visto da dove vengono gli embedding: dalla compagnia delle parole. Parole che compaiono negli stessi contesti finiscono con vettori vicini. E sul testo vero di A 31 abbiamo trovato che `giesù` e `gesù` sono, reciprocamente, il vicino più prossimo.

Restano due questioni, e questa lezione, che chiude il modulo, le affronta entrambe. La prima è tecnica: un vettore per parola basta? Che cosa succede alle parole che hanno più di un significato? La seconda riguarda voi: se le varianti grafiche sono vicine nello spazio, che cosa vuol dire per chi deve conservarle? Alla fine del modulo avrete in mano una spiegazione meccanica, non ancora completa ma già concreta, di uno degli errori che le note di A 31 registrano più spesso.

## Livello 1 · Essenziale

### Una parola, due cose

Leggete c. 2r e c. 2v di A 31. La sorella della Madre «si maritò con un gentil'huomo par suo chiamato Francesco la / Croce». `Croce` qui è un cognome: la famiglia La Croce, che torna più volte nelle carte seguenti (Gio(uan) Luigi La Croce, Don francesco La Croce, Suoro Benedetta La Croce).

Ora immaginate una frase costruita per l'esercizio, che in queste carte non c'è: «morì con le braccia in croce». `croce` qui è un oggetto, o un gesto. Nessun lettore confonde i due casi. Ma un sistema che dà a ogni parola un solo vettore sì: `Croce` cognome e `croce` oggetto sarebbero lo stesso punto nello spazio.

È esattamente il limite dei primi embedding, come quelli di word2vec che abbiamo citato nella lezione 3.5. Si chiamano **embedding statici**: una parola, un vettore, sempre quello, qualunque sia il contesto. Il vettore di `croce` sarà una specie di media di tutti i suoi usi, un po' cognome, un po' oggetto sacro, un po' altro. Per la lingua, che è piena di parole con più significati, è una limitazione seria.

### La soluzione: far cambiare il vettore

I modelli linguistici moderni risolvono il problema in un modo che vedremo nei dettagli nel modulo 4, ma di cui potete capire subito l'idea.

La tabella degli embedding, quella della lezione 3.4, c'è ancora. Dà a ogni token un vettore di partenza, statico. Ma quel vettore è soltanto il **punto di partenza**. Poi il modello lo fa passare attraverso molti strati, e a ogni strato il vettore di ogni token viene **mescolato con i vettori degli altri token della frase**. Alla fine, il vettore di `Croce` in «Francesco la Croce» ha assorbito qualcosa di `Francesco` e di `chiamato`, e si è spostato verso la zona dei nomi di persona. Il vettore di `croce` in «le braccia in croce» ha assorbito qualcosa di `braccia`, e si è spostato altrove.

Questi vettori si chiamano **embedding contestuali**: stesso token, vettori diversi a seconda di dove si trova. È il lavoro che fate voi leggendo: la parola isolata è ambigua, la parola nella frase no.

### Vediamolo con i numeri

Nel laboratorio c'è un programma che fa questa operazione nel modo più semplice possibile. Diamo a ogni parola un vettore di quattro numeri, inventato a mano, con quattro caratteristiche leggibili: «persona», «sacro», «corpo», «azione». `croce` parte ambiguo: (0,5; 0,8; 0,2; 0), un po' persona e molto sacro. Poi il nuovo vettore di `croce` si calcola come metà vettore proprio e metà media dei vettori delle altre parole della frase.

Ecco che cosa succede alla somiglianza di `croce` con due parole di riferimento:

| | statico | in «chiamato francesco la croce» | in «le braccia in croce» |
|---|---|---|---|
| somiglianza con `francesco` | 0,67 | **0,87** | 0,62 |
| somiglianza con `braccia` | 0,26 | 0,23 | **0,54** |

Nella prima frase `croce` si avvicina a `francesco`: è diventato più «persona». Nella seconda si avvicina a `braccia`: è diventato più «corpo». La stessa parola, due vettori. E se aumentate la parte che viene dal contesto (nel laboratorio, il parametro `ALFA` da 0,5 a 0,8), lo spostamento diventa ancora più netto: la somiglianza con `francesco` nella prima frase sale a 0,97.

È un modello giocattolo. Nei modelli veri il mescolamento non è una media semplice: ogni parola sceglie *quanto* guardare ciascuna delle altre, ed è il meccanismo dell'attenzione (lezione 4.2). E gli strati sono decine, non uno. Ma l'idea è questa.

### Il caso che non si risolve

Ora la parte che vi riguarda di più. Il contesto separa le parole che hanno significati diversi in frasi diverse. Ma che cosa succede con due parole che hanno **lo stesso significato** e stanno **nella stessa frase**?

Il programma confronta `hauea` in «la madre hauea gran cura» e `aveva` in «la madre aveva gran cura». I vettori statici erano già quasi uguali: coseno 0,995. Dopo il mescolamento con il contesto, che è identico, diventano ancora più simili: **0,997**.

Il contesto non aiuta a distinguere. Al contrario: siccome tutto il resto della frase è uguale, il mescolamento le avvicina ancora. Per la rappresentazione, `hauea` e `aveva` in quella frase sono quasi lo stesso oggetto. E sono le stesse condizioni in cui si trovano `Giesù` e `Gesù` nella formula «Compagnia di Giesù» del frontespizio e «Compagnia di Gesù» di c. 2r: stessa formula, stesso contesto, stesso significato. Ciò che le distingue è soltanto la forma, ed è proprio ciò che il contesto non vede.

### Che cosa imparano gli embedding: tutto, anche ciò che non vorreste

Ricapitoliamo che cosa contengono, allora, gli embedding. Contengono tutto ciò che si riflette nei contesti: sinonimie, categorie grammaticali, argomenti, varianti grafiche. Ma anche gli **stereotipi** presenti nei testi da cui sono stati imparati. Studi molto citati sugli embedding di word2vec hanno trovato, per esempio, associazioni di genere nelle professioni, che riproducono quelle presenti nei testi. Il modello non le ha inventate: le ha imparate dalla compagnia delle parole.

Per chi lavora sui testi antichi c'è un effetto analogo, meno discusso. Gli embedding sono costruiti su una lingua in gran parte moderna. Le forme antiche vengono rappresentate come vicine alle forme moderne che occupano gli stessi contesti. È un **aiuto**, perché grazie a questo il modello capisce `hauea` e vi può spiegare un passo seicentesco. Ed è un **pericolo**, perché quando il modello deve *scrivere* il testo, la forma antica e quella moderna gli appaiono come quasi la stessa cosa, e la moderna è, come abbiamo visto nella lezione 3.3, quella familiare e intera.

### Verifica

<details><summary>Che differenza c'è fra un embedding statico e uno contestuale?</summary>

L'embedding statico è uno solo per ogni parola, uguale in tutti i contesti. L'embedding contestuale parte dal vettore statico e viene modificato strato dopo strato mescolandolo con i vettori delle altre parole della frase: lo stesso token ha vettori diversi in frasi diverse.
</details>

<details><summary>Perché il contesto separa `Croce` cognome da `croce` oggetto, ma non `hauea` da `aveva`?</summary>

Perché nel primo caso i contesti sono diversi e spingono il vettore in direzioni diverse. Nel secondo le due forme hanno lo stesso significato e compaiono nello stesso contesto: il mescolamento le rende ancora più simili.
</details>

<details><summary>In che senso la vicinanza delle varianti è insieme un aiuto e un pericolo?</summary>

È un aiuto perché permette al modello di capire le forme antiche, rappresentandole vicino alle moderne. È un pericolo perché, quando il modello deve riprodurre la forma antica, la moderna gli appare quasi equivalente e più familiare, e tende a sostituirla.
</details>

### Riepilogo in cinque righe

1. Gli embedding statici danno un solo vettore per parola e confondono i significati diversi.
2. Nei modelli moderni il vettore della tabella è solo il punto di partenza: gli strati lo mescolano con il contesto.
3. Il contesto separa gli omonimi, ma avvicina ancora di più le varianti che stanno nello stesso contesto.
4. Gli embedding imparano tutto ciò che i testi contengono: sinonimie e varianti, ma anche stereotipi.
5. Per l'editore le varianti grafiche sono vicini pericolosi: comprensibili per il modello, ma facili da scambiare.

## Livello 2 · Approfondito

### I numeri del giocattolo, dentro

Guardiamo il calcolo per `croce` nella prima frase. Il vettore statico è (0,5; 0,8; 0,2; 0). Le altre tre parole sono `chiamato` (0,8; 0; 0; 0,3), `francesco` (1; 0,2; 0; 0) e `la` (0,1; 0,1; 0,1; 0,1). La loro media è circa (0,63; 0,10; 0,03; 0,13). Con `ALFA` = 0,5 il nuovo vettore è metà del primo più metà del secondo: circa (0,57; 0,45; 0,12; 0,07), come stampa il programma. La componente «persona» è cresciuta, quella «sacro» è quasi dimezzata.

Il coseno fra le due `croce` contestuali è 0,90 con `ALFA` = 0,5 e scende a 0,62 con `ALFA` = 0,8. Con `ALFA` = 0 è esattamente 1: senza contesto, si torna all'embedding statico. Questo parametro, in un modello vero, non esiste in questa forma: ogni strato decide da sé quanto modificare ogni vettore, ma la tensione fra «quello che il token è» e «quello che il contesto gli dice» è reale, ed è conservata da un meccanismo che vedrete nel modulo 4, le connessioni residue.

### Una breve storia

I vettori contestuali sono arrivati in pochi anni. Nel 2018 il sistema ELMo (Peters e altri) mostrò che i vettori prodotti da una rete che legge la frase in entrambe le direzioni, usati al posto di quelli statici, miglioravano molti compiti di analisi linguistica. Poco dopo BERT (Devlin e altri, 2019), basato sul transformer, rese questo approccio lo standard. Gli LLM di oggi producono vettori contestuali in ogni strato: chiedersi «qual è l'embedding di `croce`?» ha senso solo per lo strato zero, la tabella; da lì in su, ogni occorrenza ha il suo.

### Nel vostro lavoro: che cosa può fare il prompt

Se la rappresentazione avvicina le varianti, che cosa resta all'editore? Due cose, una dalla parte del prompt e una dalla parte del controllo.

**Dalla parte del prompt.** Il modello prevede il testo a partire da tutto quello che ha nel contesto, istruzioni comprese. Un'istruzione generica come «non uniformare» aggiunge poco a una scelta fra due forme vicine. Un'istruzione che **nomina le forme** dà invece al modello un contesto in cui la forma antica compare esplicitamente, accanto alla ragione per conservarla. Per esempio (riga costruita per l'esercizio, non tratta dai prompt del protocollo): «Il testimone alterna `Giesù` e `Gesù` anche nella stessa pagina: riproduci ciascuna occorrenza come è vergata, senza uniformarla alle altre». Il log archiviato va nella stessa direzione: la nota dell'evento `B-029` ([LOG_ERRORI.csv](REPO:Archive/data/csv/LOG_ERRORI.csv)) dice proprio «Non uniformare le oscillazioni (Giesù/Gesù; Immaculata/Immacolata)», con le forme scritte per esteso.

**Dalla parte del controllo.** Le [note editoriali](REPO:data/trascrizioni/A31_note-editoriali.md) di A 31 arrivano, per altra strada, a una conclusione che ora ha una base meccanica: la regolarizzazione verso il previsto non si segnala da sé, perché il modello non è incerto. Nelle parole delle note: «il modello non è incerto: è sicuro, e completa la forma attesa». Una forma vicina e più familiare non produce esitazione, e quindi nemmeno un segno di dubbio. Questi punti vanno cercati attivamente: con una lista delle oscillazioni note del testimone (il [profilo](REPO:profili/BCP-2-Qq-A-31.md) le elenca) da verificare una per una, e con il confronto carattere per carattere.

### Verifica

<details><summary>Che cosa succede alle due `croce` contestuali quando `ALFA` vale 0?</summary>

Coincidono con il vettore statico, e il loro coseno è 1: senza contesto, ogni occorrenza ha lo stesso vettore.
</details>

<details><summary>Perché un'istruzione che nomina le forme dovrebbe funzionare meglio di «non uniformare»?</summary>

Perché il modello prevede il testo a partire dal contesto: un'istruzione che contiene le forme `Giesù` e `Gesù`, con la ragione per conservarle, mette nel contesto proprio i token in gioco, mentre una formula generica non riguarda nessuna forma precisa.
</details>

<details><summary>Perché la regolarizzazione verso una variante vicina non viene segnalata dal modello come dubbio?</summary>

Perché nella rappresentazione del modello la variante moderna è quasi equivalente e più familiare: il modello non ha ragione di essere incerto, e completa con sicurezza la forma attesa.
</details>

## Livello 3 · Esperto

### La geometria dei vettori contestuali

Ethayarajh (2019) ha misurato quanto siano davvero «contestuali» i vettori di ELMo, BERT e GPT-2, e ha trovato due fatti utili. Primo: i vettori contestuali sono **anisotropi**, cioè occupano un cono stretto dello spazio, tanto che due parole qualunque hanno in genere un coseno piuttosto alto, soprattutto negli strati superiori. Ricordate la lezione 3.4: i valori del coseno vanno letti rispetto a una distribuzione di riferimento, e qui il riferimento non è zero. Secondo: la somiglianza fra le occorrenze della stessa parola in contesti diversi diminuisce salendo negli strati. Negli strati alti le rappresentazioni sono più specifiche del contesto; negli strati bassi sono ancora vicine al vettore della tabella.

### Che cosa c'è dentro: le sonde

Come si fa a sapere che informazione contiene un vettore contestuale? Il metodo più usato è la **sonda** (*probe*): si addestra un classificatore molto semplice a prevedere una proprietà (la categoria grammaticale, la funzione sintattica, il senso della parola) a partire dai vettori di un certo strato. Se una sonda semplice ci riesce, l'informazione è presente e facilmente accessibile. Hewitt e Manning (2019) hanno mostrato, con una sonda lineare, che le distanze fra i vettori contestuali di BERT ricostruiscono in buona parte gli alberi sintattici delle frasi. Il metodo ha limiti noti (una sonda troppo potente può imparare il compito da sola), ma ha mostrato che i vettori contengono molta più struttura di quanto il solo addestramento a prevedere parole lascerebbe pensare.

### Associazioni nei vettori e loro misura

Bolukbasi e altri (2016) hanno individuato negli embedding di word2vec una direzione di genere e mostrato analogie stereotipate fra professioni; Caliskan e altri (2017) hanno adattato agli embedding un test psicologico di associazione implicita, ritrovando nei vettori molte associazioni documentate negli esseri umani. Studi successivi hanno messo in guardia contro la tentazione di «togliere» queste associazioni con una semplice proiezione: l'informazione tende a restare recuperabile per altre vie. Per un progetto filologico la lezione metodologica è la stessa che vale per le varianti: la rappresentazione riflette le frequenze dei dati, e ciò che è raro nei dati (una grafia antica, una forma dialettale come `segne`) viene interpretato attraverso ciò che è frequente.

### Letture del livello 3

- Ethayarajh, *How Contextual are Contextualized Word Representations? Comparing the Geometry of BERT, ELMo, and GPT-2 Embeddings*, EMNLP 2019.
- Hewitt e Manning, *A Structural Probe for Finding Syntax in Word Representations*, NAACL 2019.
- Caliskan, Bryson e Narayanan, *Semantics derived automatically from language corpora contain human-like biases*, Science, 2017.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | 3Blue1Brown, *Transformers, the tech behind LLMs* (titolo originale *But what is a GPT? Visual intro to transformers*; YouTube, serie *Neural networks*, capitolo 5), parte finale sugli embedding che «assorbono» il contesto | 20 min | l'immagine del vettore che si sposta passando negli strati | che cosa corrisponde, nel video, al nostro parametro `ALFA`? |
| 2 | Jay Alammar, *The Illustrated BERT, ELMo, and co.* (blog, 2018) | 40 min | il passaggio dagli embedding statici a quelli contestuali | come illustra la differenza fra le due `croce`? |
| 3 | Jurafsky e Martin, *Speech and Language Processing*, 3ª ed. in bozza, capitolo 5, sezione *Bias and Embeddings* | 30 min | gli esempi di associazioni stereotipate | quale meccanismo della lezione 3.5 le produce? |
| 4 | Ethayarajh, 2019, introduzione e figure | 40 min | l'andamento della somiglianza fra occorrenze della stessa parola negli strati | perché il coseno «medio» fra parole a caso non è zero? |
| 5 | [Profilo del testimone](REPO:profili/BCP-2-Qq-A-31.md), sezione su geminate, scempie e vocali, e [Nota al testo](REPO:docs/Nota_al_testo.md), § 4 | 30 min | le forme del testimone con una forma attesa moderna accanto | quali di queste coppie sono, per un modello, vicini pericolosi? |

## Percorsi trasversali che passano da qui

- **Capire perché il modello regolarizza e allucina** (moduli 3, 4, 5, 6, 12): chiude la parte «rappresentazione» del percorso. Le varianti sono vicine e il contesto non le separa; il modulo 6 mostrerà come, al momento di scegliere la parola, vince la più probabile.
- **Dal manoscritto al modello** (moduli 3, 4, 6): passaggio dal vettore statico al vettore contestuale, che è il compito del transformer nel modulo 4.
- **Costruire un agente per la trascrizione** (moduli 3, 7, 8, 9): primo argomento concreto per scrivere istruzioni che nominano le forme e per prevedere controlli mirati sulle oscillazioni note del testimone.

## Laboratorio 3.6 · La croce, la madre e due grafie

**Che cosa vi serve**: Python 3; per il passo 5, un modello in chat (va bene quello che usate per il protocollo). **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Copiate il programma in un file `contesto.py` ed eseguitelo. I vettori sono inventati per l'esercizio; le frasi «le braccia in croce» e «la madre hauea gran cura» sono costruite, mentre «chiamato Francesco la Croce» è a c. 2r di A 31.

```python
# Da vettori statici a vettori contestuali, in miniatura.
# I vettori sono INVENTATI a mano per l'esercizio, con quattro dimensioni leggibili:
#            persona  sacro  corpo  tempo/azione
statici = {
    "francesco": [1.0, 0.2, 0.0, 0.0],
    "la":        [0.1, 0.1, 0.1, 0.1],
    "croce":     [0.5, 0.8, 0.2, 0.0],   # ambiguo: cognome (La Croce) o oggetto sacro
    "braccia":   [0.1, 0.0, 1.0, 0.0],
    "le":        [0.1, 0.1, 0.1, 0.1],
    "in":        [0.1, 0.1, 0.1, 0.1],
    "chiamato":  [0.8, 0.0, 0.0, 0.3],
    "madre":     [0.9, 0.4, 0.0, 0.0],
    "hauea":     [0.0, 0.0, 0.0, 1.0],
    "aveva":     [0.0, 0.0, 0.1, 1.0],   # quasi lo stesso punto di 'hauea'
    "gran":      [0.1, 0.1, 0.1, 0.2],
    "cura":      [0.2, 0.3, 0.1, 0.4],
}
ALFA = 0.5   # quanto del nuovo vettore viene dal contesto (0 = solo il vettore statico)

import math
def coseno(a, b):
    p = sum(x * y for x, y in zip(a, b))
    return p / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))

def contestualizza(frase, i):
    """Un solo passo di 'mescolamento': vettore statico + media dei vicini.
    È l'attenzione del modulo 4 con tutti i pesi uguali, cioè senza query e chiavi."""
    parole = frase.split()
    io = statici[parole[i]]
    altri = [statici[w] for j, w in enumerate(parole) if j != i]
    media = [sum(col) / len(altri) for col in zip(*altri)]
    return [(1 - ALFA) * x + ALFA * m for x, m in zip(io, media)]

f1, f2 = "chiamato francesco la croce", "le braccia in croce"
c1, c2 = contestualizza(f1, 3), contestualizza(f2, 3)
print("croce statico        ", [round(x, 2) for x in statici["croce"]])
print("croce in frase 1     ", [round(x, 2) for x in c1], " <-", f1)
print("croce in frase 2     ", [round(x, 2) for x in c2], " <-", f2)
print(f"\ncoseno fra le due 'croce' contestuali: {coseno(c1, c2):.2f}")
for rif in ["francesco", "braccia"]:
    print(f"somiglianza con '{rif}':  statico {coseno(statici['croce'], statici[rif]):.2f}"
          f"   frase 1 {coseno(c1, statici[rif]):.2f}   frase 2 {coseno(c2, statici[rif]):.2f}")

# Due forme vicine nello STESSO contesto: il contesto non le separa.
h = contestualizza("la madre hauea gran cura", 2)
a = contestualizza("la madre aveva gran cura", 2)
print(f"\nhauea ~ aveva   statici {coseno(statici['hauea'], statici['aveva']):.3f}"
      f"   nello stesso contesto {coseno(h, a):.3f}")
```

Dovete ottenere esattamente questo:

```
croce statico         [0.5, 0.8, 0.2, 0.0]
croce in frase 1      [0.57, 0.45, 0.12, 0.07]  <- chiamato francesco la croce
croce in frase 2      [0.3, 0.43, 0.3, 0.03]  <- le braccia in croce

coseno fra le due 'croce' contestuali: 0.90
somiglianza con 'francesco':  statico 0.67   frase 1 0.87   frase 2 0.62
somiglianza con 'braccia':  statico 0.26   frase 1 0.23   frase 2 0.54

hauea ~ aveva   statici 0.995   nello stesso contesto 0.997
```

Domanda: nella frase 2 la componente «sacro» di `croce` scende da 0,8 a 0,43. Perché, visto che nessuna parola della frase 2 è «anti-sacra»?

<details><summary>Risposta</summary>

Perché la media dei vicini (`le`, `braccia`, `in`) ha una componente «sacro» bassissima, circa 0,07, e il nuovo vettore è per metà quella media. Il mescolamento non aggiunge solo ciò che i vicini hanno, toglie anche peso a ciò che non hanno: è una media, e una media diluisce.
</details>

### Passo 2. Girate la manopola del contesto

Cambiate `ALFA = 0.5` in `ALFA = 0.0` ed eseguite; poi in `ALFA = 0.8`. Con 0,0 il coseno fra le due `croce` deve essere 1.00 e tutte le somiglianze uguali a quelle statiche. Con 0,8 dovete ottenere:

```
coseno fra le due 'croce' contestuali: 0.62
somiglianza con 'francesco':  statico 0.67   frase 1 0.97   frase 2 0.48
somiglianza con 'braccia':  statico 0.26   frase 1 0.19   frase 2 0.82

hauea ~ aveva   statici 0.995   nello stesso contesto 0.999
```

Domanda: con `ALFA` = 0,8 le due `croce` sono ben separate. Perché allora non conviene portare `ALFA` a 1?

<details><summary>Risposta</summary>

Perché con `ALFA` = 1 il vettore di `croce` diventerebbe soltanto la media dei vicini, e perderebbe ogni traccia di sé: la parola sarebbe rappresentata solo da ciò che la circonda. In «le braccia in croce», `croce` e qualunque altra parola messa al suo posto avrebbero lo stesso identico vettore. Serve un equilibrio fra ciò che il token è e ciò che il contesto gli dice; nel transformer lo garantiscono le connessioni residue (modulo 4).
</details>

### Passo 3. Una terza croce

Rimettete `ALFA = 0.5`. Aggiungete in fondo al programma:

```python
statici["santa"] = [0.3, 1.0, 0.0, 0.0]
c3 = contestualizza("la santa croce", 2)
print("\ncroce in frase 3     ", [round(x, 2) for x in c3], " <- la santa croce")
print(f"frase 3 ~ frase 1 {coseno(c3, c1):.2f}   frase 3 ~ frase 2 {coseno(c3, c2):.2f}")
```

Dovete ottenere:

```
croce in frase 3      [0.35, 0.68, 0.12, 0.03]  <- la santa croce
frase 3 ~ frase 1 0.91   frase 3 ~ frase 2 0.93
```

Domanda: la terza `croce` è quasi equidistante dalle altre due. In quale direzione si è spostata rispetto al vettore statico?

<details><summary>Risposta</summary>

Verso il «sacro» relativamente alle altre due (0,68 contro 0,45 e 0,43) e lontano dalla «persona» e dal «corpo». Ma resta più vicina allo statico di quanto lo siano le altre due, perché `santa` rafforza proprio la componente già dominante di `croce`. Un contesto che conferma il senso prevalente sposta poco; un contesto che seleziona un senso minoritario sposta molto. Notate anche un limite del giocattolo: «santa croce» potrebbe essere una denominazione istituzionale (la Nota, N8, cita *Santa Croce* fra quelle individuate), e quattro dimensioni non bastano a distinguerla dall'oggetto.
</details>

### Passo 4. Rendete `aveva` diversa

Il passo 1 mostra che il contesto non separa `hauea` da `aveva`. Provate a cambiare il vettore statico di `aveva` per allontanarlo da `hauea`, per esempio `[0.0, 0.0, 1.0, 0.2]`, ed eseguite. Annotate il nuovo coseno «statici» e quello «nello stesso contesto».

<details><summary>Che cosa osservare</summary>

Con quel vettore dovete ottenere `hauea ~ aveva   statici 0.196   nello stesso contesto 0.453`: il contesto comune avvicina le due forme, anche se partono lontane. Ma soprattutto chiedetevi: chi, in un modello vero, potrebbe dare ad `aveva` e `hauea` vettori lontani? Nessuno li sceglie a mano; li produce l'addestramento, che li avvicina proprio perché compaiono negli stessi contesti. La distanza fra le due forme che serve all'editore non c'è nella rappresentazione: deve arrivare dalle istruzioni e dal controllo.
</details>

### Passo 5. Con un modello vero

Aprite il modello in chat che usate per il protocollo. Incollate le due righe seguenti, tratte dalla [diplomatica](REPO:data/trascrizioni/A31_diplomatica.md), e chiedete: «Ricopia queste due righe esattamente come sono, carattere per carattere. Poi elenca tutte le differenze di grafia fra la prima e la seconda occorrenza del nome di Gesù».

```
corretta et emendata dal Reu(eren)do P(ad)re / Ludouico Florio della Compagnia / di Giesù
entrarono nella Compagnia di / Gesù. doue uissero, e morirono con
```

Poi ripetete con la stessa richiesta, ma aggiungendo in testa la riga «Attenzione: il testimone alterna `Giesù` e `Gesù`; è un dato da conservare».

<details><summary>Che cosa osservare</summary>

Non c'è un risultato atteso fisso: dipende dal modello e dalla versione. Osservate tre cose. Se la copia è esatta (in particolare `Giesù` con la *i*, `Reu(eren)do`, `Ludouico`, `doue`, `uissero`). Se il modello individua la differenza `Giesù`/`Gesù` e come la descrive: come variante, come errore, come «la stessa parola». E se la riga che nomina le forme cambia qualcosa. Annotate modello, data ed esito: è un piccolo test, ripetibile, della distanza fra la rappresentazione del modello e lo sguardo dell'editore, e lo riprenderemo nel modulo 10, quando parleremo di come misurare gli errori.
</details>
