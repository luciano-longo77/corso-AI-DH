# Lezione 11.5 · Cambiare il modello: fine-tuning e LoRA

**Parte**: Modulo 11 · L'ecosistema · lezione 5 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, 45 minuti · laboratorio, un'ora
**Percorsi**: P1, P5

## Dove eravamo rimasti

Nella lezione 11.4 abbiamo dato al modello i documenti giusti al momento della domanda. Il modello restava lo stesso; cambiava ciò che leggeva. Abbiamo visto anche il limite di quella strada: il contesto cambia le attese del modello, ma non ne tocca le abitudini profonde. La sessione a contesto esteso, all'unità 6, non ha smesso di sbagliare per attesa: ha cambiato il verso dell'errore.

Oggi prendiamo la strada più radicale: **cambiare i pesi**. Il concetto centrale è questo: **il fine-tuning sposta il prior del modello con esempi, e LoRA lo fa modificando solo una piccola correzione a basso rango, invece di tutti i pesi.** È la sola delle tre strade che agisce direttamente sulla causa della regolarizzazione, ed è anche la più costosa in dati e in valutazione.

## Livello 1 · Essenziale

### Il problema che il prompt non risolve

Partiamo da un dato delle note editoriali. A c. 5r il testimone scrive `Colleggio`, con la geminata. La forma va conservata ai due livelli: il profilo del testimone la elenca fra quelle che «si conservano», e la *Nota* non prevede di ridurre le geminate fuori dai nessi latinizzanti. Eppure, nell'unità 6, lo stesso modello ha ridotto la geminata **due volte**: al livello A leggendo dall'immagine (evento `A-044` del log) e al livello B applicando la norma alla diplomatica già validata (`B-012`), con due prompt diversi e in sessioni separate. Le note commentano: «Non è un errore di lettura né un errore di norma: è la stessa attesa che agisce due volte, su due compiti diversi, verso la stessa forma standard». E non è un caso isolato: `segne` diventa *segno* nelle passate di Gemini, «stabilmente, due volte su due».

Perché succede? Il modulo 5 ve l'ha spiegato: il modello ha un **prior**, cioè un insieme di attese apprese da miliardi di testi, in cui *collegio* e *segno* sono infinitamente più frequenti di `Colleggio` e `segne`. Su una forma in bilico l'attesa vince. Il prompt può dire «conserva le forme del testimone», il profilo può elencarle una per una: sono istruzioni in più nel contesto. Il prior, invece, sta nei pesi. E le istruzioni nel contesto competono con i pesi, non li cambiano.

(C'è anche un'attesa di tipo diverso, che non viene dai miliardi di testi ma dalla pagina stessa: a c. 4r r. 15 il testimone scrive `fu` senza accento, unica volta contro quindici `fù`, e tutte e quattro le passate del livello A hanno scritto `fù`. Lì l'attesa è prodotta dal contesto, attraverso l'attenzione della lezione 4.2. Il fine-tuning agisce soprattutto sulla prima specie di attesa.)

Il fine-tuning è il modo di cambiarli.

### Che cos'è il fine-tuning

Ricordate come si addestra un modello, dai moduli 1, 2 e 5: si mostra un esempio, si misura l'errore con la funzione di perdita, si calcola con il gradiente in quale direzione spostare ogni peso per sbagliare un po' meno, si sposta, e si ripete milioni di volte.

Il **fine-tuning** (letteralmente «messa a punto fine») è la stessa cosa, con due differenze. Si parte da un modello già addestrato, che sa già moltissimo. E gli esempi sono pochi e specifici: centinaia o migliaia invece di miliardi, tutti del tipo che vi interessa. Ogni esempio è una coppia: un **ingresso** (la diplomatica validata di un'unità, con un'istruzione breve) e l'**uscita desiderata** (l'interpretativa validata sotto la *Nota al testo* 1.0).

Nel modulo 5 avete già incontrato un fine-tuning su larga scala: il SFT, l'addestramento supervisionato che trasforma un modello che completa testi in un assistente che risponde. Qui si fa lo stesso in piccolo, per il vostro compito.

### Un'analogia: tre modi di istruire un copista

Immaginate un copista esperto, formato sull'italiano corrente, che deve lavorare per la vostra edizione.

- Il **prompt** è il foglio di istruzioni che gli consegnate ogni mattina. Lo legge, cerca di seguirlo, ma le sue mani hanno abitudini di vent'anni.
- Il **RAG** è il manuale di norme sul suo tavolo, aperto alla pagina giusta quando serve. Lo aiuta a ricordare, non cambia le sue mani.
- Il **fine-tuning** è un apprendistato: per settimane gli fate copiare carte che voi stessi avete corretto, finché le sue mani prendono le vostre abitudini. Non gli servirà più il foglio per ricordarsi di non scempiare `Colleggio`.

L'apprendistato è il più efficace sulle abitudini. Ed è anche il più lungo, e richiede che le carte corrette siano davvero corrette: un apprendista impara anche gli errori del maestro.

### Comportamenti sì, fatti meno

C'è una distinzione che chi lavora con il fine-tuning conosce bene. Il fine-tuning insegna bene i **comportamenti**: seguire un formato, applicare una convenzione grafica con costanza, mantenere uno stile, smettere di fare una certa correzione. Insegna meno bene i **fatti nuovi**: chi era Benedetta Riggio, quando fu fondato il monastero. I fatti inseriti così restano fragili, possono confondersi con quelli già presenti, e alcuni studi suggeriscono che possano perfino aumentare l'invenzione (ne parliamo al livello 3).

Per i fatti c'è il RAG. Per le abitudini, il fine-tuning. Notate che il vostro problema, la regolarizzazione verso il previsto, è un'abitudine: è proprio il caso in cui il fine-tuning dà il meglio.

### LoRA: il lucido sopra la carta

Riaddestrare tutti i pesi di un modello grande costa moltissimo, in memoria e in calcolo. Nel 2021 Hu e altri hanno proposto **LoRA** (*Low-Rank Adaptation*, adattamento a basso rango), che è diventato il metodo più usato.

L'idea si capisce con un'immagine da archivio. Avete una carta topografica antica, preziosa, che non volete toccare. Volete aggiornarla. Invece di ridisegnarla, le sovrapponete un **lucido**, un foglio trasparente, e disegnate sul lucido solo le correzioni. La carta resta intatta; il lucido è leggero, si può togliere, se ne possono fare diversi per scopi diversi.

LoRA fa così: **congela** i pesi originali, e accanto ad alcune matrici di pesi aggiunge una piccola correzione che è l'unica cosa addestrata. La correzione è costruita in modo da avere pochissimi numeri: in genere meno dell'1% dei parametri della matrice che corregge. Il risultato è un piccolo file, l'**adattatore**, che si applica al modello di base quando lo si usa.

E se combinate LoRA con la quantizzazione della lezione 11.3, ottenete **QLoRA** (Dettmers e altri, 2023): il modello di base sta in memoria a 4 bit, l'adattatore si addestra sopra. Così diventa possibile adattare modelli di medie dimensioni su una sola scheda grafica.

### Che cosa serve per farlo davvero

Tre cose, in ordine di difficoltà crescente.

1. **Un modello a pesi aperti.** Con i modelli chiusi il fine-tuning è possibile solo se il fornitore lo offre come servizio, e i pesi risultanti restano presso di lui.
2. **Una macchina adatta**, propria o noleggiata, per qualche ora di addestramento.
3. **Esempi validati, molti, sotto la norma vigente.** Questa è la parte difficile, e la vediamo subito.

### Verifica

<details><summary>Perché il prompt non basta a impedire che `Colleggio` diventi *collegio*?</summary>

Perché la regolarizzazione nasce dal prior, che sta nei pesi; il prompt aggiunge istruzioni nel contesto, che competono con i pesi ma non li cambiano. Su una forma in bilico l'attesa può vincere comunque.
</details>

<details><summary>Che cosa congela LoRA, e che cosa addestra?</summary>

Congela tutti i pesi originali del modello e addestra soltanto una piccola correzione aggiunta ad alcune matrici, che occupa in genere meno dell'1% dei parametri della matrice corretta.
</details>

<details><summary>Perché il fine-tuning è più adatto a correggere la regolarizzazione che a insegnare la biografia di Benedetta Riggio?</summary>

Perché la regolarizzazione è un comportamento, un'abitudine sistematica, ed è ciò che il fine-tuning insegna meglio; la biografia è un insieme di fatti, che il fine-tuning inserisce in modo fragile e che conviene fornire con i documenti (RAG o contesto).
</details>

### Riepilogo in cinque righe

1. La regolarizzazione nasce dal prior nei pesi; il prompt e il RAG agiscono sul contesto, il fine-tuning sui pesi.
2. Il fine-tuning riprende l'addestramento su pochi esempi specifici, coppie ingresso e uscita desiderata.
3. Insegna bene comportamenti e formati, meno bene fatti nuovi.
4. LoRA congela il modello e addestra una piccola correzione, un adattatore separato; QLoRA lo combina con la quantizzazione.
5. Serve un modello a pesi aperti, una macchina adatta e, soprattutto, molti esempi validati sotto la norma vigente.

## Livello 2 · Approfondito

### Perché «basso rango» funziona: il laboratorio

Che cosa vuol dire che la correzione ha «basso rango»? Una matrice di pesi W, diciamo d righe per k colonne, trasforma un vettore in un altro. LoRA non impara una correzione ΔW piena, con d × k numeri, ma la scrive come prodotto di due matrici sottili: B, di d righe e r colonne, e A, di r righe e k colonne, con r piccolo. Il **rango** r dice quante «direzioni» indipendenti la correzione può cambiare.

Il laboratorio lo prova su un modello giocattolo: una matrice 16 × 16 congelata, e un compito che consiste nello spostare il comportamento in una sola direzione (rango 1). Si addestrano adattatori di rango 1, 2 e 4, e per confronto tutti i 256 pesi.

| metodo | parametri addestrati | errore sugli esempi di prova |
|---|---|---|
| modello di base | 0 | 18,843 |
| LoRA rango 1 | 32 | 0,000 |
| LoRA rango 2 | 64 | 0,000 |
| LoRA rango 4 | 128 | 0,000 |
| tutti i pesi | 256 | 0,000 |

Con 32 numeri invece di 256 si ottiene lo stesso risultato. Ora cambiamo compito: uno che sposta il comportamento in quattro direzioni indipendenti (rango 4).

| metodo | parametri | errore di prova |
|---|---|---|
| modello di base | 0 | 70,861 |
| LoRA rango 1 | 32 | 30,579 |
| LoRA rango 2 | 64 | 14,495 |
| LoRA rango 4 | 128 | 0,000 |
| tutti i pesi | 256 | 0,000 |

Il rango 1 non basta più: corregge una parte, non tutto. Il principio è chiaro: **LoRA funziona quando il cambiamento richiesto è semplice**, cioè sta in poche direzioni. L'ipotesi di Hu e altri, sostenuta da molti esperimenti, è che adattare un modello grande a un compito specifico richieda in genere cambiamenti di questo tipo. Un'abitudine come «non regolarizzare le forme del testimone» è plausibilmente uno di questi casi: una tendenza unica, che si applica a molte forme.

### Il conto su un modello vero

Nel giocattolo le matrici sono 16 × 16 e il risparmio sembra modesto. Su una matrice di un modello reale, per esempio 4.096 × 4.096, il conto cambia scala:

| rango | parametri dell'adattatore | rispetto alla matrice piena |
|---|---|---|
| 4 | 32.768 | 0,20% |
| 8 | 65.536 | 0,39% |
| 16 | 131.072 | 0,78% |
| 64 | 524.288 | 3,12% |

Con rango 8 si addestra lo 0,39% dei parametri di quella matrice. E poiché LoRA si applica in genere solo ad alcune matrici del modello (spesso quelle dell'attenzione), la frazione sull'intero modello è ancora più piccola.

### Il pericolo dei pochi esempi

Il laboratorio vi mostra anche il rischio che vi riguarda di più. Ripetete il compito di rango 1 con soli 8 esempi di addestramento invece di 40:

| metodo | errore sugli esempi di addestramento | errore sugli esempi di prova |
|---|---|---|
| LoRA rango 1 | 0,000 | 11,735 |
| tutti i pesi | 0,000 | 11,717 |

Errore zero sugli esempi visti, errore alto su quelli nuovi. Tutti i metodi hanno imparato a memoria gli 8 esempi, nessuno ha imparato il compito. Nel giocattolo la ragione è geometrica: 8 esempi in uno spazio di 16 dimensioni lasciano metà delle direzioni senza alcuna informazione. Nella realtà il fenomeno è lo stesso, su scala più grande: con pochi esempi il modello impara quelle carte, non la norma. È esattamente la ragione per cui il modulo 1 vi ha insegnato a tenere da parte esempi di prova: l'errore sugli esempi di addestramento non vi dice niente.

### Nel vostro lavoro: il dataset che ancora non c'è

Ora possiamo essere concreti su A 31. Il fine-tuning è la strada che più direttamente attacca il prior. Un modello a pesi aperti adattato con LoRA su coppie «diplomatica validata → interpretativa validata» imparerebbe le preferenze della vostra norma invece di quelle dell'italiano contemporaneo. E avrebbe un vantaggio collaterale già visto nella lezione 11.1: l'adattatore e il modello di base sono file, congelati, depositabili.

Ma oggi i dati non ci sono. Gli esempi validati sotto la *Nota al testo* 1.0 coprono frontespizio–c. 5r: dieci facciate, poco meno di mille parole al livello B. Sono, nel linguaggio del laboratorio, gli «8 esempi». E il materiale più abbondante, le 72 carte della prima applicazione in `Archive/`, non si può usare: il README avverte che il livello B archiviato è stato prodotto sotto un regime superato, che non conosceva le classi N3, N4 e N5, e «non è conforme alla norma vigente». Un apprendista addestrato su quelle carte imparerebbe con grande diligenza la norma sbagliata.

Quindi il fine-tuning, per voi, è una strada che si apre con il progetto. Ogni lotto validato aggiunge esempi. Quando gli esempi saranno centinaia di unità, e il prompting continuerà a non bastare su forme come `Colleggio` o `segne`, avrà senso provarlo, con una valutazione su carte tenute da parte. La lezione 11.6 vi mostra come dividerle.

### Verifica

<details><summary>Nel laboratorio, perché LoRA di rango 1 basta per il primo compito e non per il secondo?</summary>

Perché il primo compito sposta il comportamento in una sola direzione (rango 1), e una correzione di rango 1 può rappresentarlo esattamente; il secondo lo sposta in quattro direzioni indipendenti, e servono almeno quattro.
</details>

<details><summary>Che cosa significa errore zero sugli esempi di addestramento ed errore alto su quelli di prova?</summary>

Che il modello ha imparato a memoria gli esempi visti senza imparare il compito: con troppo pochi esempi, molte direzioni del problema restano senza informazione.
</details>

<details><summary>Perché le 72 carte del livello B archiviato non vanno usate come esempi di addestramento?</summary>

Perché sono state prodotte sotto un regime editoriale superato, che non conosceva le classi N3, N4 e N5: il modello imparerebbe una norma diversa da quella vigente. Vanno prima rifatte sotto la *Nota al testo* 1.0.
</details>

## Livello 3 · Esperto

### La formula di LoRA

Per una matrice congelata W₀ di dimensione d × k, LoRA sostituisce il prodotto h = W₀ · x con

h = W₀ · x + (α / r) · B · A · x

dove B ha dimensione d × r, A ha dimensione r × k, r ≪ min(d, k), e α è un fattore di scala che rende meno sensibile la scelta del tasso di apprendimento al variare di r. All'inizio A è inizializzata a caso e B a zero: così B · A = 0 e il modello adattato parte identico al modello di base, come nel laboratorio. Parametri addestrati: r · (d + k) invece di d · k.

Dopo l'addestramento si può calcolare W = W₀ + (α / r) · B · A una volta per tutte: il modello adattato non è più lento del modello di base. Oppure si tengono separati, e si possono scambiare adattatori diversi sullo stesso modello.

### Perché bastano pochi parametri

L'ipotesi di LoRA si appoggia a un risultato precedente: Aghajanyan e altri (2020) hanno misurato la **dimensione intrinseca** del fine-tuning, cioè il numero minimo di parametri liberi, in un sottospazio scelto a caso, che basta per raggiungere il 90% delle prestazioni di un fine-tuning completo. Hanno trovato che è sorprendentemente piccola, e che diminuisce con la dimensione del modello pre-addestrato. I modelli grandi, in altre parole, hanno già quasi tutto: l'adattamento è un piccolo spostamento.

### Memoria e QLoRA

Una stima abituale per il fine-tuning completo con l'ottimizzatore Adam in precisione mista è di circa 16 byte per parametro: i pesi, i gradienti, una copia dei pesi a 32 bit e i due momenti dell'ottimizzatore. Per un modello da 8 miliardi, circa 128 GB: più di quanto offra una singola scheda grafica comune. Con LoRA gradienti e stati dell'ottimizzatore servono solo per l'adattatore, e i pesi del modello di base restano a 16 bit, 16 GB. QLoRA (Dettmers e altri, 2023) li porta a 4 bit con un formato pensato per pesi distribuiti a campana (NF4), quantizza anche le scale (*double quantization*) e gestisce i picchi di memoria spostando dati fra scheda grafica e memoria principale. Il risultato dell'articolo era la possibilità di adattare un modello da 65 miliardi di parametri su una sola scheda da 48 GB.

### Che cosa dice la ricerca sui limiti

Tre risultati da conoscere prima di cominciare.

- Biderman e altri, *LoRA Learns Less and Forgets Less* (2024): su compiti molto lontani dal pre-addestramento, come programmazione e matematica, LoRA impara meno di un fine-tuning completo, ma dimentica anche meno le capacità generali del modello. Per voi, che volete conservare la capacità linguistica e spostare un'abitudine, è un compromesso favorevole.
- Gekhman e altri, *Does Fine-Tuning LLMs on New Knowledge Encourage Hallucinations?* (2024): esempi che contengono conoscenze nuove per il modello vengono appresi più lentamente di quelli coerenti con ciò che sa, e quando infine vengono appresi aumentano la tendenza a inventare. È la base sperimentale della distinzione fra comportamenti e fatti.
- Ovadia e altri, *Fine-Tuning or Retrieval?* (2023): per inserire conoscenze fattuali, il recupero si è dimostrato in genere più efficace del fine-tuning non supervisionato.

Un'ultima osservazione, che vi riguarda: anche un modello HTR addestrato su una mano specifica, in Transkribus o in eScriptorium con Kraken, è un fine-tuning, su immagini invece che su testo. Il ragionamento sui dati validati e sulla separazione fra addestramento e prova vale identico.

### Letture del livello 3

- Hu e altri, *LoRA: Low-Rank Adaptation of Large Language Models*, 2021.
- Aghajanyan e altri, *Intrinsic Dimensionality Explains the Effectiveness of Language Model Fine-Tuning*, 2020.
- Dettmers e altri, *QLoRA: Efficient Finetuning of Quantized LLMs*, 2023.
- Biderman e altri, *LoRA Learns Less and Forgets Less*, 2024; Gekhman e altri, 2024.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Hu e altri, 2021, sezioni 1, 4 e figura 1 | 45 min | la figura con le due matrici sottili; l'inizializzazione | perché B parte da zero? |
| 2 | La documentazione della libreria PEFT di Hugging Face, pagina su LoRA | 40 min | i parametri `r`, `lora_alpha`, `target_modules` | a quali matrici si applica di solito l'adattatore? |
| 3 | Sebastian Raschka, articoli divulgativi su LoRA e sui suoi esperimenti pratici (2023) | 45 min | l'effetto del rango e dei dati sui risultati | quanto conta il rango rispetto alla qualità degli esempi? |
| 4 | Gekhman e altri, 2024, introduzione e conclusioni | 30 min | la distinzione fra esempi noti e nuovi | che cosa implica per un dataset di coppie diplomatica-interpretativa? |
| 5 | Nel repository: [README](REPO:README.md), *Avvertenza sul livello B archiviato*, e [profilo del testimone](REPO:profili/BCP-2-Qq-A-31.md), *Geminate, scempie, vocali* | 15 min | che cosa è conforme alla norma vigente; le forme che si conservano | quanti esempi validati avete oggi, e quanti ve ne servirebbero? |

## Percorsi trasversali che passano da qui

- **Capire perché il modello regolarizza e allucina** (moduli 3 → 5 → 6 → 11 → 12): dopo aver visto da dove viene il prior, qui si vede l'unico modo di spostarlo nei pesi, e perché inserire fatti nuovi può aumentare l'invenzione.
- **La matematica minima** (moduli 1 → 2 → 11): gradiente, perdita, prodotto di matrici, e la nozione di rango; il laboratorio è una discesa del gradiente scritta a mano su due matrici.

## Laboratorio 11.5 · Un adattatore LoRA in miniatura

**Che cosa vi serve**: Python 3. **Tempo**: un'ora (ogni esecuzione dura circa mezzo minuto).

### Passo 1. Eseguite il programma

Salvate come `lora.py` ed eseguite con `python3 lora.py`. Due argomenti facoltativi: il rango del compito da imparare e il numero di esempi di addestramento.

```python
# LoRA in miniatura: un "modello" lineare W congelato, e una correzione B·A di rango r.
# Il compito da imparare è uno spostamento del comportamento (una matrice di differenza
# di rango basso), come quando si vuole che il modello smetta di regolarizzare.
import random, sys

random.seed(31)
d = 16                                   # dimensione dei vettori (in un LLM: migliaia)
RANGO_VERO = int(sys.argv[1]) if len(sys.argv) > 1 else 1   # quante "direzioni" cambia il compito
N_ESEMPI = int(sys.argv[2]) if len(sys.argv) > 2 else 40     # esempi di addestramento

def matrice(r, c, s):
    return [[random.gauss(0, s) for _ in range(c)] for _ in range(r)]
def per(M, v):
    return [sum(a * b for a, b in zip(riga, v)) for riga in M]
def somma(M, N):
    return [[a + b for a, b in zip(r1, r2)] for r1, r2 in zip(M, N)]
def prodotto(M, N):
    return [[sum(a * b for a, b in zip(riga, col)) for col in zip(*N)] for riga in M]

W = matrice(d, d, 0.3)                                   # il modello di base, congelato
U, V = matrice(d, RANGO_VERO, 0.5), matrice(RANGO_VERO, d, 0.5)
W_voluto = somma(W, prodotto(U, V))                      # il comportamento desiderato

def dati(n):
    xs = [[random.gauss(0, 1) for _ in range(d)] for _ in range(n)]
    return [(x, per(W_voluto, x)) for x in xs]
addestramento, prova = dati(N_ESEMPI), dati(200)

def errore(Wm, insieme):
    return sum(sum((a - b) ** 2 for a, b in zip(per(Wm, x), y)) for x, y in insieme) / len(insieme)

def addestra_lora(r, passi=1500, lr=0.01):
    B = [[0.0] * r for _ in range(d)]                    # B parte da zero: all'inizio nessuna modifica
    A = matrice(r, d, 0.1)
    for _ in range(passi):
        gB = [[0.0] * r for _ in range(d)]; gA = [[0.0] * d for _ in range(r)]
        for x, y in addestramento:
            Ax = per(A, x)
            e = [a - b for a, b in zip(per(somma(W, prodotto(B, A)), x), y)]
            BTe = [sum(B[i][k] * e[i] for i in range(d)) for k in range(r)]
            for i in range(d):
                for k in range(r):
                    gB[i][k] += 2 * e[i] * Ax[k] / len(addestramento)
            for k in range(r):
                for j in range(d):
                    gA[k][j] += 2 * BTe[k] * x[j] / len(addestramento)
        B = [[b - lr * g for b, g in zip(rb, rg)] for rb, rg in zip(B, gB)]
        A = [[a - lr * g for a, g in zip(ra, rg)] for ra, rg in zip(A, gA)]
    return somma(W, prodotto(B, A))

def addestra_tutto(passi=1500, lr=0.01):
    M = [riga[:] for riga in W]
    for _ in range(passi):
        G = [[0.0] * d for _ in range(d)]
        for x, y in addestramento:
            e = [a - b for a, b in zip(per(M, x), y)]
            for i in range(d):
                for j in range(d):
                    G[i][j] += 2 * e[i] * x[j] / len(addestramento)
        M = [[m - lr * g for m, g in zip(rm, rg)] for rm, rg in zip(M, G)]
    return M

print(f"compito di rango {RANGO_VERO}, {N_ESEMPI} esempi di addestramento, 200 di prova")
print(f"  {'metodo':<22}{'parametri':>10}{'err. addestr.':>15}{'err. prova':>12}")
print(f"  {'modello di base':<22}{0:>10}{errore(W, addestramento):>15.3f}{errore(W, prova):>12.3f}")
for r in [1, 2, 4]:
    M = addestra_lora(r)
    print(f"  {'LoRA rango ' + str(r):<22}{r * 2 * d:>10}{errore(M, addestramento):>15.3f}{errore(M, prova):>12.3f}")
M = addestra_tutto()
print(f"  {'tutti i pesi':<22}{d * d:>10}{errore(M, addestramento):>15.3f}{errore(M, prova):>12.3f}")
```

Uscita:

```
compito di rango 1, 40 esempi di addestramento, 200 di prova
  metodo                 parametri  err. addestr.  err. prova
  modello di base                0         15.275      18.843
  LoRA rango 1                  32          0.000       0.000
  LoRA rango 2                  64          0.000       0.000
  LoRA rango 4                 128          0.000       0.000
  tutti i pesi                 256          0.000       0.000
```

Domanda: nel programma, dove si vede che i pesi del modello di base sono congelati?

<details><summary>Risposta</summary>

Nella funzione `addestra_lora` si aggiornano solo `B` e `A`; `W` non viene mai modificata, e il modello adattato è restituito come `W + B·A`. Notate anche che `B` parte da zero: alla prima iterazione il modello adattato coincide con quello di base.
</details>

### Passo 2. Un compito più complesso

Eseguite `python3 lora.py 4 40`. Uscita:

```
compito di rango 4, 40 esempi di addestramento, 200 di prova
  metodo                 parametri  err. addestr.  err. prova
  modello di base                0         68.956      70.861
  LoRA rango 1                  32         32.614      30.579
  LoRA rango 2                  64         12.139      14.495
  LoRA rango 4                 128          0.000       0.000
  tutti i pesi                 256          0.000       0.000
```

Domanda: come scegliereste il rango per un compito reale, di cui non conoscete il «rango vero»?

<details><summary>Risposta</summary>

Sperimentalmente: si provano alcuni ranghi crescenti e si misura l'errore su esempi di prova tenuti da parte, scegliendo il più piccolo oltre il quale non si migliora. Nel laboratorio sarebbe il rango 4. Nella pratica, valori fra 4 e 64 sono comuni, e conta in genere più la qualità degli esempi che il rango.
</details>

### Passo 3. Pochi esempi

Eseguite `python3 lora.py 1 8`. Uscita:

```
compito di rango 1, 8 esempi di addestramento, 200 di prova
  metodo                 parametri  err. addestr.  err. prova
  modello di base                0          6.812      18.353
  LoRA rango 1                  32          0.000      11.735
  LoRA rango 2                  64          0.000      13.443
  LoRA rango 4                 128          0.000      12.164
  tutti i pesi                 256          0.000      11.717
```

Domanda: se aveste guardato solo la colonna «err. addestr.», che cosa avreste concluso?

<details><summary>Risposta</summary>

Che tutti i metodi hanno imparato perfettamente il compito. Invece l'errore di prova resta alto: hanno imparato a memoria gli 8 esempi. È il motivo per cui la valutazione si fa sempre su esempi non visti, e per cui dieci facciate validate non bastano a un fine-tuning.
</details>

### Passo 4. Il conto su scala reale

Salvate ed eseguite `conta_lora.py`:

```python
# Parametri di un aggiornamento completo e di un adattatore LoRA per una matrice d x k.
d = k = 4096
for r in [4, 8, 16, 64]:
    lora = r * (d + k)
    print(f"rango {r:>2}: {lora:>9,} parametri contro {d * k:,}  ({100 * lora / (d * k):.2f}%)")
```

Uscita:

```
rango  4:    32,768 parametri contro 16,777,216  (0.20%)
rango  8:    65,536 parametri contro 16,777,216  (0.39%)
rango 16:   131,072 parametri contro 16,777,216  (0.78%)
rango 64:   524,288 parametri contro 16,777,216  (3.12%)
```

Domanda: un adattatore di rango 8 applicato a 4 matrici di questo tipo in ciascuno di 32 strati, quanti parametri ha? Quanto occupa a 16 bit?

<details><summary>Risposta</summary>

65.536 × 4 × 32 = 8.388.608 parametri, circa 8,4 milioni; a 2 byte l'uno, circa 17 MB. Il modello di base occupa gigabyte: l'adattatore si conserva, si deposita e si scambia come un piccolo allegato.
</details>

### Passo 5. Progettate il dataset

Senza codice. Scrivete in mezza pagina la specifica di un dataset per adattare un modello alla trascrizione interpretativa di A 31: che cosa è un esempio, da dove vengono gli esempi oggi disponibili e quali vanno esclusi, quanti ne mancano, come misurerete il risultato.

<details><summary>Una soluzione indicativa</summary>

Un esempio: ingresso, un'istruzione breve più la diplomatica validata di un'unità (o di un paragrafo); uscita, l'interpretativa validata sotto la *Nota al testo* 1.0. Disponibili oggi: frontespizio–c. 5r della nuova applicazione, circa mille parole. Esclusi: il livello B archiviato, prodotto sotto un regime superato, finché non sarà rifatto. Ne mancano molti: almeno centinaia di unità, che si accumuleranno lotto dopo lotto. Misura: densità di intervento sulle carte di prova, con la tassonomia del log; controllo mirato sulle forme di «ciò che si conserva» (`segne`, `mesa`, `doppo`, `perficione`, `Colleggio`); confronto con il modello di base sulle stesse carte. La divisione fra addestramento e prova è l'argomento del laboratorio 11.6.
</details>
