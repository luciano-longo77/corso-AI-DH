# Lezione 11.2 · Parlare a un modello da programma: API, token, costi

**Parte**: Modulo 11 · L'ecosistema · lezione 2 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, 45 minuti · laboratorio, un'ora
**Percorsi**: P6, P3

## Dove eravamo rimasti

Nella lezione 11.1 abbiamo distinto tre modi di avere un modello: come servizio (chiuso), come file (pesi aperti), come file con la sua storia documentata (open source in senso pieno). Abbiamo visto che il vostro protocollo usa due servizi chiusi, e che questo ha un prezzo in ripetibilità.

Oggi restiamo sui servizi, ma cambiamo porta d'ingresso. Finora avete usato Claude e Gemini attraverso la chat, o attraverso sub-agenti di Claude Code. Esiste un'altra porta, quella che usano i programmi: l'**API**. Il concetto centrale della lezione è uno: **attraverso l'API tutto diventa token, e il token è insieme l'unità di misura del lavoro, del costo e del controllo.** Se capite che cosa entra e che cosa esce in token, sapete quanto costa un lotto, dove si risparmia e che cosa potete registrare.

## Livello 1 · Essenziale

### Dallo sportello al modulo

Immaginate due modi di chiedere una riproduzione in biblioteca. Il primo è lo sportello: parlate con un bibliotecario, spiegate, lui capisce, vi chiede un chiarimento, alla fine vi consegna qualcosa. Il secondo è il modulo prestampato: compilate campi precisi (segnatura, carte, formato, risoluzione), lo consegnate, e ricevete un pacco con dentro la riproduzione e una ricevuta che dice che cosa è stato fatto e quanto vi costa.

La chat è lo sportello. L'**API** (*Application Programming Interface*, interfaccia di programmazione) è il modulo. Un vostro programma, invece di una persona, compila una richiesta strutturata, la spedisce al fornitore e riceve una risposta strutturata.

Una richiesta contiene, nella sua forma minima, quattro cose:

- il **modello** che volete, con il suo nome tecnico esatto;
- le **istruzioni di sistema** (*system*): è il posto naturale del vostro Prompt B;
- i **messaggi**: la conversazione, che nel vostro caso è un solo messaggio con il profilo del testimone e la diplomatica da normalizzare;
- un **limite di lunghezza** della risposta (*max_tokens*), oltre il quale il modello viene interrotto.

La risposta contiene il testo prodotto e, ed è questo che ci interessa oggi, una **ricevuta**: quanti token sono entrati, quanti sono usciti, perché la generazione si è fermata.

### Perché passare dal modulo invece che dallo sportello

Per voi i vantaggi dell'API sono tre, e corrispondono a tre garanzie del protocollo.

1. **Si registra tutto, da sé.** Ogni richiesta e ogni risposta possono essere salvate dal programma con la data, il nome esatto del modello e i conteggi. La dichiarazione d'ambiente V1 non dipende più dalla vostra memoria.
2. **Si ripete senza fatica.** Il loop K diventa un ciclo di programma: cinque passate per unità al livello A, quattro al livello B, come nel lotto 2, senza aprire nove chat.
3. **Si fissa ciò che si può fissare.** Il prompt è identico byte per byte a ogni chiamata, il profilo pure. In chat, un copia-incolla sbagliato basta a cambiare lo strumento.

Che cosa *non* vi dà l'API? Non vi dà il determinismo. Ci torniamo al livello 2.

### Il token è la moneta

Nel modulo 3, e in particolare nella lezione 3.3, avete visto che il modello non legge parole ma **token**: pezzi di parola prodotti dal tokenizzatore. `Colleggio` può diventare due o tre token, `perficione` anche di più, perché sono forme rare. Ecco la novità di oggi: **il fornitore vi fa pagare a token**. Non a pagina, non a richiesta.

E vi fa pagare in due tariffe diverse:

- i **token in ingresso**: tutto ciò che mandate, cioè prompt, profilo, diplomatica, immagini;
- i **token in uscita**: tutto ciò che il modello produce.

I token in uscita costano parecchie volte di più di quelli in ingresso. Nei listini pubblici dei grandi fornitori, a fine 2026, un rapporto di uno a cinque era comune. Perché? Perché per leggere l'ingresso il modello fa un solo passaggio su tutti i token insieme, mentre per scrivere l'uscita deve fare un passaggio per ogni token, uno dopo l'altro, come avete visto nel modulo 6.

### Che cosa entra, in una vostra passata

Facciamo il conto per una passata B, con le stime del laboratorio. Il Prompt B v2.3 è lungo circa 23.000 caratteri: con l'ipotesi di 3,5 caratteri per token, circa 6.400 token. Il profilo del testimone circa 3.400. La diplomatica di un'unità qualche centinaio. Totale: circa 10.000 token in ingresso.

Che cosa esce? L'interpretativa dell'unità, qualche centinaio di token. Ma c'è una voce che molti dimenticano: i modelli che «ragionano» prima di rispondere producono token di ragionamento, e quei token **si pagano come uscita**, anche quando non li vedete. Nel laboratorio, con un'ipotesi di 2.000 token di ragionamento per passata, il ragionamento pesa quasi quanto tutto l'ingresso.

Guardate dove vanno i soldi in una passata B, secondo le ipotesi del laboratorio:

| voce | quota del costo |
|---|---|
| ingresso (prompt, profilo, diplomatica) | 45% |
| uscita visibile (l'interpretativa) | 10% |
| ragionamento | 45% |

Il testo che vi interessa, l'interpretativa, è un decimo della spesa. Il resto è la norma ripetuta e il pensiero del modello.

### Tre leve per spendere meno

**Prima leva: la cache del prompt** (*prompt caching*). Il Prompt B è identico in ogni passata. Molti fornitori permettono di dire: «questa parte iniziale l'hai già vista, tienila da parte». Le volte successive quella parte costa molto meno, in genere una piccola frazione del prezzo normale. Con la nostra ipotesi di un decimo, il lotto 2 costa circa un terzo in meno.

**Seconda leva: l'elaborazione differita** (*batch*). Se non vi serve la risposta subito, potete spedire tutte le richieste insieme e accettare di riceverle nel giro di ore. In cambio il fornitore applica uno sconto, in genere la metà del prezzo.

**Terza leva: il modello.** Ogni fornitore ha modelli grandi e piccoli, con prezzi molto diversi. Per il livello A, dove si legge dall'immagine, vi serve il più capace. Per altri compiti forse no. Ma attenzione: questa leva non è gratuita, perché cambiare modello è cambiare strumento.

### Verifica

<details><summary>Quali sono le quattro parti minime di una richiesta, e dove mettereste il Prompt B?</summary>

Il nome del modello, le istruzioni di sistema, i messaggi, il limite di lunghezza della risposta. Il Prompt B va nelle istruzioni di sistema; profilo e diplomatica nel messaggio.
</details>

<details><summary>Perché i token in uscita costano più di quelli in ingresso?</summary>

Perché l'ingresso si elabora in un solo passaggio su tutti i token insieme, mentre l'uscita richiede un passaggio del modello per ogni token generato, uno dopo l'altro.
</details>

<details><summary>Perché il ragionamento del modello può pesare quasi metà del costo di una passata?</summary>

Perché i token di ragionamento sono generati come qualunque altro token di uscita e sono fatturati alla tariffa più alta, anche quando l'interfaccia non li mostra.
</details>

### Riepilogo in cinque righe

1. L'API è il modulo prestampato: richiesta strutturata, risposta strutturata, con una ricevuta in token.
2. Per voi serve a registrare tutto, a ripetere il loop K senza fatica, a tenere il prompt identico.
3. Si paga a token, con l'uscita molto più cara dell'ingresso; il ragionamento si paga come uscita.
4. Nelle vostre passate il costo è dominato dalla norma ripetuta e dal ragionamento, non dal testo prodotto.
5. Le leve sono la cache del prompt, l'elaborazione differita e la scelta del modello, che però cambia lo strumento.

## Livello 2 · Approfondito

### Il conto del lotto 2

Mettiamo insieme i pezzi con i numeri del laboratorio, ricordando che i prezzi sono **ipotetici** (3 unità di costo per milione di token in ingresso, 15 in uscita) e che le stime di token sono approssimate.

| | passata A | passata B |
|---|---|---|
| ingresso fisso (prompt + profilo) | ≈ 6.100 token | ≈ 9.800 token |
| ingresso variabile | due facciate fotografate, ipotesi 3.000 token | la diplomatica, ≈ 380 token |
| uscita visibile | ≈ 380 token | ≈ 450 token |
| ragionamento (ipotesi) | 2.000 token | 2.000 token |
| costo | 0,063 | 0,067 |

Il lotto 2, come dichiarato nel PARAMETRI, ha 5 unità, 5 passate al livello A e 4 al livello B: 45 passate. Costo stimato: 2,92 unità senza cache, 1,98 con la cache. Se l'unità di costo fosse il dollaro, un lotto costerebbe meno di tre dollari. È una cifra piccola, e questo è già un risultato: per un progetto di edizione, il costo delle chiamate raramente è il vincolo. Il vincolo è il tempo dell'editore che valida.

### La cache vuole l'identità byte per byte

Qui la lezione 11.1 torna utile, insieme alla 8.2, che vi ha spiegato il meccanismo. La cache funziona per **prefisso**: il fornitore riconosce che l'inizio della vostra richiesta è identico, carattere per carattere, a uno già visto di recente. Se cambiate anche uno spazio nel Prompt B, come nel passo 2 del laboratorio precedente, la cache non si riconosce più e pagate tutto da capo.

Ne seguono tre regole pratiche.

1. **Prima ciò che non cambia, poi ciò che cambia.** Prompt, poi profilo, poi la carta. Se metteste la carta prima del prompt, il prefisso cambierebbe a ogni unità.
2. **Niente elementi variabili nella parte fissa.** Una data o un numero d'unità scritti dentro il testo di sistema rompono la cache a ogni chiamata.
3. **Sotto una certa lunghezza la cache non scatta.** La documentazione dei fornitori indica una lunghezza minima, che dipende dal modello. Il vostro Prompt B è comunque ben sopra.

C'è un effetto collaterale interessante. La cache premia l'identità dello strumento, cioè esattamente ciò che il vostro protocollo chiede per ragioni di metodo. Il PARAMETRI vuole il prompt «identico a ogni esecuzione» perché sia la variabile controllata; il fornitore ve lo fa pagare meno per la stessa ragione tecnica.

### L'API non vi rende deterministici

Il protocollo prevede, al capitolo sul controllo del non-determinismo, una «decodifica a bassa/nulla temperatura» dove l'interfaccia o l'API lo consente. Per anni l'API è stata la strada per impostare la temperatura a zero. Oggi non è più vero per tutti i modelli: la documentazione di Anthropic indica che sui modelli Claude più recenti i parametri di campionamento come la temperatura non sono più accettati, e che il controllo passa per un parametro di «sforzo» (*effort*) che regola quanto il modello ragiona, non quanto è casuale.

La conseguenza per voi è netta: anche via API, il loop K e la misura della variabilità restano necessari. E c'è un'ulteriore conferma di ciò che il lotto 1 ha mostrato: due passate identiche non garantiscono la correttezza. Il determinismo, se anche ci fosse, renderebbe l'errore stabile, non lo eliminerebbe.

### Nel vostro lavoro: dove spendere le passate

Ora potete leggere il PARAMETRI con l'occhio di chi paga. Il lotto 1 ha mostrato che «due passate dello stesso modello che coincidono valgono come una sola osservazione» e che «quel che conta è l'indipendenza dei bias fra le fonti, non il numero delle ripetizioni». Tradotto in token: una seconda passata dello stesso modello costa quanto la prima e, quando coincide, non aggiunge informazione. Una passata di una fonte con un bias diverso costa lo stesso e ne aggiunge molta.

Quindi, a parità di spesa, conviene diversificare le fonti più che moltiplicare le ripetizioni. È lo stesso argomento metodologico del PARAMETRI, ma ora ha anche una ragione di bilancio. E vi suggerisce come registrare i dati: se ogni chiamata salva i suoi conteggi di token, il foglio COPERTURA del log può avere accanto alle parole anche i token e il costo per unità, cioè il costo per intervento editoriale evitato.

### Verifica

<details><summary>Se spostate la diplomatica prima del Prompt B nella richiesta, che cosa succede alla cache?</summary>

Smette di funzionare, perché il prefisso cambia a ogni unità: la cache riconosce solo un inizio identico. La parte fissa va messa per prima.
</details>

<details><summary>Perché l'API non risolve il problema del non-determinismo?</summary>

Perché sui modelli recenti di alcuni fornitori la temperatura non è più impostabile, e perché anche un'esecuzione deterministica ripeterebbe stabilmente gli stessi errori: la variabilità va misurata con il loop, e la correttezza verificata dall'editore.
</details>

<details><summary>A parità di budget, conviene una quinta passata di Claude o una passata di un terzo fornitore?</summary>

In genere la seconda: il lotto 1 ha mostrato che passate coincidenti dello stesso modello valgono come una sola osservazione, mentre una fonte con un bias diverso aggiunge informazione. Il costo in token è dello stesso ordine.
</details>

## Livello 3 · Esperto

### La formula del costo

Per una chiamata, con prezzi espressi per milione di token:

C = [ T_in · p_in + T_cw · p_in · g + T_cr · p_in · f + (T_out + T_rag) · p_out ] / 10⁶

dove T_in sono i token in ingresso non in cache, T_cw quelli scritti in cache per la prima volta, T_cr quelli letti dalla cache, T_out i token di uscita visibili, T_rag quelli di ragionamento, f il fattore di sconto della lettura dalla cache (una piccola frazione) e g il fattore della scrittura in cache (alcuni fornitori la fanno pagare un po' più dell'ingresso normale). Per un'elaborazione differita si moltiplica tutto per il fattore di sconto, in genere 0,5. Nel laboratorio, per semplicità, si ignora g.

Notate che T_rag non è sotto il vostro controllo diretto: dipende dal compito e, sui modelli che lo prevedono, dal livello di sforzo. È la ragione per cui nei preventivi conviene misurarlo su qualche unità reale invece di stimarlo.

### Lo stesso testo, conti diversi

Il numero di token di un testo non è una proprietà del testo: è una proprietà del **testo più il tokenizzatore**. Due conseguenze.

La prima riguarda le lingue. I tokenizzatori sono costruiti su corpora in cui l'inglese domina, e una frase in un'altra lingua richiede in genere più token della sua traduzione inglese. Due studi del 2023 lo hanno misurato su molte lingue: Petrov e altri, *Language Model Tokenizers Introduce Unfairness Between Languages*, e Ahia e altri, *Do All Languages Cost the Same?*. L'italiano sta fra le lingue relativamente favorite, ma un italiano del Cinquecento con grafie come `exortattioni` o `hauea` è più lontano dai dati del tokenizzatore, e si spezza in più pezzi. L'ipotesi di 3,5 caratteri per token del laboratorio è grossolana proprio per questo.

La seconda riguarda le versioni. Il tokenizzatore può cambiare fra un modello e l'altro dello stesso fornitore. La documentazione di Anthropic, per esempio, indica che il tokenizzatore introdotto con Opus 4.7 produce, per lo stesso testo, da circa 1 a circa 1,35 volte i token del precedente. Un cambio di modello può quindi cambiare il costo di una pagina anche a prezzi invariati. Il modo corretto di contare non è la stima ma l'endpoint di conteggio che i fornitori mettono a disposizione, chiamato con il modello che userete.

### Limiti di frequenza e conservazione dei dati

Due aspetti che non si vedono nel prezzo. Il primo: le API hanno **limiti di frequenza** (*rate limits*), cioè un numero massimo di richieste e di token al minuto, che crescono con l'uso del conto. Per un lotto di 45 passate non sono un problema; per un corpus di 120 manoscritti, come quello cui il PARAMETRI allude, lo diventano, e l'elaborazione differita è anche un modo di aggirarli.

Il secondo: i **dati inviati** restano per un certo tempo presso il fornitore, secondo condizioni che variano per tipo di conto e di servizio; alcuni fornitori offrono a clienti istituzionali accordi di conservazione nulla. Per A 31, testo seicentesco senza dati personali, la questione è minore. Per un carteggio novecentesco con persone ancora in vita diventa centrale, ed è uno dei motivi per eseguire il modello in proprio: il tema della lezione 11.3.

### Letture del livello 3

- Petrov e altri, *Language Model Tokenizers Introduce Unfairness Between Languages*, 2023.
- Ahia e altri, *Do All Languages Cost the Same? Tokenization in the Era of Commercial Language Models*, 2023.
- La documentazione di Anthropic sulle pagine *Prompt caching*, *Batch processing* e *Token counting*; le pagine corrispondenti di OpenAI e di Google per il confronto.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Il listino prezzi pubblico di un fornitore che usate (Anthropic, OpenAI o Google) | 20 min | prezzo in ingresso, in uscita, lettura dalla cache, elaborazione differita | qual è il rapporto fra uscita e ingresso? e lo sconto della cache? |
| 2 | La documentazione di Anthropic sul *prompt caching* | 40 min | dove si mette il punto di cache, durata, lunghezza minima | il vostro Prompt B supera la lunghezza minima per il modello che usate? |
| 3 | [Il tokenizzatore dimostrativo di OpenAI](https://platform.openai.com/tokenizer) | 20 min | come si spezzano `perficione`, `exortattioni`, `Colleggio` | quante volte più token produce una riga della diplomatica rispetto alla sua interpretativa? |
| 4 | Petrov e altri, 2023, introduzione e figure principali | 45 min | il confronto fra lingue | dove si colloca l'italiano? |
| 5 | Nel repository: [Protocollo v1.2](REPO:protocollo/Protocollo_v1.2.md), *Controllo del non-determinismo* | 15 min | la frase sulla decodifica deterministica | come la riformulereste sapendo che alcune API non accettano più la temperatura? |

## Percorsi trasversali che passano da qui

- **L'AI in un progetto di ricerca** (moduli 11 → 12 → 13): il costo, la conservazione dei dati e i limiti di frequenza sono vincoli di governo di un progetto, da mettere nel piano di lavoro e nel piano di gestione dei dati.
- **Costruire un agente per la trascrizione** (moduli 7 → 8 → 9 → 11): un agente è un programma che chiama un'API in ciclo; qui si vede che cosa ogni chiamata costa e che cosa conviene registrare.

## Laboratorio 11.2 · Il preventivo del lotto 2

**Che cosa vi serve**: Python 3 e la copia del repository. Facoltativo: una chiave API di un fornitore. **Tempo**: un'ora.

### Passo 1. Eseguite il preventivo

Salvate il programma come `costi.py` ed eseguitelo dalla cartella del repository:
`python3 costi.py prompts/prompt-A-diplomatica.md prompts/prompt-B-interpretativa.md profili/BCP-2-Qq-A-31.md data/trascrizioni/A31_diplomatica.md`

```python
# Quanto costa il lotto 2 via API? Stima con prezzi IPOTETICI, da sostituire con il listino vero.
import json, sys

CARATTERI_PER_TOKEN = 3.5      # ipotesi grossolana per l'italiano; contate con lo strumento del fornitore
PREZZO_IN, PREZZO_OUT = 3.0, 15.0   # unità di costo per milione di token (ipotetiche)
FATTORE_CACHE = 0.1            # una lettura dalla cache costa un decimo (ipotesi)
TOKEN_IMMAGINE = 1500          # token per facciata fotografata (ipotesi: dipende dalla risoluzione)
TOKEN_RAGIONAMENTO = 2000      # token di "pensiero" per passata, fatturati come uscita (ipotesi)

def token(percorso):
    return len(open(percorso, encoding="utf-8").read()) / CARATTERI_PER_TOKEN

prompt_a, prompt_b, profilo, diplo = (token(p) for p in sys.argv[1:5])
unita_nel_file = 6
diplo_unita = diplo / unita_nel_file          # una diplomatica di unità, in token

# 1. la forma di una richiesta: si costruisce, non si spedisce
richiesta = {"model": "nome-del-modello", "max_tokens": 16000,
             "system": "<Prompt B v2.3, testo integrale>",
             "messages": [{"role": "user", "content": "<profilo> <diplomatica cc. 5v-6r>"}]}
print(json.dumps(richiesta, ensure_ascii=False, indent=1))

def passata(ingresso_fisso, ingresso_variabile, uscita, cache=False):
    fisso = ingresso_fisso * (FATTORE_CACHE if cache else 1)
    return ((fisso + ingresso_variabile) * PREZZO_IN + (uscita + TOKEN_RAGIONAMENTO) * PREZZO_OUT) / 1e6

# 2. una passata per livello
pa = passata(prompt_a + profilo, 2 * TOKEN_IMMAGINE, diplo_unita)
pb = passata(prompt_b + profilo, diplo_unita, diplo_unita * 1.2)
print(f"\ntoken stimati: Prompt A {prompt_a:.0f} · Prompt B {prompt_b:.0f} · profilo {profilo:.0f} · diplomatica di un'unità {diplo_unita:.0f}")
print(f"una passata A: {pa:.4f}   una passata B: {pb:.4f}")

# 3. il lotto 2: 5 unità, 5 passate al livello A, 4 al livello B
lotto = 5 * (5 * pa + 4 * pb)
print(f"lotto 2 senza cache: {lotto:.3f}")

# 4. con la parte fissa in cache (prompt e profilo identici byte per byte)
pa_c = passata(prompt_a + profilo, 2 * TOKEN_IMMAGINE, diplo_unita, cache=True)
pb_c = passata(prompt_b + profilo, diplo_unita, diplo_unita * 1.2, cache=True)
lotto_c = 5 * (5 * pa_c + 4 * pb_c)
print(f"lotto 2 con cache:   {lotto_c:.3f}  ({100 * (1 - lotto_c / lotto):.0f}% in meno)")

# 5. dove vanno i soldi in una passata B senza cache
quota_in = (prompt_b + profilo + diplo_unita) * PREZZO_IN / 1e6
quota_out = (diplo_unita * 1.2) * PREZZO_OUT / 1e6
quota_pens = TOKEN_RAGIONAMENTO * PREZZO_OUT / 1e6
for nome, q in [("ingresso", quota_in), ("uscita visibile", quota_out), ("ragionamento", quota_pens)]:
    print(f"  {nome:<16} {100 * q / pb:5.1f}%")
```

Uscita ottenuta sulla versione corrente del repository:

```
{
 "model": "nome-del-modello",
 "max_tokens": 16000,
 "system": "<Prompt B v2.3, testo integrale>",
 "messages": [
  {
   "role": "user",
   "content": "<profilo> <diplomatica cc. 5v-6r>"
  }
 ]
}

token stimati: Prompt A 2714 · Prompt B 6437 · profilo 3351 · diplomatica di un'unità 378
una passata A: 0.0629   una passata B: 0.0673
lotto 2 senza cache: 2.918
lotto 2 con cache:   1.980  (32% in meno)
  ingresso          45.3%
  uscita visibile   10.1%
  ragionamento      44.6%
```

Domanda: la «diplomatica di un'unità» è stimata dividendo per 6 l'intero file `A31_diplomatica.md`. Perché questa stima è un po' alta?

<details><summary>Risposta</summary>

Perché il file contiene, oltre al testo delle sei unità, l'intestazione, l'indice e il riquadro delle convenzioni: caratteri che non sono testo di carta. È una sovrastima voluta per semplicità; in un preventivo vero si misura la diplomatica di ciascuna unità.
</details>

### Passo 2. Togliete il ragionamento

Cambiate la riga `TOKEN_RAGIONAMENTO = 2000` in `TOKEN_RAGIONAMENTO = 0` ed eseguite di nuovo. Le ultime righe devono diventare:

```
una passata A: 0.0329   una passata B: 0.0373
lotto 2 senza cache: 1.568
lotto 2 con cache:   0.630  (60% in meno)
  ingresso          81.8%
  uscita visibile   18.2%
  ragionamento       0.0%
```

Domanda: perché, senza ragionamento, la cache fa risparmiare il 60% invece del 32%?

<details><summary>Risposta</summary>

Perché la cache agisce solo sull'ingresso. Senza ragionamento l'ingresso è più dell'80% del costo, e scontarne la parte fissa pesa molto di più sul totale. Con il ragionamento, quasi metà della spesa sta in token di uscita che nessuna cache tocca.
</details>

Rimettete `TOKEN_RAGIONAMENTO = 2000` prima di continuare.

### Passo 3. Cambiate l'ipotesi sui token

Cambiate `CARATTERI_PER_TOKEN = 3.5` in `CARATTERI_PER_TOKEN = 3.0`, cioè supponete che il tokenizzatore spezzi di più il vostro italiano. Le righe del preventivo diventano:

```
token stimati: Prompt A 3166 · Prompt B 7510 · profilo 3910 · diplomatica di un'unità 441
una passata A: 0.0668   una passata B: 0.0735
lotto 2 senza cache: 3.141
lotto 2 con cache:   2.047  (35% in meno)
```

Domanda: i token sono aumentati di circa il 17%, il costo del lotto senza cache solo dell'8%. Perché?

<details><summary>Risposta</summary>

Perché una parte del costo non dipende dall'ipotesi: i token delle immagini (fissati a 1.500 per facciata) e i token di ragionamento (fissati a 2.000) non cambiano. Solo la parte calcolata dai caratteri cresce. È un buon esempio di analisi di sensibilità: si cambia un'ipotesi alla volta e si guarda quanto si muove il risultato.
</details>

Rimettete `3.5`.

### Passo 4. Aggiungete l'elaborazione differita

In fondo al programma aggiungete:

```python
print(f"lotto 2 con cache e batch: {lotto_c * 0.5:.3f}")
```

Deve stampare `lotto 2 con cache e batch: 0.990`. Domanda: per quali passate del vostro protocollo l'elaborazione differita è accettabile, e per quali no?

<details><summary>Risposta</summary>

È accettabile per le passate cieche, che non dipendono l'una dall'altra e possono attendere ore. È meno adatta alla sessione primaria a contesto esteso, che è una conversazione in cui le unità si accumulano, e a ogni lavoro in cui l'editore deve reagire subito a un risultato. Verificate anche, sulla documentazione del fornitore, se cache ed elaborazione differita si combinano davvero: qui lo abbiamo supposto.
</details>

### Passo 5 (facoltativo). Contate i token veri

Se avete una chiave API, usate l'endpoint di conteggio dei token del vostro fornitore (per Anthropic, *count tokens*, descritto nella documentazione *Token counting*) sul solo Prompt B, con il nome esatto del modello che usereste. Confrontate il numero con la stima del programma (6.437 token).

<details><summary>Che cosa osservare</summary>

La differenza fra il conteggio vero e la stima vi dice quanto l'ipotesi dei 3,5 caratteri per token sia lontana dal tokenizzatore di quel modello. Sostituite l'ipotesi con il rapporto misurato (caratteri del file divisi per token contati) e rieseguite il preventivo. Se ripetete il conteggio con un altro modello dello stesso fornitore, potreste ottenere un numero diverso: è il tokenizzatore che cambia, come al livello 3.
</details>
