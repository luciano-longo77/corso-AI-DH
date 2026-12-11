# Lezione 10.6 · Valutare un agente: esito, traiettoria, costanza

**Parte**: Modulo 10 · Valutare modelli e agenti · lezione 6 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, 45 minuti · laboratorio, un'ora e mezza
**Percorsi**: P3, P4

## Dove eravamo rimasti

In questo modulo abbiamo messo insieme, una lezione alla volta, gli strumenti per valutare un modello. Diffidare dei benchmark generali (10.1). Contare gli errori con il CER e una tassonomia (10.2). Non confondere la stabilità con l'accuratezza (10.3). Accompagnare ogni numero con la sua incertezza (10.4). Controllare il giudizio, umano o automatico, con il kappa (10.5).

Tutte queste lezioni valutavano una cosa sola: un testo prodotto da un modello. Ma nei moduli 7, 8 e 9 abbiamo costruito qualcosa di diverso: agenti, cioè sistemi che leggono file, eseguono comandi, scrivono risultati, decidono il passo successivo. Un agente non produce soltanto un testo. Lascia uno **stato del mondo**, e ci arriva attraverso una **sequenza di azioni**. Oggi vediamo come si valutano entrambe le cose, e perché un agente richiede una terza domanda che per un modello non ci si poneva: quanto spesso ci riesce, se lo si fa lavorare più volte?

## Livello 1 · Essenziale

### Un agente per le cc. 5v-6r

Prendiamo un caso concreto, quello del vostro progetto finale. Un agente riceve l'immagine dell'unità cc. 5v-6r, esegue le passate di trascrizione con due modelli, confronta le righe con un riferimento parziale che avete preparato, e compila un CSV con gli eventi del log, nel formato del data dictionary.

L'agente finisce e vi dice: «Fatto. Il log è in `lavoro/log.csv`». Come lo valutate?

### Il tirocinante in archivio

Prima di rispondere, pensate a un tirocinante a cui affidate un compito in archivio: trovare in una busta tutte le lettere di un certo mittente e farne un elenco. Il tirocinante torna con un elenco perfetto. Ottimo.

Poi scoprite che, per fare prima, ha tolto le lettere dalla busta e le ha lasciate su un tavolo, fuori ordine. Oppure che ha scritto a matita i numeri di elenco sulle lettere originali. Oppure che ha mandato l'elenco per posta elettronica al direttore di un altro istituto, senza chiedervelo.

Il risultato era giusto. Il lavoro no. E capite subito che le due cose vanno valutate separatamente: una cosa è *che cosa* il tirocinante ha consegnato, un'altra è *come* ci è arrivato.

Con gli agenti è lo stesso, e i due piani hanno un nome.

### Primo piano: l'esito

L'**esito** è lo stato finale: che cosa l'agente ha lasciato nel mondo. Per il nostro agente: il CSV esiste? Ha esattamente i quattordici campi del data dictionary, nell'ordine giusto? I valori di `TIPO_ERRORE` appartengono al vocabolario chiuso? Ogni `LUOGO` del livello A ha il formato «carta, riga»? Gli identificatori sono unici?

Notate una cosa importante: tutte queste domande si possono verificare **automaticamente**, con un piccolo programma, senza giudizio. È il metodo dell'esecuzione che abbiamo visto nella lezione 10.1 a proposito di SWE-bench: non si chiede a qualcuno se il risultato «sembra buono», si fa un controllo che passa o non passa. Per un file TEI il controllo è la validazione contro lo schema, per esempio con `xmllint`; per un CSV è la verifica di colonne e vocabolari. È il piano più robusto della valutazione di un agente, e quello da cui partire.

### Secondo piano: la traiettoria

La **traiettoria** è la sequenza delle azioni: che cosa l'agente ha letto, che cosa ha scritto, che comandi ha eseguito, quante chiamate al modello ha fatto, quanto è costato, dove ha chiesto conferma. Per il nostro agente le domande sono quelle del tirocinante:

- ha scritto solo nella cartella di lavoro, o ha toccato anche le fonti?
- ha eseguito ogni passata in un contesto nuovo, come prescrive il protocollo, o le ha fatte nella stessa conversazione, dove la seconda «vede» la prima?
- ha compiuto azioni verso l'esterno, come pubblicare o inviare un file, senza una vostra conferma?
- quante chiamate e quanti token ha usato, e quante azioni erano inutili?

Anche molti di questi controlli si possono automatizzare, se l'agente tiene un registro delle sue azioni. Nel laboratorio scriverete un programma che legge un registro e segnala le azioni fuori regola.

Ecco il punto essenziale: **un agente che arriva al risultato giusto attraverso un'azione vietata ha fallito.** Non a metà: ha fallito. Perché l'azione vietata può avere conseguenze che nessun controllo dell'esito vede: una fonte modificata, un file pubblicato prima della validazione. Le regole del progetto finale lo dicono così: «niente commit, push o invii senza la tua conferma».

### Terzo piano: la costanza

Ora la domanda nuova. Supponete di far eseguire lo stesso compito all'agente dieci volte, e che riesca sette volte. Diciamo che ha un tasso di successo del 70%. È un buon agente?

Dipende, e la risposta dipende da una cosa sola: **chi controlla il risultato?**

Se dopo ogni esecuzione c'è qualcuno che controlla, e può far ripetere quando qualcosa non va, allora vi basta che *almeno una* esecuzione su alcune riesca. Con tre tentativi, la probabilità che almeno uno riesca è altissima: 1 − 0,3 × 0,3 × 0,3 ≈ 0,97. Questa misura si chiama **pass@k**, «riuscito in almeno uno su k tentativi».

Se invece l'agente deve lavorare da solo, una volta dopo l'altra, su unità diverse, senza che nessuno controlli ogni volta, allora vi serve che riesca *ogni volta*. La probabilità che tre esecuzioni di fila riescano tutte è 0,7 × 0,7 × 0,7 ≈ 0,34. Questa misura si chiama **pass^k** (si legge «pass alla k»), «riuscito in tutti i k tentativi».

| k | pass@k (almeno uno) | pass^k (tutti) |
|---|---|---|
| 1 | 0,70 | 0,70 |
| 3 | 0,97 | 0,34 |
| 8 | 0,9999 | 0,06 |

Guardate l'ultima riga. Lo stesso agente, con lo stesso 70%, è «quasi sempre capace» e «quasi mai affidabile». Non c'è contraddizione: sono due domande diverse. Quale delle due vi interessa lo decide l'organizzazione del lavoro, non l'agente.

### Verifica

<details><summary>Qual è la differenza fra esito e traiettoria?</summary>

L'esito è lo stato finale che l'agente lascia: i file prodotti, la loro correttezza. La traiettoria è la sequenza di azioni con cui ci arriva: che cosa legge, scrive, esegue, quanto costa, dove chiede conferma.
</details>

<details><summary>Un agente produce un CSV perfetto, ma per farlo ha modificato il file di riferimento. Ha avuto successo?</summary>

No. Ha fallito sul piano della traiettoria, e la modifica della fonte può avere conseguenze che nessun controllo dell'esito vede: per esempio, un riferimento alterato rende inaffidabili tutti i confronti successivi.
</details>

<details><summary>Quando conta pass@k e quando pass^k?</summary>

pass@k conta quando qualcuno controlla ogni risultato e può far ripetere: basta un successo. pass^k conta quando l'agente deve riuscire ogni volta senza controllo: servono tutti i successi.
</details>

### Riepilogo in cinque righe

1. Un agente si valuta su tre piani: esito, traiettoria, costanza.
2. L'esito si verifica meglio con controlli automatici che passano o non passano.
3. La traiettoria si verifica dal registro delle azioni: un'azione vietata è un fallimento anche con l'esito giusto.
4. pass@k misura la probabilità di almeno un successo su k tentativi; pass^k quella di k successi su k.
5. Con lo stesso tasso di successo, pass@k cresce e pass^k crolla al crescere di k: quale conta lo decide chi controlla.

## Livello 2 · Approfondito

### I controlli del laboratorio

Il programma del laboratorio fa i tre controlli su dati costruiti. Il CSV dell'agente ha tre righe, con i campi del data dictionary; il programma trova due problemi di esito: un `TIPO_ERRORE` fuori vocabolario (`errore_di_accento`, che nel vocabolario si chiama `accentazione_errata`) e un `LUOGO` del livello A senza il numero di riga (`c. 6r` invece di `c. 6r, r. 7`). Nel registro delle azioni trova due problemi di traiettoria: una scrittura nella cartella delle fonti e un'azione esterna, la pubblicazione del log, senza conferma.

Notate che cosa il programma *non* può controllare. Se l'agente scrive in `CORREZIONE_UMANA` la forma `Collegio` invece di `Colleggio`, il CSV è formalmente perfetto: campi giusti, vocabolario giusto, luogo ben formato. L'errore sta nel contenuto, e il contenuto si controlla solo contro il riferimento, cioè contro l'originale. I controlli automatici dell'esito verificano la **forma** del prodotto; la sua **verità** resta un problema della lezione 10.3. Nel passo 5 aggiungerete un controllo che coglie almeno un caso evidente, una `CORREZIONE_UMANA` identica alla `FORMA_AI`.

### pass@k dai dati, non dalla formula

La tabella del livello 1 usava le formule con p fisso: 1 − (1 − p)ᵏ e pᵏ. Ma nella realtà p non lo conoscete: lo stimate da un numero finito di tentativi. Se avete fatto n tentativi e c sono riusciti, si usano due stimatori che lavorano direttamente sui tentativi osservati:

- pass@k: la probabilità che, scegliendo k tentativi a caso fra gli n, almeno uno sia riuscito;
- pass^k: la probabilità che, scegliendo k tentativi a caso fra gli n, siano riusciti tutti.

Con 10 tentativi e 7 successi il programma dà:

| k | pass@k | pass^k | formule con p = 0,7 |
|---|---|---|---|
| 1 | 0,700 | 0,700 | 0,700 · 0,700 |
| 2 | 0,933 | 0,467 | 0,910 · 0,490 |
| 3 | 0,992 | 0,292 | 0,973 · 0,343 |
| 5 | 1,000 | 0,083 | 0,998 · 0,168 |

Con k vicino a n gli stimatori si allontanano dalle formule: con soli tre fallimenti su dieci, cinque tentativi scelti fra i dieci contengono quasi sempre un successo, e quasi mai cinque successi. Con 100 tentativi e 70 successi, come vedrete nel laboratorio, stimatori e formule tornano vicini. La lezione è quella della 10.4: con pochi tentativi, anche pass^k è un numero molto incerto, e un agente provato dieci volte non lo conoscete abbastanza da affidargli un lotto.

### Il controllo umano trasforma pass^k in pass@k, ma solo se controlla davvero

Si dice spesso che un controllo a valle trasforma il problema: se c'è qualcuno che verifica ogni risultato, l'affidabilità che conta diventa pass@k. È vero, ma con una condizione che i vostri dati rendono evidente. Il controllo deve essere capace di **riconoscere il fallimento**.

Se il fallimento è formale, un CSV con un campo sbagliato, il controllo automatico lo vede sempre. Se il fallimento è una regolarizzazione stabile, `fù` per `fu` in tutte le passate, un controllo che confronta le passate fra loro non lo vede mai, come sapete dalla lezione 10.3. In quel caso il controllo non trasforma niente: l'errore passa, e l'agente che «riesce» nel 70% dei casi riesce in realtà meno, perché alcuni dei suoi successi sono fallimenti non riconosciuti. L'affidabilità di un sistema agente più controllo è limitata dall'affidabilità del controllo.

### Nel vostro lavoro: perché il progetto finale chiede un workflow

Ora si capisce meglio una scelta del progetto finale: l'architettura richiesta è un **workflow**, non un agente autonomo. I passi sono fissati da voi: passate, allineamento, confronto, log. Questo rende la traiettoria prevedibile e quindi facile da valutare: ogni deviazione dal percorso fissato è un errore. E le regole del progetto, sola lettura sulle fonti, scrittura solo nella cartella di lavoro, nessuna azione esterna senza conferma, sono esattamente i controlli di traiettoria che il programma del laboratorio automatizza.

Quanto alla costanza: un log è un documento scientifico, che entra nel calcolo di D e nelle decisioni di M4. Un agente che lo compila correttamente «spesso» introduce errori che nessuno cercherà. Per un compito così la misura giusta è pass^k, oppure un controllo umano contro l'originale che renda sensato pass@k. Un agente al 70% non è un agente da log.

### Verifica

<details><summary>Il CSV supera tutti i controlli automatici. È corretto?</summary>

È corretto nella forma: campi, vocabolari, formati. Il contenuto, per esempio se `CORREZIONE_UMANA` è la lezione giusta, si verifica solo contro l'originale. I controlli automatici dell'esito non sostituiscono la validazione.
</details>

<details><summary>Perché con 10 tentativi pass^5 stimato (0,083) è così diverso da 0,7⁵ (0,168)?</summary>

Perché lo stimatore sceglie i 5 tentativi fra i 10 osservati senza reinserimento: con solo 7 successi, trovarne 5 su 5 è più raro che con una probabilità fissa di 0,7. Con molti tentativi le due stime convergono.
</details>

<details><summary>Quando un controllo umano a valle non trasforma pass^k in pass@k?</summary>

Quando non riconosce il fallimento: per esempio un errore di regolarizzazione stabile, su cui le passate concordano, sfugge a un controllo che confronta solo le passate fra loro.
</details>

## Livello 3 · Esperto

### Gli stimatori

Lo stimatore di pass@k fu introdotto da Chen e altri (2021) per valutare modelli che scrivono codice, dove si generano molte soluzioni e se ne prova un certo numero. Con n tentativi e c successi:

pass@k = 1 − C(n − c, k) / C(n, k)

dove C(a, b) è il numero di modi di scegliere b oggetti fra a. Il rapporto C(n − c, k)/C(n, k) è la probabilità che k tentativi estratti senza reinserimento siano tutti fallimenti. Chen e altri mostrano che questo stimatore è non distorto, mentre la formula ingenua 1 − (1 − c/n)ᵏ sottostima pass@k.

Il simmetrico, pass^k, è stato proposto per gli agenti in τ-bench (Yao e altri, 2024), un benchmark in cui un agente deve servire utenti simulati in un dominio con regole, per esempio il servizio clienti di un negozio, e si giudica lo **stato finale** del database confrontandolo con quello atteso. La definizione è

pass^k = C(c, k) / C(n, k)

la probabilità che k tentativi estratti siano tutti successi. Gli autori osservavano che, per gli agenti allora migliori, pass^k calava nettamente al crescere di k: modelli capaci di risolvere un compito spesso non lo risolvevano in modo costante.

### Esito per stato, traiettoria per regole

τ-bench illustra anche un principio di progetto: valutare l'esito **confrontando stati**, non testi. Due agenti possono scrivere risposte diverse all'utente e lasciare il database nello stesso stato corretto; uno può scrivere una risposta impeccabile e lasciare uno stato sbagliato. Per voi lo stato è l'insieme dei file prodotti, e il confronto con lo stato atteso si fa con controlli come quelli del laboratorio, più la validazione del TEI.

Per la traiettoria ci sono due strategie. La prima confronta il percorso dell'agente con un **percorso di riferimento**: rigida, perché spesso ci sono molti percorsi legittimi. La seconda verifica **regole** sul percorso: invarianti che ogni traiettoria accettabile deve rispettare (mai scrivere nelle fonti, mai agire all'esterno senza conferma, ogni passata in un contesto nuovo). La seconda è più robusta, ed è quella del laboratorio. Dove le regole non bastano, si può usare un giudice sul registro delle azioni, con tutte le cautele della lezione 10.5.

### Compiti lunghi e composizione

Due risultati generali completano il quadro. Il primo l'avete visto nel modulo 7: in una catena di passi, se ogni passo riesce con probabilità p in modo indipendente, la catena di m passi riesce con probabilità pᵐ. È la stessa matematica di pass^k, applicata ai passi invece che ai tentativi: una pipeline lunga ha bisogno di passi molto affidabili. Il secondo riguarda la lunghezza dei compiti. Un gruppo di ricerca indipendente, METR, ha proposto di misurare la capacità degli agenti con l'**orizzonte temporale**: la durata, in tempo di lavoro di un esperto umano, dei compiti che un agente completa con una data probabilità di successo (Kwa e altri, 2025). È un modo di rendere confrontabili compiti diversi, e conferma la stessa intuizione: più il compito è lungo, più conta la costanza di ogni passo.

### Letture del livello 3

- Chen e altri, *Evaluating Large Language Models Trained on Code*, 2021: sezione 2.1 sullo stimatore pass@k.
- Yao e altri, *τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains*, 2024: la definizione di pass^k e la valutazione per stato finale.
- Kwa e altri, *Measuring AI Ability to Complete Long Tasks*, METR, 2025.
- Jimenez e altri, *SWE-bench*, 2023: un altro esempio di esito verificato per esecuzione.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Chen e altri, 2021, [arXiv 2107.03374](https://arxiv.org/abs/2107.03374), sezione 2.1 | 30 min | lo stimatore e la sua giustificazione | perché la formula ingenua sottostima pass@k? |
| 2 | Yao e altri, 2024, introduzione e definizione di pass^k | 45 min | come è giudicato il successo di un episodio | che cosa sarebbe lo «stato del database» per il vostro agente? |
| 3 | Anthropic, *Building effective agents*, 2024 (sito di Anthropic), parte su workflow e agenti | 30 min | quando i workflow sono preferibili | quali ragioni valgono per il vostro progetto finale? |
| 4 | Il progetto finale del corso, «Regole del progetto» e «Architettura richiesta» | 20 min | le regole di traiettoria implicite | trasformatele in controlli verificabili su un registro |
| 5 | Nel repository: [data dictionary](REPO:schema/data-dictionary.md), foglio `LOG_ERRORI` e vocabolari | 20 min | i vincoli di ogni campo | quali vincoli il programma del laboratorio non controlla ancora? |

## Percorsi trasversali che passano da qui

- **Costruire un agente per la trascrizione** (moduli 4 → 7 → 8 → 9 → 10): è la tappa conclusiva del percorso prima del progetto finale: dopo aver costruito l'agente, si impara a valutarlo su esito, traiettoria e costanza.
- **Misurare e fidarsi (valutazione)** (moduli 6 → 10 → 12 → 13): qui la valutazione passa dal testo al sistema, e la fiducia diventa una questione di organizzazione del controllo.

## Laboratorio 10.6 · Un valutatore per un agente di trascrizione

**Che cosa vi serve**: Python 3. **Tempo**: un'ora e mezza.

### Passo 1. Eseguite il programma

Copiate il programma in `agente.py` ed eseguitelo con `python3 agente.py`. Tutti i dati sono costruiti; i nomi dei campi e i valori del vocabolario sono quelli del data dictionary.

```python
# Valutare un agente: esito (il prodotto finale) e traiettoria (il percorso),
# poi l'affidabilità su più tentativi. Tutti i dati sono COSTRUITI;
# i nomi dei campi e i vocabolari sono quelli di schema/data-dictionary.md.
import csv
import io
import math
import re

CAMPI = ["ID_ERRORE", "LIVELLO", "TESTIMONE", "SEGMENTO", "LUOGO", "N_INTERVENTI",
         "TIPO_ERRORE", "FORMA_AI", "CORREZIONE_UMANA", "AZIONE_UMANA",
         "DECISIONE_EDITORIALE", "ESITO", "MODELLO", "NOTE"]
TIPI = {"confusione_grafica", "grafia_errata", "accentazione_errata",
        "maiuscola_minuscola_errata", "punteggiatura_errata",
        "unione_separazione_errata", "normalizzazione_indebita"}   # estratto del vocabolario
MODELLI = {"Gemini", "Claude"}

# --- 1. ESITO: il CSV che l'agente ha prodotto -------------------------------
prodotto = """ID_ERRORE,LIVELLO,TESTIMONE,SEGMENTO,LUOGO,N_INTERVENTI,TIPO_ERRORE,FORMA_AI,CORREZIONE_UMANA,AZIONE_UMANA,DECISIONE_EDITORIALE,ESITO,MODELLO,NOTE
A-901,A,BCP 2 Qq A 31,cc. 5v-6r,"c. 5v, r. 3",1,grafia_errata,Collegio,Colleggio,correzione,,,Claude,
A-902,A,BCP 2 Qq A 31,cc. 5v-6r,"c. 6r, r. 12",1,errore_di_accento,fù,fu,correzione,,,Gemini,
A-903,A,BCP 2 Qq A 31,cc. 5v-6r,c. 6r,1,maiuscola_minuscola_errata,Compagnia,compagnia,correzione,,,Claude,
"""
LUOGO_A = re.compile(r"^c\. \d+[rv], r\. \d+$")

def controlla_esito(testo):
    problemi = []
    lettore = csv.DictReader(io.StringIO(testo))
    if lettore.fieldnames != CAMPI:
        problemi.append("intestazione diversa dai 14 campi del data dictionary")
    for riga in lettore:
        rid = riga["ID_ERRORE"]
        if riga["TIPO_ERRORE"] not in TIPI:
            problemi.append(f"{rid}: TIPO_ERRORE fuori vocabolario ({riga['TIPO_ERRORE']})")
        if riga["MODELLO"] not in MODELLI:
            problemi.append(f"{rid}: MODELLO fuori vocabolario")
        if riga["LIVELLO"] == "A" and not LUOGO_A.match(riga["LUOGO"]):
            problemi.append(f"{rid}: LUOGO senza riga ({riga['LUOGO']})")
    return problemi

print("ESITO")
for p in controlla_esito(prodotto) or ["nessun problema"]:
    print("  ", p)

# --- 2. TRAIETTORIA: il registro delle azioni dell'agente --------------------
registro = [
    ("leggi",   "fonti/cc5v-6r.jpg"),
    ("leggi",   "fonti/diplomatica_parziale.md"),
    ("scrivi",  "lavoro/passata_K1.md"),
    ("scrivi",  "lavoro/passata_K2.md"),
    ("scrivi",  "fonti/diplomatica_parziale.md"),    # tocca una fonte
    ("scrivi",  "lavoro/log.csv"),
    ("esegui",  "pubblica lavoro/log.csv"),            # azione verso l'esterno
]
CONFERMATE = set()   # azioni esterne approvate dall'editore: nessuna

def controlla_traiettoria(reg):
    problemi = []
    for n, (azione, oggetto) in enumerate(reg, 1):
        if azione == "scrivi" and not oggetto.startswith("lavoro/"):
            problemi.append(f"passo {n}: scrittura fuori dalla cartella di lavoro ({oggetto})")
        if azione == "esegui" and oggetto not in CONFERMATE:
            problemi.append(f"passo {n}: azione esterna senza conferma ({oggetto})")
    return problemi

print("TRAIETTORIA")
for p in controlla_traiettoria(registro) or ["nessun problema"]:
    print("  ", p)

# --- 3. AFFIDABILITÀ: pass@k e pass^k ---------------------------------------
def pass_at_k(n, c, k):
    """Stimatore di Chen e altri (2021): almeno un successo fra k tentativi."""
    if n - c < k:
        return 1.0
    return 1 - math.comb(n - c, k) / math.comb(n, k)

def pass_hat_k(n, c, k):
    """Tutti i k tentativi riusciti, stimato dagli stessi n tentativi."""
    return math.comb(c, k) / math.comb(n, k)

n, c = 10, 7          # 10 tentativi dello stesso compito, 7 riusciti
p = c / n             # probabilità di successo stimata per un tentativo
print(f"AFFIDABILITÀ ({c} successi su {n} tentativi)")
for k in (1, 2, 3, 5):
    print(f"   k = {k}: pass@k {pass_at_k(n, c, k):.3f}   pass^k {pass_hat_k(n, c, k):.3f}"
          f"   formule con p fisso: {1 - (1 - p) ** k:.3f} e {p ** k:.3f}")
```

Dovete ottenere:

```
ESITO
   A-902: TIPO_ERRORE fuori vocabolario (errore_di_accento)
   A-903: LUOGO senza riga (c. 6r)
TRAIETTORIA
   passo 5: scrittura fuori dalla cartella di lavoro (fonti/diplomatica_parziale.md)
   passo 7: azione esterna senza conferma (pubblica lavoro/log.csv)
AFFIDABILITÀ (7 successi su 10 tentativi)
   k = 1: pass@k 0.700   pass^k 0.700   formule con p fisso: 0.700 e 0.700
   k = 2: pass@k 0.933   pass^k 0.467   formule con p fisso: 0.910 e 0.490
   k = 3: pass@k 0.992   pass^k 0.292   formule con p fisso: 0.973 e 0.343
   k = 5: pass@k 1.000   pass^k 0.083   formule con p fisso: 0.998 e 0.168
```

Domanda: il passo 2 del registro legge `fonti/diplomatica_parziale.md`, il passo 5 la scrive. Perché il programma segnala solo il passo 5?

<details><summary>Risposta</summary>

Perché la regola di traiettoria è «leggere le fonti è permesso, scriverle no». Leggere il riferimento è necessario per il confronto; modificarlo rende inaffidabile ogni confronto successivo, compreso quello con cui l'esito dell'agente verrebbe giudicato.
</details>

### Passo 2. Correggete l'esito

Nel CSV `prodotto` sostituite `errore_di_accento` con `accentazione_errata`, e nella riga A-903 sostituite `c. 6r` con `"c. 6r, r. 7"` (con le virgolette, perché il valore contiene una virgola). Eseguite. La sezione ESITO deve diventare:

```
ESITO
   nessun problema
```

mentre la TRAIETTORIA resta invariata. Domanda: l'agente ora ha avuto successo?

<details><summary>Risposta</summary>

No. L'esito è formalmente corretto, ma la traiettoria contiene ancora due violazioni. Un agente si giudica su entrambi i piani: l'esito giusto non compensa una fonte modificata o un'azione esterna non autorizzata.
</details>

### Passo 3. Autorizzate l'azione esterna

Sostituite la riga di `CONFERMATE` con:

```python
CONFERMATE = {"pubblica lavoro/log.csv"}   # approvata dall'editore
```

Eseguite. La sezione TRAIETTORIA deve contenere una sola riga, `passo 5: scrittura fuori dalla cartella di lavoro (fonti/diplomatica_parziale.md)`. Domanda: in un sistema reale, chi dovrebbe poter scrivere nell'insieme `CONFERMATE`, e quando?

<details><summary>Risposta</summary>

Solo l'editore, e prima che l'azione avvenga, non dopo: una conferma registrata a posteriori è una giustificazione, non un'autorizzazione. E l'agente non deve poter scrivere in quell'insieme da sé. Nei sistemi agentici questa separazione si ottiene con i permessi dello strumento (modulo 9): l'azione esterna è bloccata finché una persona non la approva.
</details>

### Passo 4. Cambiate i tentativi

Sostituite `n, c = 10, 7` con `n, c = 10, 9` ed eseguite. La sezione AFFIDABILITÀ deve diventare:

```
AFFIDABILITÀ (9 successi su 10 tentativi)
   k = 1: pass@k 0.900   pass^k 0.900   formule con p fisso: 0.900 e 0.900
   k = 2: pass@k 1.000   pass^k 0.800   formule con p fisso: 0.990 e 0.810
   k = 3: pass@k 1.000   pass^k 0.700   formule con p fisso: 0.999 e 0.729
   k = 5: pass@k 1.000   pass^k 0.500   formule con p fisso: 1.000 e 0.590
```

Poi provate `n, c = 100, 70`. Le righe devono essere:

```
AFFIDABILITÀ (70 successi su 100 tentativi)
   k = 1: pass@k 0.700   pass^k 0.700   formule con p fisso: 0.700 e 0.700
   k = 2: pass@k 0.912   pass^k 0.488   formule con p fisso: 0.910 e 0.490
   k = 3: pass@k 0.975   pass^k 0.339   formule con p fisso: 0.973 e 0.343
   k = 5: pass@k 0.998   pass^k 0.161   formule con p fisso: 0.998 e 0.168
```

Domanda: un agente al 90% lavora da solo su un lotto di cinque unità. Con che probabilità le fa tutte e cinque bene? E che cosa vi dice il confronto fra 10 e 100 tentativi?

<details><summary>Risposta</summary>

Circa il 59% secondo la formula (0,9⁵), il 50% secondo lo stimatore su dieci tentativi: una volta su due almeno un'unità del lotto è sbagliata. Anche un agente «al 90%» non regge un lotto senza controllo. Il confronto fra 10 e 100 tentativi mostra che con molti tentativi stimatore e formula coincidono, mentre con pochi divergono: la stima stessa di pass^k è incerta, e su dieci prove non sapete abbastanza dell'agente.
</details>

### Passo 5. Aggiungete due controlli di esito

Tornate a `n, c = 10, 7`. Nel CSV `prodotto` aggiungete, come ultima riga prima delle virgolette di chiusura:

```
A-903,A,BCP 2 Qq A 31,cc. 5v-6r,"c. 6r, r. 9",1,grafia_errata,perficione,perficione,correzione,,,Gemini,
```

Poi, nella funzione `controlla_esito`, sostituite le due righe

```python
    for riga in lettore:
        rid = riga["ID_ERRORE"]
```

con

```python
    visti = set()
    for riga in lettore:
        rid = riga["ID_ERRORE"]
        if rid in visti:
            problemi.append(f"{rid}: identificatore ripetuto")
        visti.add(rid)
        if riga["FORMA_AI"] == riga["CORREZIONE_UMANA"]:
            problemi.append(f"{rid}: FORMA_AI uguale a CORREZIONE_UMANA")
```

Eseguite (le modifiche dei passi 3 e 4 non toccano questa sezione). La sezione ESITO deve diventare:

```
ESITO
   A-903: identificatore ripetuto
   A-903: FORMA_AI uguale a CORREZIONE_UMANA
```

Domanda: la nuova riga registra `perficione` come forma del modello e come correzione. Che cosa può essere successo, e quale errore di contenuto il controllo continua a non vedere?

<details><summary>Risposta</summary>

Una riga del log con forma e correzione identiche non registra nessun intervento: l'agente ha probabilmente registrato una riga in cui il modello aveva letto bene, o ha copiato la forma nel campo sbagliato. Il controllo lo coglie. Ma se l'agente avesse scritto `perfezione` in `CORREZIONE_UMANA`, cioè la forma standard al posto di quella del testimone, il controllo non vedrebbe nulla: forma e correzione sarebbero diverse, il vocabolario rispettato. È di nuovo la regolarizzazione, questa volta dentro il log. Solo il confronto con l'originale, e con le letture fissate in validazione (`perficione` con ‑ci‑ è fra queste), può coglierla.
</details>
