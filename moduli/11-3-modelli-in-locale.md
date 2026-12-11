# Lezione 11.3 · Il modello sul vostro computer: memoria e quantizzazione

**Parte**: Modulo 11 · L'ecosistema · lezione 3 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, 45 minuti · laboratorio, un'ora
**Percorsi**: P6, P5

## Dove eravamo rimasti

Nella lezione 11.1 abbiamo visto che un modello a pesi aperti è un file, e che un file si può identificare, depositare, citare. Nella lezione 11.2 abbiamo fatto i conti di un servizio chiuso: si paga a token, la norma ripetuta e il ragionamento dominano la spesa, e i dati partono verso il fornitore.

Oggi prendiamo l'altra strada fino in fondo: scaricare il file dei pesi ed eseguirlo su un computer vostro. Il concetto centrale della lezione è questo: **il vincolo di un modello in locale è la memoria, e la quantizzazione scambia precisione dei pesi con memoria.** Vedremo che lo scambio è quasi sempre conveniente, ma che ha un costo preciso, e che quel costo cade proprio sulle decisioni che a un filologo stanno più a cuore.

## Livello 1 · Essenziale

### Perché mai eseguire un modello in casa

Prima di tutto, le ragioni. Sono quattro, e le avete già incontrate.

1. **Riservatezza.** Il testo non esce dal vostro computer. Per A 31 conta poco; per un carteggio del Novecento o per i dati di persone viventi può essere l'unica strada accettabile.
2. **Ripetibilità.** Il file dei pesi non cambia. Con la lezione 11.1 sapete già che è necessario, anche se non sufficiente.
3. **Costo marginale nullo.** Dopo aver comprato il computer, una passata in più non costa niente, se non tempo ed elettricità. Il loop K diventa gratuito.
4. **Indipendenza.** Nessun fornitore può ritirare il modello o cambiarne le condizioni.

E la ragione contro, che non va dimenticata: in genere i modelli che girano su un computer personale sono meno capaci dei migliori servizi chiusi. Lo dicevamo nella lezione 11.1.

### Il vincolo: la memoria

Un modello, per funzionare, deve avere tutti i suoi pesi a portata di mano, cioè nella memoria veloce: quella della scheda grafica, o la memoria principale di un computer che la condivide con il processore. Se i pesi non ci stanno, il modello non parte, oppure parte lentissimo.

Quanta memoria serve? La regola è una moltiplicazione:

**memoria ≈ numero di parametri × byte per parametro**

I file originali dei modelli, in genere, usano numeri a 16 bit, cioè 2 byte per peso. Un modello da 8 miliardi di parametri occupa quindi 8 miliardi × 2 = 16 miliardi di byte, circa 16 GB. Un portatile comune ha 16 GB di memoria in tutto, e ne servono alcuni per il sistema operativo e per il resto. Quel modello, così com'è, non ci sta.

### L'idea della quantizzazione: un righello con meno tacche

Ecco l'idea che risolve il problema. Pensate a un righello. Uno di precisione ha le tacche ogni mezzo millimetro; uno da scuola ogni millimetro; uno da muratore ogni centimetro. Misurate un foglio con tutti e tre: avrete 29,7 cm, 29,7 cm e 30 cm. Il terzo righello sbaglia di 3 millimetri, ma è molto più facile da portare in tasca, e per molti scopi basta.

La **quantizzazione** fa la stessa cosa con i pesi. Invece di scrivere ogni peso con 16 bit, cioè con 65.536 tacche possibili, lo si scrive con 8 bit (256 tacche) o con 4 bit (16 tacche). Ogni peso viene arrotondato alla tacca più vicina.

Facciamolo a mano, con il laboratorio. Prendiamo tre pesi: 0,12; −0,40; 0,33. Con 4 bit usiamo gli interi da −7 a 7. Il peso più grande in valore assoluto è 0,40: lo facciamo corrispondere a 7. Ogni tacca vale quindi 0,40 / 7, circa 0,057. Ora arrotondiamo:

| peso originale | diviso per la tacca | arrotondato | ricostruito |
|---|---|---|---|
| 0,12 | 2,1 | 2 | 0,114 |
| −0,40 | −7,0 | −7 | −0,400 |
| 0,33 | 5,8 | 6 | 0,343 |

L'errore è di pochi millesimi. E il guadagno è enorme: ogni peso occupa 4 bit invece di 16, un quarto. Il nostro modello da 8 miliardi passa da 16 GB a circa 4 GB, più un piccolo spazio per le «scale» (il valore della tacca di ogni gruppo di pesi). Ora sta su un portatile.

### Che cosa si perde

Si perde qualcosa? Sì, sempre un po'. La domanda è *quanto*, e la risposta, per i modelli di oggi, è in genere: a 8 bit quasi niente, a 4 bit poco, sotto i 4 bit sempre di più. La regola pratica diffusa fra chi usa modelli in locale è che 4 bit sono il compromesso abituale, e che un modello più grande quantizzato a 4 bit spesso fa meglio di un modello più piccolo a 16 bit che occupa la stessa memoria.

Ma «poco» non vuol dire «niente», e al livello 2 vedremo esattamente dove cade la perdita.

### Gli strumenti

Non dovete scrivere voi il programma che esegue il modello. Ne esistono di diffusi e gratuiti.

- **llama.cpp** è un motore di esecuzione scritto per funzionare bene sui processori comuni e sulle schede grafiche dei portatili. Ha un proprio formato di file per i pesi quantizzati, **GGUF**, che contiene in un unico file pesi, tokenizzatore e configurazione.
- **Ollama** è uno strumento nato sopra quel motore (dal 2025 usa per alcuni modelli un motore proprio, sulla stessa libreria di base), che riduce tutto a un comando: scaricate un modello con il suo nome, e lo usate da terminale o da un vostro programma.

Quando scaricate un modello in formato GGUF, il nome del file vi dice di solito il livello di quantizzazione, con sigle come `Q8_0` o `Q4_K_M`. Quella sigla fa parte dell'identità dello strumento, come il numero di versione del Prompt B.

### La memoria del contesto

Un'ultima voce di memoria, che avete visto nella lezione 4.6: la **KV cache**. Mentre il modello legge e scrive, conserva chiavi e valori di tutti i token già elaborati, per non ricalcolarli. Più lungo è il contesto, più memoria serve. Per contesti brevi è poca; per contesti lunghi, come quello della vostra sessione primaria che ha in memoria protocollo, norme e unità precedenti, può superare la memoria dei pesi stessi. Al livello 2 lo vediamo con i numeri.

### Verifica

<details><summary>Quanta memoria occupano i pesi di un modello da 14 miliardi di parametri a 16, 8 e 4 bit?</summary>

28 GB, 14 GB e 7 GB: parametri per byte per parametro (2, 1, 0,5), più un piccolo spazio per le scale e la memoria del contesto.
</details>

<details><summary>Che cosa vuol dire quantizzare un peso a 4 bit?</summary>

Rappresentarlo con uno di 16 valori interi (per esempio da −7 a 7, nello schema simmetrico usato qui), moltiplicato per una scala comune a un gruppo di pesi. Il peso viene arrotondato alla tacca più vicina.
</details>

<details><summary>Perché la sigla `Q4_K_M` va registrata nella dichiarazione d'ambiente?</summary>

Perché due file dello stesso modello quantizzati in modo diverso hanno pesi diversi, e possono dare uscite diverse: il livello di quantizzazione è parte dell'identità dello strumento.
</details>

### Riepilogo in cinque righe

1. In locale si guadagnano riservatezza, ripetibilità, costo marginale nullo e indipendenza; si perde in genere capacità.
2. Il vincolo è la memoria: parametri × byte per parametro, più la KV cache del contesto.
3. La quantizzazione arrotonda ogni peso a poche tacche: 4 bit occupano un quarto di 16.
4. A 8 bit la perdita è minima, a 4 bit piccola, sotto i 4 bit cresce in fretta.
5. llama.cpp, il formato GGUF e Ollama rendono l'esecuzione locale accessibile; la sigla di quantizzazione fa parte dell'identità del modello.

## Livello 2 · Approfondito

### L'errore, misurato

Al livello 1 abbiamo quantizzato tre pesi. Il laboratorio fa lo stesso su 100.000 pesi casuali, distribuiti come i pesi di una rete (media zero, deviazione 0,02), quantizzati per gruppi di 32 con una scala per gruppo. Ecco l'errore medio, espresso come percentuale della deviazione dei pesi:

| bit | errore medio |
|---|---|
| 8 | 0,4% |
| 4 | 8,2% |
| 3 | 19,1% |
| 2 | 55,1% |

Guardate il salto: da 8 a 4 bit l'errore cresce di venti volte, ma resta piccolo rispetto alla variabilità naturale dei pesi; da 4 a 2 bit diventa più della metà di quella variabilità. (Nello schema simmetrico del laboratorio, «2 bit» significa in realtà tre soli valori, −1, 0 e 1, perché lo zero occupa una tacca.)

### Le decisioni sul filo del rasoio

Ma l'errore sui pesi non è ciò che vi interessa. Vi interessa se cambia ciò che il modello *scrive*. Il laboratorio costruisce allora 2.000 «decisioni» giocattolo: due forme in gara, per esempio `fu` e `fù`, ciascuna con un punteggio calcolato da 256 pesi. Vince la forma con il punteggio più alto. Poi quantizza i pesi e guarda se il vincitore cambia.

| bit | decisioni cambiate su 2.000 | di cui con margine piccolo (< 0,05) |
|---|---|---|
| 8 | 2 | 2 |
| 4 | 58 | 45 |
| 3 | 145 | 83 |
| 2 | 412 | 93 |

A 4 bit cambia circa il 3% delle decisioni, e più di tre quarti di quelle che cambiano erano già quasi alla pari prima della quantizzazione. La quantizzazione, cioè, non stravolge le scelte nette: sposta quelle in bilico.

Ora pensate a quali sono, nel vostro lavoro, le decisioni in bilico. Non `Palermo` contro `Parigi`. Sono `segne` contro `segno`, `Colleggio` contro `Collegio`, e al livello A `fu` contro `fù`: forme del testimone che il modello considera possibili ma meno probabili di un'alternativa attesa, la forma standard o la forma più frequente nella pagina. Il profilo del testimone dice delle prime che sono «le forme su cui i modelli sbagliano in silenzio». La quantizzazione tocca in modo selettivo la zona in cui il vostro protocollo è già più fragile. Non è una ragione per evitarla; è una ragione per valutarla *su quelle forme*, non su un punteggio medio.

### Perché i gruppi, e il problema dei valori anomali

Perché quantizzare per gruppi di 32 pesi invece di usare una scala unica per tutti? Il laboratorio ve lo fa provare: con gruppi di 256 l'errore medio a 4 bit sale dall'8,2% al 10,9% e le decisioni cambiate da 58 a 89.

La ragione si vede bene con un esempio estremo. Aggiungete ai nostri tre pesi un quarto peso anomalo, 2,0. Ora la tacca vale 2,0 / 7, circa 0,29, e i tre pesi originali diventano 0,0; −0,286; 0,286. Il peso 0,12 è sparito, e gli altri due sono stati deformati. Un solo valore fuori scala ha rovinato la precisione di tutto il gruppo. Nei modelli reali questi valori anomali esistono davvero, e gran parte della ricerca sulla quantizzazione, come vedremo al livello 3, consiste nel gestirli.

### La KV cache, in numeri

Nella lezione 8.2 avete fatto il conto per un modello da 70 miliardi di parametri. Rifacciamolo per un modello di medie dimensioni, con una configurazione **ipotetica** ma realistica (32 strati, 8 teste per chiavi e valori, vettori da 128 numeri a 2 byte), ogni token di contesto occupa 2 × 32 × 8 × 128 × 2 = 131.072 byte. Quindi:

| token di contesto | memoria della KV cache |
|---|---|
| 2.000 | 0,26 GB |
| 8.000 | 1,05 GB |
| 32.000 | 4,19 GB |
| 128.000 | 16,78 GB |

Una passata B del vostro protocollo, circa 10.000 token fra prompt, profilo e diplomatica, sta comodamente sotto i 2 GB. La sessione primaria a contesto esteso, con protocollo, norme e unità precedenti, potrebbe richiedere da sola più memoria del modello quantizzato.

### Nel vostro lavoro: un terzo fornitore congelato

Mettiamo insieme. Un modello a pesi aperti da 8 miliardi di parametri, quantizzato a 4 bit, occupa circa 4-5 GB e gira su un portatile recente. Che cosa ci fareste?

Per il livello A, onestamente, poco: servirebbe un modello a pesi aperti capace di leggere immagini, e con la mano di A 31 è probabile che sbagli più dei due modelli chiusi. Ma il livello B è un'altra storia. Il lotto 1 ha mostrato che al livello B, dove la norma è scritta, «i modelli convergono al punto di essere indistinguibili», e che le divergenze cadono dove il prompt tace o si contraddice. È un compito di applicazione di regole a un testo già letto, e un modello locale ben scelto potrebbe affrontarlo. Sarebbe il terzo fornitore che le note editoriali auspicano, con tre proprietà in più: congelato, gratuito a ogni passata, riservato.

La condizione, come sempre, è la valutazione: le stesse carte, le stesse metriche, e un controllo mirato sulle forme di «ciò che si conserva». E nella dichiarazione d'ambiente andrebbero, oltre al nome del modello, la sigla di quantizzazione e l'impronta del file.

### Verifica

<details><summary>Nel laboratorio, a 4 bit cambiano 58 decisioni su 2.000. Perché più di tre quarti avevano un margine piccolo?</summary>

Perché la quantizzazione introduce un errore piccolo sui punteggi: basta a ribaltare una decisione solo se i due candidati erano già vicini. Le scelte nette restano nette.
</details>

<details><summary>Perché questo risultato riguarda da vicino forme come `segne` o `fu`?</summary>

Perché sono forme che il modello considera possibili ma meno probabili di un'alternativa attesa (*segno*; per `fu`, il `fù` che domina la pagina): decisioni in bilico, che sono proprio quelle che la quantizzazione può spostare. Una valutazione della quantizzazione va fatta su quelle forme.
</details>

<details><summary>Perché un solo valore anomalo peggiora la quantizzazione di tutto il gruppo?</summary>

Perché la scala del gruppo è fissata dal valore più grande: se è anomalo, la tacca diventa grossolana e tutti gli altri pesi vengono arrotondati male, alcuni fino a zero.
</details>

## Livello 3 · Esperto

### Lo schema, in formule

Nello schema simmetrico per gruppi usato nel laboratorio, per un gruppo di pesi w₁ … w_g e un numero di bit b:

L = 2^(b−1) − 1   (il livello massimo: 7 per 4 bit, 127 per 8 bit)
s = max |wᵢ| / L   (la scala del gruppo)
qᵢ = arrotonda(wᵢ / s)   (l'intero conservato)
ŵᵢ = qᵢ · s   (il peso ricostruito)

L'errore di arrotondamento è al più s / 2 per peso. La memoria effettiva per peso è b bit più la quota della scala: con gruppi di 32 e una scala a 16 bit, 16 / 32 = 0,5 bit in più per peso, cioè 4,5 bit «effettivi» per uno schema a 4 bit. È la ragione per cui un modello da 8 miliardi a 4 bit occupa in pratica un po' più di 4 GB.

I formati reali sono più raffinati: schemi asimmetrici (con uno zero spostato), scale a loro volta quantizzate, numero di bit diverso per strati diversi. Le sigle dei file GGUF come `Q4_K_M` indicano proprio varianti di questo tipo, che il formato documenta.

### Che cosa ha detto la ricerca

Tre risultati hanno segnato il campo.

- **LLM.int8()** (Dettmers e altri, 2022) ha mostrato che nei modelli grandi compaiono poche dimensioni con valori anomali molto grandi nelle attivazioni, e che quantizzarle insieme alle altre degrada il modello. La soluzione era tenerle a 16 bit e quantizzare il resto a 8. È il problema del nostro peso 2,0, su scala reale.
- **GPTQ** (Frantar e altri, 2022) quantizza i pesi uno strato alla volta, correggendo l'errore introdotto su ogni peso con un aggiustamento dei pesi non ancora quantizzati, sfruttando informazione di secondo ordine. Ha reso praticabili i 4 bit su modelli molto grandi.
- **AWQ** (Lin e altri, 2023) osserva che non tutti i pesi contano allo stesso modo: quelli che moltiplicano attivazioni grandi sono più importanti, e conviene proteggerli con scale apposite.

Per misurare la perdita si usa spesso la **perplessità** su un testo di riferimento (modulo 5): quanto il modello quantizzato è «sorpreso» rispetto all'originale. È una misura utile ma media, e il livello 2 vi ha mostrato perché a voi non basta: le decisioni che contano sono in coda.

### La velocità

Generare un token richiede di leggere dalla memoria tutti i pesi del modello. Per questo, nella generazione, il limite è spesso la **larghezza di banda della memoria**, non la potenza di calcolo. Una stima grossolana del tetto è: token al secondo ≈ larghezza di banda / dimensione del modello in memoria. Un modello quantizzato da 4,5 GB su una memoria che trasferisce 100 GB al secondo non supererà circa 22 token al secondo (100 diviso 4,5). La quantizzazione, riducendo i byte da leggere, rende quindi il modello anche più veloce, oltre che più piccolo.

### Letture del livello 3

- Dettmers e altri, *LLM.int8(): 8-bit Matrix Multiplication for Transformers at Scale*, 2022.
- Frantar e altri, *GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers*, 2022.
- Lin e altri, *AWQ: Activation-aware Weight Quantization for LLM Compression and Acceleration*, 2023.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | [Ollama](https://ollama.com), pagina della libreria dei modelli | 20 min | i nomi dei modelli e le varianti per dimensione e quantizzazione | quale modello da circa 8 miliardi di parametri a 4 bit potreste eseguire sul vostro computer? |
| 2 | [llama.cpp](https://github.com/ggml-org/llama.cpp), il file README | 30 min | i formati supportati e le sigle di quantizzazione | che cosa distingue `Q8_0` da `Q4_K_M`? |
| 3 | Maarten Grootendorst, *A Visual Guide to Quantization* (2024) | 60 min | le figure su scale, gruppi e valori anomali | sapreste ridisegnare la figura dei valori anomali con il peso 2,0 del laboratorio? |
| 4 | Dettmers e altri, 2022, introduzione e sezione sulle caratteristiche anomale | 45 min | da quale dimensione di modello compaiono | che cosa corrisponde, nel loro lavoro, al nostro peso 2,0? |
| 5 | Nel repository: [profilo del testimone](REPO:profili/BCP-2-Qq-A-31.md), sezione *Geminate, scempie, vocali* | 15 min | le forme su cui i modelli sbagliano in silenzio | quali di queste usereste per valutare un modello quantizzato? |

## Percorsi trasversali che passano da qui

- **L'AI in un progetto di ricerca** (moduli 11 → 12 → 13): eseguire in proprio è la risposta tecnica alle domande di riservatezza e di ripetibilità che il modulo 12 pone in termini di governo.
- **La matematica minima** (moduli 1 → 2 → 3 → 11): arrotondamento, scala, errore medio, e il prodotto scalare che decide fra due forme; nulla di più di quanto avete già visto, applicato ai pesi.

## Laboratorio 11.3 · Quantizzare a mano

**Che cosa vi serve**: Python 3. Facoltativo: Ollama installato. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Salvate come `quantizza.py` ed eseguite con `python3 quantizza.py`. Ci mette un paio di secondi.

```python
# Quantizzazione a mano: quanta memoria si risparmia, quanto errore si introduce,
# e quante "decisioni" di un modello giocattolo cambiano.
import random

BIT = [16, 8, 4, 3, 2]

print("1. Memoria dei soli pesi (GB = miliardi di byte)")
print("   parametri " + "".join(f"{b:>6}bit" for b in BIT))
for miliardi in [1, 8, 14, 70]:
    print(f"   {miliardi:>5} mld " + "".join(f"{miliardi * b / 8:>9.1f}" for b in BIT))

def quantizza(pesi, bit, gruppo=32):
    """Simmetrica per gruppi: ogni gruppo ha la sua scala (il massimo in valore assoluto)."""
    livelli = 2 ** (bit - 1) - 1                 # 4 bit -> interi da -7 a 7
    ricostruiti = []
    for i in range(0, len(pesi), gruppo):
        blocco = pesi[i:i + gruppo]
        m = max(abs(w) for w in blocco) or 1.0
        ricostruiti += [round(w / m * livelli) * m / livelli for w in blocco]
    return ricostruiti

print("\n2. Tre pesi a 4 bit")
pesi = [0.12, -0.40, 0.33]
print("   originali:   ", pesi)
print("   ricostruiti: ", [round(w, 3) for w in quantizza(pesi, 4)])

random.seed(31)
print("\n3. Errore medio su 100.000 pesi casuali")
pesi = [random.gauss(0, 0.02) for _ in range(100_000)]
for b in BIT[1:]:
    q = quantizza(pesi, b)
    errore = sum(abs(a - c) for a, c in zip(pesi, q)) / len(pesi)
    print(f"   {b} bit: errore medio {errore:.5f}  ({100 * errore / 0.02:.1f}% della deviazione dei pesi)")

print("\n4. Decisioni che cambiano: 2.000 scelte fra due forme (es. 'fu' e 'fù')")
d = 256
cambiate = {b: 0 for b in BIT[1:]}
vicine = {b: 0 for b in BIT[1:]}
for prova in range(2000):
    x = [random.gauss(0, 1) for _ in range(d)]
    w_a = [random.gauss(0, 0.02) for _ in range(d)]
    w_b = [random.gauss(0, 0.02) for _ in range(d)]
    margine = sum(p * q for p, q in zip(w_a, x)) - sum(p * q for p, q in zip(w_b, x))
    for b in BIT[1:]:
        qa, qb = quantizza(w_a, b), quantizza(w_b, b)
        m_q = sum(p * q for p, q in zip(qa, x)) - sum(p * q for p, q in zip(qb, x))
        if (margine > 0) != (m_q > 0):
            cambiate[b] += 1
            if abs(margine) < 0.05:
                vicine[b] += 1
for b in BIT[1:]:
    print(f"   {b} bit: {cambiate[b]:>4} decisioni cambiate su 2000, di cui {vicine[b]} con margine < 0,05")
```

Dovete ottenere:

```
1. Memoria dei soli pesi (GB = miliardi di byte)
   parametri     16bit     8bit     4bit     3bit     2bit
       1 mld       2.0      1.0      0.5      0.4      0.2
       8 mld      16.0      8.0      4.0      3.0      2.0
      14 mld      28.0     14.0      7.0      5.2      3.5
      70 mld     140.0     70.0     35.0     26.2     17.5

2. Tre pesi a 4 bit
   originali:    [0.12, -0.4, 0.33]
   ricostruiti:  [0.114, -0.4, 0.343]

3. Errore medio su 100.000 pesi casuali
   8 bit: errore medio 0.00009  (0.4% della deviazione dei pesi)
   4 bit: errore medio 0.00163  (8.2% della deviazione dei pesi)
   3 bit: errore medio 0.00381  (19.1% della deviazione dei pesi)
   2 bit: errore medio 0.01102  (55.1% della deviazione dei pesi)

4. Decisioni che cambiano: 2.000 scelte fra due forme (es. 'fu' e 'fù')
   8 bit:    2 decisioni cambiate su 2000, di cui 2 con margine < 0,05
   4 bit:   58 decisioni cambiate su 2000, di cui 45 con margine < 0,05
   3 bit:  145 decisioni cambiate su 2000, di cui 83 con margine < 0,05
   2 bit:  412 decisioni cambiate su 2000, di cui 93 con margine < 0,05
```

Domanda: un modello da 70 miliardi di parametri a 4 bit entra in un computer con 32 GB di memoria?

<details><summary>Risposta</summary>

No: i soli pesi occupano 35 GB, più le scale e la KV cache. Servirebbe una quantizzazione più aggressiva (3 bit: 26,2 GB, ancora al limite) con una perdita di qualità maggiore, oppure un computer con più memoria.
</details>

### Passo 2. Una scala sola per molti pesi

Nella definizione della funzione cambiate `gruppo=32` in `gruppo=256`. Eseguite. Le sezioni 3 e 4 diventano:

```
3. Errore medio su 100.000 pesi casuali
   8 bit: errore medio 0.00012  (0.6% della deviazione dei pesi)
   4 bit: errore medio 0.00218  (10.9% della deviazione dei pesi)
   3 bit: errore medio 0.00509  (25.4% della deviazione dei pesi)
   2 bit: errore medio 0.01364  (68.2% della deviazione dei pesi)

4. Decisioni che cambiano: 2.000 scelte fra due forme (es. 'fu' e 'fù')
   8 bit:    7 decisioni cambiate su 2000, di cui 7 con margine < 0,05
   4 bit:   89 decisioni cambiate su 2000, di cui 70 con margine < 0,05
   3 bit:  182 decisioni cambiate su 2000, di cui 78 con margine < 0,05
   2 bit:  496 decisioni cambiate su 2000, di cui 86 con margine < 0,05
```

Domanda: perché gruppi più grandi danno errori più grandi, anche se i pesi sono gli stessi?

<details><summary>Risposta</summary>

Perché in un gruppo più grande è più probabile che ci sia un peso più grande degli altri, e la scala si adatta a quello: la tacca diventa più larga per tutti. Gruppi piccoli costano un po' di memoria in più (più scale da conservare) e rendono di più in precisione.
</details>

Rimettete `gruppo=32`.

### Passo 3. Il valore anomalo

Nella sezione 2 cambiate `pesi = [0.12, -0.40, 0.33]` in `pesi = [0.12, -0.40, 0.33, 2.0]`. Le due righe della sezione 2 diventano:

```
   originali:    [0.12, -0.4, 0.33, 2.0]
   ricostruiti:  [0.0, -0.286, 0.286, 2.0]
```

Le sezioni 3 e 4 non cambiano, perché lì i pesi vengono rigenerati. Domanda: che cosa è successo a 0,12, e come lo evitereste?

<details><summary>Risposta</summary>

È diventato zero: con la scala fissata da 2,0 la tacca vale circa 0,29, e 0,12 è più vicino a zero che a una tacca. Si evita isolando il valore anomalo (conservarlo a parte, con più bit, come fa LLM.int8()), oppure usando gruppi più piccoli, così che l'anomalia rovini meno pesi.
</details>

### Passo 4. La memoria del contesto

Salvate ed eseguite questo secondo programma, `kvcache.py`:

```python
# Memoria della KV cache per una configurazione IPOTETICA di modello medio.
strati, teste_kv, dim_testa, byte_per_numero = 32, 8, 128, 2
per_token = 2 * strati * teste_kv * dim_testa * byte_per_numero   # 2 = chiavi e valori
print(f"byte per token: {per_token}")
for n in [2_000, 8_000, 32_000, 128_000]:
    print(f"{n:>7} token di contesto: {per_token * n / 1e9:5.2f} GB")
```

Uscita:

```
byte per token: 131072
   2000 token di contesto:  0.26 GB
   8000 token di contesto:  1.05 GB
  32000 token di contesto:  4.19 GB
 128000 token di contesto: 16.78 GB
```

Domanda: con un modello da 8 miliardi a 4 bit (circa 4,5 GB) e 16 GB di memoria, che lunghezza di contesto potete permettervi, lasciando 4 GB al sistema?

<details><summary>Risposta</summary>

Restano circa 7,5 GB per la KV cache: con 131.072 byte per token, circa 57.000 token. Una passata B (circa 10.000 token) ci sta largamente; una sessione a contesto esteso molto lunga no. Esistono anche KV cache quantizzate, che riducono questa voce: ma sono, di nuovo, un'impostazione da dichiarare.
</details>

### Passo 5 (facoltativo). Un modello vero

Se avete installato Ollama, scaricate un modello a pesi aperti di circa 8 miliardi di parametri, scelto dalla libreria del sito. Con il comando `ollama show` seguito dal nome del modello leggete la sua scheda: cercate il numero di parametri, la lunghezza massima del contesto e la quantizzazione. Poi date al modello il Prompt B v2.3, il profilo del testimone e la diplomatica validata di un'unità già lavorata, per esempio cc. 3v-4r, e confrontate il risultato con l'interpretativa validata.

<details><summary>Che cosa osservare</summary>

Annotate prima di tutto i dati d'ambiente (nome, quantizzazione, versione di Ollama, data): sono la dichiarazione V1 del vostro terzo fornitore. Poi guardate le forme della lista «ciò che si conserva» del profilo: `segne`, `mesa`, `doppo`, `monasterio`, `avea`. Le note editoriali registrano che sulle quattro passate dei due modelli chiusi, per questa unità, sono arrivate tutte intatte. Se il modello locale ne regolarizza qualcuna, avete misurato esattamente il costo che vi interessa, invece di una media.
</details>
