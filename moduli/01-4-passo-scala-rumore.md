# Lezione 1.4 · Il passo, la scala, il rumore

**Parte**: Modulo 1 · Imparare dai dati · lezione 4 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, un'ora · laboratorio, un'ora
**Percorsi**: P5, P6

## Dove eravamo rimasti

Nella lezione precedente abbiamo imparato a scendere nella nebbia. Si calcola la pendenza sotto i piedi, il gradiente, e si fa un passo nella direzione opposta. Ma abbiamo lasciato in sospeso due cose strane.

La prima: il passo l'avevo scelto io, 0,0005, senza dirvi perché. La seconda: con quel passo la perdita crollava al primo colpo e poi impiegava duecentomila passi per arrivare in fondo. Oggi vediamo che queste due stranezze sono la stessa cosa, e che dietro c'è un problema che chiunque addestri un modello affronta ogni giorno. Vediamo anche un trucco che rende possibile addestrare su miliardi di esempi: non guardarli tutti a ogni passo.

## Livello 1 · Essenziale

### Quanto lungo deve essere un passo?

Torniamo in montagna, nella nebbia. Sentite che il terreno scende verso nord. Bene: quanto vi spostate?

Se fate passi da formica, un centimetro alla volta, siete sicuri di scendere. Ma arriverete a valle fra una settimana.

Se fate passi da gigante, cinquanta metri alla volta, rischiate un guaio serio. La valle è stretta. Partite dal versante sud, saltate in direzione nord, e atterrate sul versante nord, più in alto di dove eravate. Lì sentite che il terreno scende verso sud. Saltate di nuovo, e atterrate ancora più in alto sul versante sud. A ogni salto risalite. Non arriverete mai a valle: ve ne allontanerete sempre di più.

Questo secondo caso non è un'ipotesi da manuale. Nel laboratorio lo vedete accadere sulle nostre otto carte. Con passo 0,0013 la discesa funziona. Con passo 0,0014, appena più grande, dopo mille passi le manopole valgono un milione e la perdita è infinita. Fra il funzionare e l'esplodere c'è meno di un decimo di differenza.

### Il passo migliore è il più grande che non esplode

Ecco la cosa curiosa. Se lasciate correre la discesa per centomila passi, il passo più piccolo, 0,0001, non è ancora arrivato in fondo. I passi 0,001 e 0,0013 invece ci sono arrivati. Il migliore, in pratica, è il più lungo possibile *prima* della soglia. Ma la soglia non si vede finché non la si supera.

Per questo il passo di apprendimento è il numero più delicato di tutto l'addestramento. Chi addestra modelli lo prova, lo aggiusta, lo cambia mentre l'addestramento procede. Nei grandi modelli descritti pubblicamente, il passo di solito parte piccolo, cresce per un breve tratto iniziale, e poi viene ridotto gradualmente fino alla fine. Prudenza all'inizio, quando il paesaggio è sconosciuto; passi lunghi a metà; passi corti alla fine, per posarsi sul fondo senza rimbalzare.

### Parametri e iperparametri

Fermiamoci su una distinzione che vi servirà per tutto il corso.

Le manopole `w` e `b` sono **parametri**: li sceglie l'addestramento, guardando i dati. Il passo di apprendimento invece non lo sceglie l'addestramento. Lo scegliete voi, *prima*, e lui governa il modo in cui l'addestramento procede. Un numero di questo tipo si chiama **iperparametro** (*hyperparameter*). Altri iperparametri sono il numero di passi, il punto di partenza, e quelli che vediamo fra poco: la dimensione del lotto e il numero di epoche. Anche l'architettura, in un certo senso, è un iperparametro.

Voi conoscete benissimo questo statuto. Nel vostro [PARAMETRI](REPO:docs/PARAMETRI.md) la soglia θ = 5 interventi ogni mille parole, la finestra N = 10 facciate, il loop K: nessuno di questi numeri viene dai risultati. Sono fissati prima, e governano il modo in cui l'esperimento si svolge e si giudica. Il documento lo dice con chiarezza: la dichiarazione anticipata garantisce che le soglie non siano ritagliate a posteriori sui risultati. Il nome del file, PARAMETRI, nel linguaggio dell'apprendimento automatico sarebbe IPERPARAMETRI. È un dettaglio di vocabolario, ma la logica è identica.

### La scala degli ingressi

Ora la seconda stranezza: perché la discesa sulle otto carte era così lenta?

La risposta sta in un fatto banale: le righe sono numeri grandi, fra 18 e 36. Girare la manopola `w` di un pochino sposta tutte le previsioni di 18, 20, 36 volte quel pochino. Girare `b` dello stesso pochino le sposta di una volta sola. Le due manopole hanno sensibilità enormemente diverse. Il paesaggio diventa una valle lunghissima e strettissima: ripida in una direzione, quasi piatta nell'altra. E un passo abbastanza piccolo da non esplodere nella direzione ripida è ridicolo nella direzione piatta.

Il rimedio è semplice e si usa sempre: **normalizzare** gli ingressi. Invece di dare al modello «30 righe», gli si dà «quanto questa carta si scosta dalla media delle carte», misurato in unità standard. Dopo la normalizzazione, le due manopole hanno sensibilità simili, la valle diventa una scodella rotonda, e nel laboratorio la discesa arriva al fondo in un solo passo, invece che in centomila.

Tenete a mente l'idea: la stessa discesa, sugli stessi dati, è facile o difficilissima secondo come i numeri sono presentati. Nei modelli linguistici le normalizzazioni sono ovunque, dentro ogni strato, e le ritroverete nel modulo 4.

### Non guardare tutti gli esempi

Ultimo problema. Per calcolare il gradiente, finora, abbiamo guardato tutte le carte. Con otto carte va bene. Un modello linguistico si addestra su una quantità di testo che, nei modelli descritti pubblicamente, si conta in migliaia di miliardi di token, i pezzi di testo del modulo 3. Calcolare il gradiente su tutto per fare *un* passo sarebbe assurdo.

La soluzione è la stessa di un sondaggio d'opinione. Non serve intervistare tutti gli italiani per sapere da che parte tira il vento: basta un campione scelto a caso. Allo stesso modo, a ogni passo si prende un piccolo gruppo di esempi a caso, un **lotto** (*batch*, o *mini-batch*), e si calcola il gradiente solo su quello. Il gradiente sarà un po' sbagliato, rumoroso, ma costa pochissimo, e in media punta nella direzione giusta. Si chiama **discesa stocastica del gradiente** (*stochastic gradient descent*, SGD), dove stocastico vuol dire «affidato al caso». Quando il modello ha visto tutti gli esempi una volta, si dice che ha completato un'**epoca** (*epoch*).

Nel laboratorio addestrate la retta con lotti di due carte. Dopo trenta epoche la perdita è 1,539, vicinissima al minimo vero di 1,537. Non ci arriva esattamente, perché il rumore la fa ballare intorno al fondo. E se il passo è troppo grande, il ballo diventa vistoso: è proprio per questo che, verso la fine dell'addestramento, il passo si riduce.

### Verifica

<details><summary>Che cosa succede se il passo di apprendimento è troppo grande, e perché?</summary>

La discesa scavalca il fondo della valle e atterra più in alto sul versante opposto; a ogni passo la distanza dal fondo cresce e la perdita esplode. Sulle otto carte basta passare da 0,0013 a 0,0014.
</details>

<details><summary>Qual è la differenza fra un parametro e un iperparametro?</summary>

Il parametro è scelto dall'addestramento guardando i dati (w, b). L'iperparametro è scelto prima e governa l'addestramento (il passo, il numero di epoche, la dimensione del lotto).
</details>

<details><summary>Perché la discesa stocastica usa un lotto invece di tutti gli esempi?</summary>

Perché un gradiente calcolato su un piccolo campione casuale costa molto meno e in media punta nella direzione giusta: si fanno molti passi economici e un po' rumorosi invece di pochi passi esatti e costosissimi.
</details>

### Riepilogo in cinque righe

1. Un passo troppo piccolo rende l'addestramento lentissimo; uno troppo grande lo fa esplodere.
2. Il passo è un iperparametro: si sceglie prima, e governa l'addestramento.
3. Ingressi di scala diversa creano valli lunghe e strette; normalizzarli rende la discesa facile.
4. La discesa stocastica calcola il gradiente su un piccolo lotto casuale: rumorosa, ma economica.
5. Un'epoca è un passaggio completo sui dati; verso la fine il passo si riduce per non rimbalzare.

## Livello 2 · Approfondito

### La soglia, con i numeri

Al livello 1 vi ho detto che la soglia sta fra 0,0013 e 0,0014. Si può calcolare prima di provare? Sì, almeno per la retta. La soglia dipende da quanto è *curva* la valle nella sua direzione più ripida: più è stretta, più il passo deve essere piccolo. Il programma del laboratorio calcola questa curvatura massima, 1.477,4, e ne ricava il passo limite: 2 diviso la curvatura, cioè 0,00135. Esattamente fra i due valori sperimentali.

Due osservazioni. Primo, la curvatura dipende dai dati: la parte principale è la media dei quadrati delle righe. Se le righe fossero dieci volte più grandi, la curvatura sarebbe circa cento volte più grande e il passo limite cento volte più piccolo. Il passo che va bene per un problema esplode su un altro. Secondo, per un modello vero la curvatura non si può calcolare in anticipo: si va per tentativi, e per questo le ricette per scegliere il passo sono una piccola letteratura a sé.

### Quanto è stretta la valle

La stessa analisi dà anche la curvatura *minima*, nella direzione più piatta: circa 0,096. Il rapporto fra la massima e la minima è circa 15.000. Vuol dire che la valle è quindicimila volte più ripida in una direzione che nell'altra. Il passo deve rispettare la direzione ripida, e quindi nella direzione piatta si avanza di un quindicimillesimo della velocità ideale. Ecco i duecentomila passi della lezione 1.3.

Dopo la normalizzazione, le righe hanno media 0 e dispersione 1. Le due curvature diventano uguali, il rapporto diventa 1, e la valle è perfettamente rotonda. In una scodella rotonda il gradiente punta dritto verso il fondo, e con il passo giusto, 0,5, ci si arriva in un colpo. Con 0,1 servono più passi; con 0,9 si rimbalza da una parte all'altra ma ci si avvicina comunque. Il laboratorio vi fa verificare che dopo cinquanta passi tutti e tre sono al fondo, e che riconvertendo i parametri nelle unità originali si ritrovano 1,923 minuti a riga e 8,053 fissi: lo stesso modello, trovato diecimila volte più in fretta.

### Il rumore dei lotti, visto da vicino

Con lotti di due carte e passo 0,1, il laboratorio dà questa sequenza di perdite, misurate su tutte le carte alla fine di ogni epoca: 483,6 dopo la prima, 64,3 dopo la seconda, 1,79 dopo la quinta, 1,55 dopo la decima, 1,539 dopo la trentesima. Scende, ma non arriva mai esattamente a 1,537.

Con passo 0,5 la sequenza diventa: 459,5; 19,5; 1,73; poi 13,2 alla decima epoca, 1,70 alla ventesima, 2,48 alla trentesima. Il modello non si posa: ogni lotto lo spinge in una direzione un po' diversa, e con passi lunghi le spinte sono grandi. Senza rumore, con tutte le carte, il passo 0,5 era perfetto. Con il rumore è troppo. Ecco perché il passo si riduce nel corso dell'addestramento: all'inizio il rumore non conta, alla fine sì.

### Nel vostro lavoro: K come iperparametro

Rileggete la scelta di K nel vostro protocollo con gli occhi di questa lezione. K = 3 è il valore dichiarato; il pilota è stato eseguito a K = 2, e lo scostamento è dichiarato e motivato prima dell'esecuzione: due passate bastano a distinguere l'unità stabile da quella instabile, senza il costo di dodici output per unità. È esattamente il ragionamento con cui si sceglie la dimensione di un lotto: più campioni danno una stima meno rumorosa, ma costano di più, e da un certo punto in poi il guadagno non vale il costo.

E c'è un risultato del lotto 1 che questa lezione aiuta a leggere. Il PARAMETRI registra che all'unità 6, livello A, le due passate cieche di Claude sono risultate identiche carattere per carattere e concordi su tre dei propri sei errori, e conclude che due passate dello stesso modello che coincidono valgono come una sola osservazione. Nel linguaggio dei lotti: due campioni estratti dalla stessa fonte con lo stesso bias non riducono l'errore sistematico, riducono solo il rumore. Il rumore e la distorsione sono cose diverse, e aumentare il numero di campioni cura solo il primo. Ci torniamo nella lezione 1.6.

### Verifica

<details><summary>Se le righe delle carte fossero dieci volte più grandi, che cosa succederebbe al passo limite?</summary>

La curvatura crescerebbe di circa cento volte (dipende dal quadrato degli ingressi), e il passo limite diventerebbe circa cento volte più piccolo: il passo 0,001 farebbe esplodere l'addestramento.
</details>

<details><summary>Perché dopo la normalizzazione basta un solo passo con passo 0,5?</summary>

Perché la valle diventa una scodella rotonda in cui il gradiente punta dritto verso il fondo, e con quel passo lo spostamento coincide esattamente con la distanza dal fondo.
</details>

<details><summary>Ripetere più volte la stessa passata dello stesso modello riduce il rumore o la distorsione?</summary>

Il rumore, cioè la variabilità fra passate. Non la distorsione sistematica: se il modello sbaglia sempre nello stesso verso, più passate concordi confermano l'errore invece di correggerlo.
</details>

## Livello 3 · Esperto

### La condizione di stabilità

Vicino al minimo, qualunque perdita liscia si può approssimare con una forma quadratica, descritta dalla sua matrice di curvatura, l'**hessiana** H (la tabella delle derivate seconde). La discesa con passo η è stabile se e solo se η < 2/λ_max, dove λ_max è il più grande autovalore di H, cioè la curvatura nella direzione più ripida. Lungo ogni direzione principale la distanza dal minimo si moltiplica a ogni passo per (1 − η·λ): se questo fattore supera 1 in valore assoluto, la distanza cresce in modo geometrico. Per la retta con perdita quadratica

H = (2/n) · [[Σxᵢ², Σxᵢ], [Σxᵢ, n]]

e sulle otto carte λ_max ≈ 1.477,4, λ_min ≈ 0,096. Il rapporto κ = λ_max/λ_min ≈ 15.000 si chiama **numero di condizionamento** (*condition number*), e il numero di passi necessari alla discesa semplice cresce in proporzione a κ. Normalizzare gli ingressi porta H a 2·I, cioè κ = 1.

### Momento, Adam e i loro motivi

Le valli strette sono la regola, non l'eccezione, nelle reti neurali. Due rimedi classici. Il **momento** (*momentum*) fa sì che ogni passo conservi una parte del passo precedente, come una palla che rotola: nella direzione piatta la velocità si accumula, in quella ripida le oscillazioni si cancellano. **Adam** (Kingma e Ba, 2014) adatta il passo a ciascun parametro dividendolo per una stima della grandezza tipica del suo gradiente: è come normalizzare automaticamente, manopola per manopola. Varianti di Adam sono, nei modelli descritti pubblicamente, la scelta più comune per addestrare gli LLM. Li vedrete nel modulo 2.

### Il rumore come risorsa, e le selle

La discesa stocastica nasce dall'approssimazione stocastica di Robbins e Monro (1951), che stabilisce le condizioni sul passo decrescente perché una discesa con gradienti rumorosi converga. Ma il rumore non è solo un prezzo da pagare. Diversi studi suggeriscono che aiuti a trovare minimi «larghi» che generalizzano meglio: Keskar e altri (2017) osservano che lotti molto grandi tendono a soluzioni più «aguzze» e a una generalizzazione peggiore. La questione è ancora discussa.

Quanto ai minimi locali, per decenni si è temuto che le reti grandi restassero intrappolate in conche cattive. Dauphin e altri (2014) argomentano che negli spazi ad alta dimensione il problema principale non sono i minimi locali ma i **punti di sella**, dove la superficie sale in alcune direzioni e scende in altre, e la pendenza quasi nulla rallenta la discesa. È un quadro più ottimista: da quasi ogni punto esiste una direzione per scendere ancora.

### Letture del livello 3

- Gabriel Goh, *Why Momentum Really Works*, «Distill», 2017: le valli strette e il numero di condizionamento, con figure interattive.
- Diederik P. Kingma, Jimmy Ba, *Adam: A Method for Stochastic Optimization*, 2014 (arXiv, poi ICLR 2015).
- Yann Dauphin e altri, *Identifying and attacking the saddle point problem in high-dimensional non-convex optimization*, NeurIPS 2014.

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Google, *Machine Learning Crash Course*, modulo «Linear regression», sezione sugli iperparametri | 30 min | le curve di perdita con passo troppo piccolo, giusto, troppo grande | sapreste riconoscere le tre curve nei numeri del nostro passo 1? |
| 2 | Goh, *Why Momentum Really Works* ([distill.pub/2017/momentum](https://distill.pub/2017/momentum/)), prima metà | 45 min | il cursore del passo e la valle che oscilla | che cosa succede, nella loro figura, superando la soglia di stabilità? |
| 3 | Goodfellow, Bengio, Courville, *Deep Learning*, sezioni 8.1-8.3 | 60 min | la differenza fra discesa su tutti i dati e su lotti | perché un lotto più grande non riduce il rumore in proporzione? |
| 4 | Andrej Karpathy, *Building makemore Part 3: Activations & Gradients, BatchNorm* (YouTube, 2022), la parte sulla normalizzazione | 45 min | la normalizzazione dentro la rete | qual è il legame fra la sua normalizzazione e la nostra delle righe? |
| 5 | Nel repository: [PARAMETRI](REPO:docs/PARAMETRI.md), sezioni «Ruolo del loop K» e «Stato operativo» | 20 min | la motivazione di K = 2 e il giudizio finale su K | quale frase del documento corrisponde a «più campioni riducono il rumore, non la distorsione»? |

## Percorsi trasversali che passano da qui

- **La matematica minima** (moduli 1 → 2 → 3 → 4 → 5): la curvatura, il numero di condizionamento e la normalizzazione sono il ponte fra il gradiente di questa lezione e gli ottimizzatori del modulo 2.
- **L'AI in un progetto di ricerca** (moduli 1 → 10 → 11 → 12): la distinzione fra parametri e iperparametri, e l'obbligo di dichiarare i secondi prima di guardare i risultati, è la stessa disciplina che il vostro protocollo applica a θ, N e K.

## Laboratorio 1.4 · Trovare la soglia, cambiare la scala, aggiungere il rumore

**Che cosa vi serve**: Python 3, nient'altro. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Copiate in `passo.py` ed eseguite.

```python
# Il passo di apprendimento: stessa discesa, passi diversi.
# Dati COSTRUITI: le otto carte della lezione 1.1.
import math
carte = [(18, 44), (20, 45), (22, 51), (25, 55),
         (28, 63), (30, 64), (33, 73), (36, 77)]

def perdita(w, b, dati):
    return sum((w * x + b - y) ** 2 for x, y in dati) / len(dati)

def addestra(passo, passi, dati):
    w, b, n = 0.0, 0.0, len(dati)
    for t in range(passi):
        gw = sum(2 * (w * x + b - y) * x for x, y in dati) / n
        gb = sum(2 * (w * x + b - y) for x, y in dati) / n
        w, b = w - passo * gw, b - passo * gb
        if abs(w) > 1e6:                       # inutile continuare
            return w, b, float("inf")
    return w, b, perdita(w, b, dati)

for passo in [0.0001, 0.0005, 0.001, 0.0013, 0.0014, 0.002]:
    w, b, p = addestra(passo, 1000, carte)
    print(f"passo {passo:<7}  dopo 1000 passi: w={w:9.3f}  b={b:9.3f}  perdita={p:10.3f}")

# Il limite teorico: 2 diviso la curvatura massima del paesaggio (vedi livello 3)
n = len(carte)
a = 2 * sum(x * x for x, _ in carte) / n
c = 2 * sum(x for x, _ in carte) / n
d = 2.0
curv_max = (a + d) / 2 + math.sqrt(((a - d) / 2) ** 2 + c * c)
print(f"curvatura massima {curv_max:.1f}  ->  passo limite {2 / curv_max:.5f}")
```

Dovete ottenere:

```
passo 0.0001   dopo 1000 passi: w=    2.206  b=    0.156  perdita=     4.538
passo 0.0005   dopo 1000 passi: w=    2.196  b=    0.453  perdita=     4.316
passo 0.001    dopo 1000 passi: w=    2.183  b=    0.810  perdita=     4.061
passo 0.0013   dopo 1000 passi: w=    2.175  b=    1.016  perdita=     3.920
passo 0.0014   dopo 1000 passi: w=1004605.695  b=36088.023  perdita=       inf
passo 0.002    dopo 1000 passi: w=-1466454.275  b=-52678.478  perdita=       inf
curvatura massima 1477.4  ->  passo limite 0.00135
```

Domanda: dopo mille passi nessuno dei passi stabili è arrivato al minimo (1,537). Perché sono tutti fermi intorno a 4, con `b` vicino a zero?

<details><summary>Risposta</summary>

Perché partono da b = 0 e la direzione di b è quella piatta della valle: in mille passi b si è mosso pochissimo. Il modello ha compensato aumentando w oltre il valore giusto (2,2 invece di 1,92), ma senza il costo fisso corretto non può scendere oltre.
</details>

### Passo 2. Date più tempo

Nel ciclo sostituite `addestra(passo, 1000, carte)` con `addestra(passo, 100000, carte)` (e, se volete, il testo `dopo 1000 passi` con `dopo 100000 passi`). Eseguite. Dovete ottenere:

```
passo 0.0001   dopo 100000 passi: w=    2.032  b=    5.003  perdita=     1.984
passo 0.0005   dopo 100000 passi: w=    1.925  b=    7.988  perdita=     1.537
passo 0.001    dopo 100000 passi: w=    1.923  b=    8.052  perdita=     1.537
passo 0.0013   dopo 100000 passi: w=    1.923  b=    8.053  perdita=     1.537
```

seguite dalle due righe divergenti, identiche a prima. Domanda: quale passo è il migliore?

<details><summary>Risposta</summary>

0,0013, il più grande sotto la soglia: è quello più vicino al minimo esatto. Il passo 0,0001 non ci è ancora arrivato. Il migliore è il più lungo che non esplode, ed è vicinissimo al primo che esplode: per questo la scelta del passo è delicata.
</details>

### Passo 3. Normalizzate le righe

Rimettete 1000 passi. In fondo al file aggiungete:

```python

# Passo 3: normalizzare l'ingresso. Righe espresse come distanza dalla media,
# in unità di deviazione standard.
mx = sum(x for x, _ in carte) / n
sx = math.sqrt(sum((x - mx) ** 2 for x, _ in carte) / n)
carte_norm = [((x - mx) / sx, y) for x, y in carte]
for passo in [0.1, 0.5, 0.9]:
    w, b, p = addestra(passo, 50, carte_norm)
    print(f"normalizzate, passo {passo}: dopo 50 passi w={w:7.3f}  b={b:7.3f}  perdita={p:6.3f}")
print(f"in minuti a riga: {w / sx:.3f}; fissi: {b - w * mx / sx:.3f}")
```

Le nuove righe in fondo devono essere:

```
normalizzate, passo 0.1: dopo 50 passi w= 11.455  b= 58.999  perdita= 1.537
normalizzate, passo 0.5: dopo 50 passi w= 11.455  b= 59.000  perdita= 1.537
normalizzate, passo 0.9: dopo 50 passi w= 11.455  b= 59.000  perdita= 1.537
in minuti a riga: 1.923; fissi: 8.053
```

Domanda: prima servivano centomila passi con passi da 0,001; ora ne bastano cinquanta con passi cento volte più lunghi. Che cosa è cambiato, e che cosa no?

<details><summary>Risposta</summary>

È cambiata solo la presentazione dei dati: la valle è diventata rotonda e si possono fare passi lunghi in tutte le direzioni. Non è cambiato il modello: riconvertito nelle unità originali è lo stesso, 1,923 minuti a riga e 8,053 fissi. Il nuovo b, 59, è semplicemente la media dei minuti, cioè la previsione per una carta di lunghezza media.
</details>

### Passo 4. Aggiungete il rumore dei lotti

Aggiungete ancora in fondo:

```python

# Passo 4: discesa stocastica. Ogni aggiornamento guarda un lotto di 2 carte.
import random
random.seed(0)
w, b, passo = 0.0, 0.0, 0.1
for epoca in range(1, 31):
    random.shuffle(carte_norm)
    for i in range(0, len(carte_norm), 2):         # 4 lotti da 2 carte
        lotto = carte_norm[i:i + 2]
        gw = sum(2 * (w * x + b - y) * x for x, y in lotto) / len(lotto)
        gb = sum(2 * (w * x + b - y) for x, y in lotto) / len(lotto)
        w, b = w - passo * gw, b - passo * gb
    if epoca in (1, 2, 5, 10, 20, 30):
        print(f"epoca {epoca:2d} (aggiornamenti {4 * epoca:3d}): perdita su tutte le carte {perdita(w, b, carte_norm):7.3f}")
```

Le nuove righe devono essere:

```
epoca  1 (aggiornamenti   4): perdita su tutte le carte 483.584
epoca  2 (aggiornamenti   8): perdita su tutte le carte  64.261
epoca  5 (aggiornamenti  20): perdita su tutte le carte   1.791
epoca 10 (aggiornamenti  40): perdita su tutte le carte   1.552
epoca 20 (aggiornamenti  80): perdita su tutte le carte   1.542
epoca 30 (aggiornamenti 120): perdita su tutte le carte   1.539
```

Domanda: perché la perdita non arriva a 1,537 come nel passo 3?

<details><summary>Risposta</summary>

Perché ogni aggiornamento usa solo due carte, e il gradiente di due carte non è quello di tutte e otto: il modello viene spinto ogni volta in una direzione un po' diversa e balla intorno al fondo senza posarvisi. Il costo è piccolo (1,539 contro 1,537), il guadagno, su dati veri, enorme: ogni passo guarda un quarto dei dati.
</details>

### Passo 5. Rumore e passo lungo

Nel blocco del passo 4 sostituite `w, b, passo = 0.0, 0.0, 0.1` con `w, b, passo = 0.0, 0.0, 0.5`. Eseguite. Le ultime righe devono essere:

```
epoca  1 (aggiornamenti   4): perdita su tutte le carte 459.464
epoca  2 (aggiornamenti   8): perdita su tutte le carte  19.476
epoca  5 (aggiornamenti  20): perdita su tutte le carte   1.726
epoca 10 (aggiornamenti  40): perdita su tutte le carte  13.150
epoca 20 (aggiornamenti  80): perdita su tutte le carte   1.695
epoca 30 (aggiornamenti 120): perdita su tutte le carte   2.475
```

Domanda: nel passo 3, senza rumore, 0,5 era il passo perfetto. Perché qui non si stabilizza? Come lo correggereste?

<details><summary>Risposta</summary>

Con i lotti ogni gradiente contiene rumore, e un passo lungo trasforma il rumore in salti grandi: alla decima epoca la perdita risale a 13. Il rimedio è ridurre il passo con il procedere delle epoche, per esempio dimezzandolo ogni dieci: passi lunghi all'inizio per avvicinarsi in fretta, corti alla fine per posarsi. È la ragione per cui gli addestramenti dei grandi modelli riducono il passo verso la fine. Provate a scriverlo voi: basta una riga dentro il ciclo delle epoche.
</details>
