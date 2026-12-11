# Specifica del corso v3 (videolezioni scritte a livelli)

Il destinatario (Luciano, filologo e DH) ha APPROVATO il formato della lezione campione:
/tmp/claude-0/s/193255647422/scratchpad/campione/moduli/04-2-attenzione.md
LEGGILA PER INTERO PRIMA DI SCRIVERE: è il modello vincolante per tono, struttura, profondità e lunghezza.

Materiale di partenza per il tuo modulo: la versione precedente in
/tmp/claude-0/s/193255647422/scratchpad/corso2/moduli/NN-*.md (contenuti già verificati, codice già eseguito in corso2/code e corso2/codice). La v2 era giudicata "appunti": tu devi trasformarla in lezioni vere, più lente, più spiegate, più esempi, e AMPLIARLA.
Repository del protocollo (SOLA LETTURA, non modificare, non fare git commit/push in nessun repo): /home/user/AI-assisted-transcription-protocol

## Scrivi

Per il tuo modulo, 5 o 6 lezioni, una per file, in /tmp/claude-0/s/193255647422/scratchpad/corso3/moduli/
Nome file: MM-L-slug.md (es. 04-1-il-problema.md, 04-2-attenzione.md). MM a due cifre, L = numero lezione.
Ogni lezione ha UN SOLO concetto centrale e una progressione: le lezioni del modulo si leggono in fila e si richiamano.

## Struttura obbligatoria di ogni lezione (come il campione)

```
# Lezione M.L · Titolo

**Parte**: Modulo M · Titolo del modulo · lezione L di N
**Durata**: livello 1, X minuti · livello 2, X minuti · livello 3, X · laboratorio, X
**Percorsi**: P1, P3        (codici dalla lista sotto; 1-3 per lezione)

## Dove eravamo rimasti
## Livello 1 · Essenziale
   ### sottosezioni... (tono parlato da aula, "voi", domande retoriche, analogie, un passo alla volta; parte da un esempio concreto, se possibile da A 31)
   ### Verifica   (3 <details><summary>domanda</summary>\n\nrisposta\n</details>)
   ### Riepilogo in cinque righe
## Livello 2 · Approfondito
   ### ... (riprende lo stesso concetto con numeri, casi, sfumature; "Nel vostro lavoro" su A 31)
   ### Verifica
## Livello 3 · Esperto
   ### ... (formule in testo/Unicode, niente LaTeX; dettagli tecnici; risultati di ricerca)
   ### Letture del livello 3
## Percorso di studio guidato
   tabella | | risorsa | tempo | che cosa cercare | domanda a cui rispondere |  (4-6 righe, risorse REALI)
## Percorsi trasversali che passano da qui
   elenco: **Nome percorso** (moduli ...): perché questa lezione ci sta.
## Laboratorio M.L · titolo
   **Che cosa vi serve** ... **Tempo** ...
   ### Passo 1 ... (4-6 passi; codice Python completo solo libreria standard, oppure attività guidata con strumenti reali: API, Claude Code, Transkribus, xmllint, un modello in chat)
   Ogni passo con risultato atteso e domanda con <details><summary>Risposta</summary>.
```

Lunghezza: 2.800-4.000 parole per lezione (come il campione). Livello 1 ~1.300, livello 2 ~900, livello 3 ~600, resto percorsi e laboratorio.

## Percorsi trasversali (usa SOLO questi codici e nomi)

- P1 Capire perché il modello regolarizza e allucina
- P2 Dal manoscritto al modello (token, vettori, generazione, visione)
- P3 Costruire un agente per la trascrizione
- P4 Misurare e fidarsi (valutazione)
- P5 La matematica minima (prodotto scalare, softmax, gradiente, probabilità)
- P6 L'AI in un progetto di ricerca (ecosistema, costi, etica, governance)

## Programma dei moduli (titoli fissi)

Parte I — Dentro un LLM: 01 Imparare dai dati · 02 Reti neurali e retropropagazione · 03 Rappresentare il linguaggio · 04 Il transformer · 05 Addestrare un LLM · 06 Generare e vedere
Parte II — Agenti: 07 Dal modello all'agente · 08 Contesto e memoria · 09 Architetture e protocolli · 10 Valutare modelli e agenti
Parte III — Ecosistema e pratica: 11 L'ecosistema · 12 Limiti, rischi e governance
(13 Progetto finale: lo gestisce il coordinatore, non scriverlo.)

La "Parte" nel campo **Parte** non va ripetuta: scrivi "Modulo M · Titolo del modulo · lezione L di N".

## Regole

- Ogni programma Python: eseguilo (python3 -I) e riporta l'output REALE; ogni passo di laboratorio che modifica il codice va eseguito davvero e il risultato atteso deve essere quello ottenuto.
- Precisione: niente cifre, date, versioni inventate. Se incerto, "in genere", "nei modelli descritti pubblicamente", o ometti. Su A 31 solo fatti letti nei file; esempi costruiti dichiarati come tali.
- Link al repo nella forma [testo](REPO:percorso). Link esterni solo se sicuri.
- Niente LaTeX. Niente trattini lunghi per incisi. Italiano chiaro, termini tecnici spiegati alla prima occorrenza con l'inglese fra parentesi.
- Il caso del push non autorizzato su un repo dell'utente NON va citato (l'utente non lo vuole come esempio).
- Al termine rispondi solo con: elenco file e parole, dubbi fattuali.
