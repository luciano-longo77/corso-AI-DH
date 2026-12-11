# Progetto finale · Una pipeline per l'unità cc. 5v-6r

**Parte**: Progetto finale
**Durata**: 3-4 settimane, circa 20 ore
**Percorsi**: P3, P4

> **Il compito.** Costruire e valutare una piccola pipeline che porti un'unità nuova di A 31, le cc. 5v-6r, dalle bozze dei modelli a un log e a un file TEI controllati, usando ciò che hai imparato su modelli, agenti, valutazione ed ecosistema. Facoltativo: un piccolo sistema di consultazione della *Nota al testo* basato sul recupero.

È insieme un esercizio e lavoro vero: le cc. 5v-6r sono l'unità che segue il tratto validato della nuova applicazione. Il progetto chiude anche un punto aperto del TEI: il richiamo `Madre` a fine c. 5r, che non si può classificare finché la c. 5v non è trascritta.

## Regole del progetto

- **Lavora in una cartella o in un repository separato** da quello del protocollo. Gli esiti validati entrano nel repository del protocollo solo per tua scelta, a mano o con un'azione che approvi esplicitamente.
- **Ogni passo verso l'esterno è tuo.** Se usi un agente, dagli permessi di sola lettura sulle fonti e di scrittura solo nella cartella di lavoro; niente commit, push o invii senza la tua conferma (modulo 9).
- **Dichiara prima, misura dopo.** Modelli, versioni, prompt, K, temperatura, criteri di decisione si scrivono prima di eseguire (modulo 10).

## Architettura richiesta

Un **workflow**, non un agente autonomo: i passi sono fissati da te. Schema minimo:

```
immagine dell'unità
   │
   ├─► passata A, modello 1, K volte (contesti indipendenti)
   ├─► passata A, modello 2, K volte
   │
   ▼
allineamento riga per riga con la tua ground truth parziale
   │
   ▼
tabella delle righe: unanime sì/no, passate corrette, tipo di divergenza
   │
   ▼
VALIDAZIONE UMANA sull'originale  ──►  diplomatica validata
   │
   ├─► passata B, modello 1 e 2, K volte (Prompt B v2.3)
   ▼
confronto delle passate B; classificazione dei punti in cui la norma tace, si contraddice o è sotto-specificata
   │
   ▼
VALIDAZIONE UMANA  ──►  interpretativa validata
   │
   ▼
CSV per il foglio LOG_ERRORI (colonne del data dictionary; campi editoriali vuoti)
   │
   ▼
TEI esteso + controlli automatici (buona formazione, regole di progetto)
```

I due passaggi in maiuscolo non si automatizzano.

## Le consegne

### 1. Dichiarazione d'ambiente

Un file con: modelli e versioni esatte (o file dei pesi, se locali, con quantizzazione), versioni dei prompt (verifica che i documenti del repository concordino fra loro), K, modalità delle passate, temperatura o motivo per cui non è impostabile, date. Se usi un'API, registra automaticamente richiesta e risposta di ogni chiamata.

### 2. Ground truth parziale

Almeno 15 righe dell'unità trascritte da te sull'originale **prima** di vedere le passate. Scegli righe di difficoltà diversa: almeno un confine di carta, un'abbreviazione, un nome proprio.

### 3. Passate e allineamento

Le passate A di due modelli (meglio se di famiglie diverse, per avere errori più indipendenti), K ≥ 2 ciascuno. Uno script che allinea le righe con la ground truth e produce la tabella delle righe. Puoi partire dallo strumento `cer.py` del corso o scriverlo con un agente, ma leggi il codice prima di usarlo.

### 4. Misura con incertezza

Per ogni passata: CER sulle righe di ground truth, righe divergenti fra le passate dello stesso modello, scostamenti dall'esito validato. Riporta un intervallo di confidenza (bootstrap, modulo 10) e confronta con le unità 5 e 6 delle note editoriali. Rispondi: le differenze fra modelli sono fuori dal rumore?

### 5. Livello B e diagnosi del prompt

Passate B dalla diplomatica validata. Per ogni divergenza fra passate indica se cade dove il Prompt B tace, si contraddice o è sotto-specificato. Se trovi un difetto nuovo, scrivi la correzione proposta e la norma emergente, senza applicarla al repository.

### 6. Log e TEI

Il CSV per `LOG_ERRORI` con i campi compilabili automaticamente; i campi `CORREZIONE_UMANA`, `DECISIONE_EDITORIALE`, `ESITO` compilati da te. L'estensione dei due file TEI alle cc. 5v-6r, con `revisionDesc` aggiornata e la classificazione del richiamo `Madre`. Uno script che verifichi: buona formazione; ogni `fw type="catch"` seguito da un `pb`; nessun `supplied` o `reg` nel livello A; ogni `expan` con almeno un `ex`.

### 7. Valutazione della pipeline

Valuta la pipeline come si valuta un agente (modulo 10): **esito** (i file prodotti sono corretti?) e **traiettoria** (quante chiamate, quanti token, quanto tempo tuo, quali passi hanno richiesto correzioni). Confronta con il tempo che avresti impiegato senza AI su una parte dell'unità (garanzia V4).

### 8. Sintesi

Due pagine, come un paragrafo dell'articolo sul protocollo: che cosa ha fatto la macchina, che cosa hai deciso tu, che cosa mostra l'unità 7 che le unità precedenti non mostravano, quali risultati **non** si possono generalizzare e perché (dimensione del campione, cambio di modello, specificità della mano).

## Estensione facoltativa: consultare la norma

Costruisci un piccolo sistema di domande e risposte sulla *Nota al testo* e sul registro delle decisioni:

1. chunking per sezione (`###`) invece che per lunghezza fissa;
2. recupero ibrido: TF-IDF come in `mini_rag.py` più, se vuoi, embedding di un modello;
3. generazione con istruzione di rispondere **solo** dai brani e di citare la sezione;
4. una valutazione su 20 domande scritte da te con la risposta attesa e la sezione corretta: misura quante volte il brano giusto è fra i primi due recuperati, e quante volte la risposta è corretta e citata.

Domanda di controllo: il sistema riporta correttamente la regola su `perficione`? La risposta dipende da quale versione della norma è indicizzata, ed è un buon test della coerenza fra *Nota* e prompt.

## Griglia di autovalutazione

| criterio | sufficiente | buono | ottimo |
|---|---|---|---|
| dichiarazione | modelli e prompt indicati | anche versioni, date, K, parametri, registrazione automatica | coerente con tutti i documenti del progetto |
| ground truth | presente | fatta prima delle passate, righe scelte per difficoltà | rivista in cieco da un secondo lettore (V2), con kappa |
| architettura | i passi funzionano | i passaggi umani sono espliciti e non aggirabili | permessi minimi documentati per ogni componente |
| misura | CER calcolato | confronto con unità 5 e 6 | intervalli di confidenza e discussione del rumore |
| livello B | validato | divergenze classificate per tipo di difetto della norma | correzione del prompt proposta e motivata |
| log e TEI | prodotti | controlli automatici eseguiti | richiamo `Madre` classificato e `editorialDecl` aggiornata |
| valutazione della pipeline | esito verificato | anche traiettoria e costi | confronto con la baseline senza AI |
| sintesi | descrive | spiega con dati | individua un risultato nuovo e ne delimita la portata |
