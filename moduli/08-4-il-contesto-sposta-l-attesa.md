# Lezione 8.4 · Il contesto non è neutro: sposta l'attesa

**Parte**: Modulo 8 · Contesto e memoria · lezione 4 di 6
**Durata**: livello 1, 30 minuti · livello 2, 40 minuti · livello 3, un'ora · laboratorio, un'ora
**Percorsi**: P1, P4, P5

## Dove eravamo rimasti

Nelle prime tre lezioni del modulo abbiamo trattato il contesto come un tavolo: limitato (8.1), costoso da apparecchiare (8.2), difficile da leggere quando è troppo pieno (8.3). In tutte e tre, però, c'era un presupposto implicito: che le carte sul tavolo servano a dare al modello **informazioni**, e che il problema sia solo quanto e come gliele diamo.

Oggi togliamo quel presupposto. Le carte sul tavolo non danno solo informazioni: **orientano lo sguardo**. Cambiano ciò che il modello si aspetta di vedere, e quindi ciò che vede. È la lezione del modulo più vicina al vostro mestiere, perché ogni filologo sa che cosa vuol dire leggere un manoscritto con un'aspettativa. E i vostri dati dell'unità cc. 4v-5r ne contengono una dimostrazione che vale la pena di studiare da vicino.

## Livello 1 · Essenziale

### Tre fonti, una carta

Ricordate come è stata letta l'unità cc. 4v-5r al livello A. Cinque passate, da tre fonti diverse.

- Due passate di Claude **cieche**: chat nuove, con il Prompt A e l'immagine, nient'altro.
- Due passate di Gemini, anch'esse cieche.
- Una **sessione primaria a contesto esteso**: una sessione che, secondo il CHANGELOG, aveva in contesto «il protocollo, le norme emergenti e le cinque unità precedenti».

Quale delle tre fonti ha sbagliato di meno? La sessione primaria: quattro scostamenti dall'esito validato, di cui uno è il solo marcatore di dubbio, contro i cinque o sei delle passate cieche. Ed è l'unica che abbia segnalato con `[?]` i due punti davvero sottodeterminati. Fin qui, tutto come ci si aspetterebbe: più informazione, lavoro migliore.

Ma guardate **che tipo** di errori ha fatto ciascuna fonte. Le vostre note li mettono in una tabella che conviene ricopiare:

| | che cosa si aspettava | errori |
|---|---|---|
| sessioni cieche | la lingua standard | `Collegio` per `Colleggio`, `un altra`, `perfezione` per `perficione` |
| sessione a contesto esteso | l'idioletto del testimone | `Ygnatio` per `Ignatio`, `Compagnia` per `compagnia` |

Le sessioni cieche hanno **regolarizzato**: dove il testimone ha una forma irregolare, hanno scritto quella standard. La sessione a contesto esteso ha fatto l'opposto: dove il testimone ha una forma regolare, ne ha prodotta una irregolare. *Ignatio* con la *I* è la forma attesa in italiano, e la mano la scrive così; la sessione informata ha scritto `Ygnatio`, una grafia del tutto plausibile per un copista dell'epoca, ma non quella della pagina.

### Un meccanismo, due direzioni

Le note editoriali riassumono la cosa in una frase: **il meccanismo è uno, l'attesa che prevale sull'immagine. Il contesto non lo elimina, ne inverte il verso.**

Fermiamoci su questa frase, perché contiene tutta la lezione. Il modello che legge una carta non guarda solo l'immagine. Combina due cose: ciò che l'immagine mostra e ciò che si aspetta. Quando l'immagine è nitida, vince l'immagine. Quando è ambigua, una *I* che potrebbe essere una *Y*, una geminata che potrebbe essere scempia, vince l'attesa.

Da dove viene l'attesa? Nella sessione cieca, dal sapere parametrico, cioè dall'addestramento: il modello ha visto milioni di volte *collegio* e quasi mai `colleggio`. Nella sessione a contesto esteso, l'attesa è stata **spostata dal contesto**: il modello aveva davanti pagine e pagine sul testimone, e quelle pagine gli dicevano, in sostanza, «questa mano è irregolare».

### Il catalogo delle eccezioni

E qui c'è un punto sottile, che riguarda il modo in cui noi scriviamo le note. Pensate a che cosa contengono le norme emergenti e le note editoriali. Contengono ciò che è **degno di nota**: `segne` e non *segno*, `mesa` per *messa*, `Colleggio` con la geminata, `fu` senza accento accanto a `fù`, `essa compagnia` minuscolo. Non contengono le migliaia di parole che la mano scrive in modo del tutto normale, perché non c'è niente da annotare.

È giusto così: un apparato registra le eccezioni. Ma un modello che legge quell'apparato come contesto ne ricava un'impressione deformata. Vede un elenco fitto di irregolarità e conclude che la mano è irregolare **ovunque**. È come un paleografo che, prima di leggere una carta, ha passato un'ora sul catalogo delle stranezze di quel copista: comincerà a vederne anche dove non ce ne sono.

Chiamiamolo per nome: è un **errore di selezione**. Il contesto è stato scelto, giustamente, per ciò che è sorprendente; e un contesto fatto solo di sorprese insegna ad aspettarsi sorprese.

### Il profilo come risposta

Il vostro profilo del testimone sembra scritto proprio per evitare questo errore, e conviene rileggerlo con gli occhi di questa lezione. All'inizio c'è una regola d'uso: «Il profilo **allarga ciò che accetti, non restringe ciò che leggi**». E subito dopo un esempio: `fù` compare 15 volte, `fu` una sola, a c. 4r r. 15.

Perché i numeri? Perché il numero rimette nel contesto proprio ciò che l'elenco delle eccezioni toglie: la **frequenza**. «Il testimone alterna `fu`/`fù`» è vero, ma come contesto è pericoloso: suggerisce un'alternanza alla pari. «Quindici contro uno, e l'uno è qui» dice al modello quanto deve aspettarsi l'eccezione, e dove. E la regola finale del profilo, «una voce senza luogo non entra», impedisce che diventi un elenco di forme attese, cioè proprio il catalogo delle eccezioni.

### Una fonte con il suo bias

Che cosa ne segue per il protocollo? Le note lo dicono con chiarezza: la sessione a contesto esteso **non è un correttore** delle passate cieche. È una terza fonte, con un bias proprio e opposto, «da dichiarare come parte in causa». Ha meno errori, ma i suoi errori sono diversi, e le passate cieche l'hanno dovuta correggere in due righe.

Ed ecco il risvolto positivo, che è il vero guadagno di questa esperienza. Proprio perché sbagliano in direzioni opposte, le tre fonti insieme valgono più di ciascuna. All'unità cc. 3v-4r, dove le due fonti regolarizzavano entrambe, la lezione di maggioranza era sbagliata in 16 righe su 36: gli errori si allineavano e il voto li ratificava. All'unità cc. 4v-5r, con la terza fonte, la maggioranza semplice sarebbe stata giusta in 8 delle 11 righe non unanimi e nelle altre 3 non si sarebbe formata affatto. Nessuna lezione falsa. Le note concludono: «La variabile decisiva non è K, è l'indipendenza dei bias fra le fonti».

Il contesto, quindi, non è solo un modo di dare informazioni al modello. È un modo di **costruire fonti con bias diversi**. È una leva di progetto, e la si può usare di proposito.

### Verifica

<details><summary>La sessione a contesto esteso ha sbagliato meno delle passate cieche. Perché le note non la usano come arbitro?</summary>

Perché i suoi errori hanno una direzione propria, opposta a quella delle cieche: produce più irregolarità di quante ce ne siano sulla pagina (`Ygnatio`, `Compagnia`). È una fonte con un suo bias, non un giudice neutrale; e le passate cieche l'hanno corretta in due righe.
</details>

<details><summary>Perché un contesto fatto di note editoriali spinge verso l'irregolarità?</summary>

Perché le note registrano ciò che è degno di nota, cioè le eccezioni. Lette come contesto, danno l'impressione di una mano irregolare ovunque: è un errore di selezione.
</details>

<details><summary>Che cosa aggiungono i numeri del profilo («`fù` 15, `fu` 1») rispetto alla frase «il testimone alterna `fu`/`fù`»?</summary>

La frequenza e il luogo. Dicono al modello quanto deve aspettarsi l'eccezione e dove si trova, invece di suggerire un'alternanza alla pari.
</details>

### Riepilogo in cinque righe

1. Leggere è combinare ciò che l'immagine mostra con ciò che ci si aspetta; dove l'immagine è ambigua, vince l'attesa.
2. Senza contesto l'attesa è la lingua standard; con un contesto ricco sul testimone, è l'idioletto del testimone.
3. Il contesto non elimina l'errore d'attesa: ne cambia il verso.
4. Le note registrano eccezioni; come contesto insegnano ad aspettarsi eccezioni. Le frequenze e i luoghi correggono l'effetto.
5. Fonti con bias opposti valgono più di fonti ripetute: il contesto è una leva per costruirle.

## Livello 2 · Approfondito

### Il modello giocattolo, con i numeri

Nel laboratorio trovate un modello giocattolo, con numeri inventati, che riproduce questa situazione. Per ogni luogo dubbio ci sono due letture, una regolare e una irregolare. L'immagine dà a ciascuna una **verosimiglianza**: quanto è compatibile con ciò che si vede. Il contesto dà un'**attesa**, o *prior*: quanto ci si aspetta una forma irregolare. La lettura scelta è quella con il prodotto più alto.

Due luoghi:

- `Colleggio`: l'immagine favorisce la geminata, 0,7 contro 0,3;
- `Ignatio`: l'immagine è ambigua, perché in questa mano *I* e *Y* si somigliano, 0,55 per la *I* contro 0,45 per la *Y*.

E due sessioni. La cieca si aspetta forme irregolari nel 10% dei casi. La sessione a contesto esteso ha «visto» nel contesto 40 forme, di cui 30 irregolari, perché le note parlano soprattutto di irregolarità, e si aspetta forme irregolari nel 62% dei casi.

Il risultato riproduce esattamente la tabella delle note:

| | `Colleggio` | `Ignatio` |
|---|---|---|
| sessione cieca (attesa 10%) | `Collegio`, sbagliato | `Ignatio`, giusto |
| contesto esteso (attesa 62%) | `Colleggio`, giusto | `Ygnatio`, sbagliato |

Nessuna delle due sessioni è «migliore» in assoluto. Ciascuna sbaglia dove l'immagine è più debole della sua attesa.

### Dove stanno le soluzioni

Il modello giocattolo permette di provare tre rimedi, e confrontarli.

**Bilanciare il contesto.** Se il contesto della sessione informata riportasse anche le forme regolari, per esempio 15 irregolari su 40 invece di 30, l'attesa scenderebbe al 32%, e la sessione leggerebbe giusto in entrambi i luoghi. Facendo variare l'attesa da 0 a 100%, si trova che in questo esempio entrambe le letture sono giuste solo fra il 40% e il 50% circa: una finestra stretta. È ciò che il profilo prova a fare con i conteggi.

**Rendere l'immagine più chiara.** Se l'immagine di `Ignatio` fosse nitida, 0,9 contro 0,1, anche la sessione informata leggerebbe giusto. Ma attenzione all'asimmetria: anche con un'immagine nove a uno a favore di `Colleggio`, la sessione cieca arriva solo alla parità. Un'attesa forte richiede un'immagine molto forte per essere battuta. Ecco perché le forme irregolari più frequenti in italiano moderno sono quelle su cui le passate cieche sbagliano in silenzio: la regola R9 del Prompt A, «La forma attesa non è la forma scritta», è scritta proprio per spingere il modello a dare più peso all'immagine.

**Combinare fonti diverse.** È il rimedio delle note editoriali, e non richiede di trovare l'attesa perfetta: richiede fonti che sbaglino in direzioni diverse, e un editore che guardi l'originale dove si contraddicono.

### Lo stesso errore, due volte

Un ultimo dato dalle vostre note, che mostra il confine fra contesto e parametri meglio di ogni spiegazione. Lo stesso modello ha ridotto la geminata di `Colleggio` due volte nella stessa unità: al livello A leggendo l'immagine (`A-044`) e al livello B applicando la norma (`B-012`), con due prompt diversi e in sessioni separate. Le note lo descrivono così: «è la stessa attesa che agisce due volte, su due compiti diversi, verso la stessa forma standard».

Le due sessioni non condividevano niente nel contesto. Condividevano i parametri. Separare i contesti rende indipendenti le **letture**, non le **attese**: per rendere indipendenti anche quelle bisogna cambiare modello, o cambiare deliberatamente il contesto.

### Nel vostro lavoro: un'ipotesi già scritta

Il profilo del testimone chiude con un'ipotesi da verificare sul lotto 2: che il profilo abbassi la densità d'intervento nelle classi che copre, `maiuscola_minuscola_errata` (25,8 nel lotto 1) e `accentazione_errata` (9,3) in primo luogo. E aggiunge: «Se non le abbassa, lo strumento è sbagliato e lo si sa dopo un lotto invece che dopo venti».

Alla luce di questa lezione, potete precisare che cosa guardare. Non basta che il totale scenda: conviene guardare la **direzione** degli errori residui. Se il profilo funziona come un'attesa calibrata, dovrebbero diminuire le regolarizzazioni senza che compaiano irregolarità inventate. Se invece compaiono forme come `Ygnatio`, il profilo sta agendo come catalogo delle eccezioni, e la sua formulazione va rivista.

### Verifica

<details><summary>Nel modello giocattolo, perché la sessione cieca sbaglia `Colleggio` e quella informata sbaglia `Ignatio`?</summary>

Perché ciascuna sbaglia dove la sua attesa è più forte dell'immagine. La cieca si aspetta forme regolari (10% di irregolari) e l'immagine di `Colleggio`, 0,7 contro 0,3, non basta a vincere l'attesa. L'informata si aspetta forme irregolari (62%) e l'immagine ambigua di `Ignatio`, 0,55 contro 0,45, non basta a vincere la sua.
</details>

<details><summary>Separare i contesti delle passate le rende indipendenti?</summary>

Rende indipendenti le letture, perché nessuna vede l'altra; non le attese, che vengono dai parametri condivisi. Lo mostra `Colleggio` ridotto due volte dallo stesso modello in sessioni separate (`A-044`, `B-012`).
</details>

<details><summary>Che cosa guardare, nel lotto 2, per capire se il profilo funziona come un'attesa calibrata?</summary>

Oltre alla densità d'intervento, la direzione degli errori residui: dovrebbero diminuire le regolarizzazioni senza che compaiano irregolarità assenti dalla pagina.
</details>

## Livello 3 · Esperto

### La regola di Bayes, in forma additiva

Il modello giocattolo applica la regola di Bayes. Per due ipotesi, regolare (R) e irregolare (I), conviene scriverla con i rapporti di probabilità e i logaritmi:

log [P(I | immagine) / P(R | immagine)] = log [P(immagine | I) / P(immagine | R)] + log [P(I) / P(R)]

A sinistra il rapporto a posteriori; a destra la **somma** di due contributi: quello dell'immagine (il logaritmo del rapporto di verosimiglianza) e quello dell'attesa (il logaritmo del rapporto a priori). Si sceglie I se la somma è positiva.

Con i numeri del laboratorio, per `Ignatio`: il contributo dell'immagine è log(0,45 / 0,55) ≈ −0,20, a favore della *I*. Il contributo dell'attesa nella sessione cieca è log(0,1 / 0,9) ≈ −2,20, nella sessione informata log(0,62 / 0,38) ≈ +0,49. Sommando: −2,40 nel primo caso (si legge *I*), +0,29 nel secondo (si legge *Y*). La forma additiva rende evidente ciò che il livello 2 aveva trovato per tentativi: un'immagine debole aggiunge poco, e qualunque attesa più forte di quel poco decide la lettura.

Un modello di linguaggio non fa questo calcolo in modo esplicito. Ma c'è una linea di ricerca che interpreta l'apprendimento nel contesto proprio come un'inferenza bayesiana implicita: il contesto serve al modello per stimare «in che tipo di testo si trova», e quella stima orienta tutte le previsioni successive (Xie e altri, 2021). In questa lettura, la sessione a contesto esteso ha stimato «sono dentro un testo pieno di grafie irregolari», e ha previsto di conseguenza.

### Quante osservazioni valgono due passate

Il dato delle note, «Claude K1 e K2 sono una sola osservazione ripetuta», ha una forma quantitativa classica. Se si hanno n osservazioni con la stessa varianza e una correlazione ρ fra ciascuna coppia, la media vale quanto un numero **effettivo** di osservazioni indipendenti pari a

n_eff = n / (1 + (n − 1) · ρ)

Con ρ = 0 si ha n_eff = n; con ρ = 1, n_eff = 1, qualunque sia n. Due passate identiche carattere per carattere sono il caso ρ = 1: valgono una. È la ragione per cui aumentare K con lo stesso modello e lo stesso contesto aggiunge poco, e per cui una fonte con un bias diverso, cioè con errori poco o negativamente correlati, aggiunge molto. Il modulo 10 riprende questa idea nella valutazione.

### Esempi nel contesto: che cosa ne copia il modello

Un ultimo risultato utile. Min e altri (2022) hanno mostrato che, negli esempi messi in un prompt, conta molto la **distribuzione** e il **formato** degli esempi, a volte più della loro correttezza puntuale. Per voi la lezione è che un elenco di forme irregolari nel contesto comunica soprattutto una distribuzione: «qui le forme sono irregolari». È lo stesso fenomeno del catalogo delle eccezioni, visto dal lato della ricerca.

### Letture del livello 3

- Xie e altri, *An Explanation of In-context Learning as Implicit Bayesian Inference*, 2021.
- Min e altri, *Rethinking the Role of Demonstrations: What Makes In-Context Learning Work?*, 2022.
- Le vostre note editoriali, sezione «L'inversione del bias e l'indipendenza delle fonti» ([A31_note-editoriali.md](REPO:data/trascrizioni/A31_note-editoriali.md)).

## Percorso di studio guidato

| | risorsa | tempo | che cosa cercare | domanda a cui rispondere |
|---|---|---|---|---|
| 1 | Note editoriali, sezioni «Due meccanismi d'errore distinti» e «L'inversione del bias» ([A31_note-editoriali.md](REPO:data/trascrizioni/A31_note-editoriali.md)) | 30 min | le due tabelle degli errori per fonte | quale errore della sessione primaria avreste previsto, e quale no? |
| 2 | Profilo del testimone, «Come si usa questo profilo» e «Geminate, scempie, vocali» ([BCP-2-Qq-A-31.md](REPO:profili/BCP-2-Qq-A-31.md)) | 20 min | la regola d'uso e i conteggi | quali voci del profilo potrebbero agire come catalogo delle eccezioni? |
| 3 | 3Blue1Brown, *Bayes theorem, the geometry of changing beliefs* (YouTube) | 20 min | la rappresentazione geometrica di prior e verosimiglianza | come disegnereste il caso `Ignatio` con il suo metodo? |
| 4 | Xie e altri, 2021, introduzione e figura 1 | 40 min | il contesto come stima del «concetto» latente | che cosa sarebbe il concetto latente per la sessione a contesto esteso? |
| 5 | Min e altri, 2022, sezioni 4 e 5 | 40 min | quali aspetti degli esempi contano | che cosa comunica, al di là delle singole forme, un elenco di irregolarità? |

## Percorsi trasversali che passano da qui

- **Capire perché il modello regolarizza e allucina** (moduli 3 → 5 → 6 → 8): qui la regolarizzazione si rivela come caso particolare di un fenomeno più generale, l'attesa che prevale sull'immagine, che il contesto può spingere anche nel verso opposto.
- **Misurare e fidarsi** (moduli 8 → 10): stabilità non è accuratezza, e due passate identiche valgono un'osservazione; la formula di n_eff prepara la discussione del modulo 10 sull'accordo fra fonti.
- **La matematica minima** (moduli 1 → 5 → 8): la regola di Bayes in forma additiva è lo strumento più semplice per ragionare su attese e prove.

## Laboratorio 8.4 · L'attesa e l'immagine

**Che cosa vi serve**: Python 3. **Tempo**: un'ora.

### Passo 1. Eseguite il programma

Copiate il programma in `attesa.py` ed eseguitelo. Ricordate che tutti i numeri sono inventati: il programma riproduce la forma del fenomeno, non lo misura.

```python
# L'attesa e l'immagine: come il contesto sposta la lettura.
# Modello giocattolo (numeri inventati): per ogni luogo dubbio ci sono due
# letture, una "regolare" (la forma standard) e una "irregolare".
#   P(lettura | immagine, contesto) è proporzionale a P(immagine | lettura) * P(lettura | contesto)
# La verosimiglianza viene dall'immagine; il prior viene dal contesto.

def prior_irregolare(irregolari_visti, forme_viste, a=1, b=9):
    """Quanto ci si aspetta una forma irregolare dopo aver visto il contesto.
    Senza contesto vale a / (a + b) = 10%: la lingua standard domina."""
    return (a + irregolari_visti) / (a + b + forme_viste)

def leggi(luogo, p_img_regolare, p_img_irregolare, p_irr):
    v_reg = p_img_regolare * (1 - p_irr)
    v_irr = p_img_irregolare * p_irr
    post = v_irr / (v_reg + v_irr)
    scelta = luogo["irregolare"] if post > 0.5 else luogo["regolare"]
    giusto = "giusto" if scelta == luogo["testimone"] else "SBAGLIATO"
    return scelta, post, giusto

# Due luoghi di cc. 4v-5r. Che cosa "dice" l'immagine (inventato):
luoghi = [
    {"regolare": "Collegio", "irregolare": "Colleggio", "testimone": "Colleggio",
     "img": (0.3, 0.7)},     # l'immagine favorisce la geminata
    {"regolare": "Ignatio",  "irregolare": "Ygnatio",   "testimone": "Ignatio",
     "img": (0.55, 0.45)},   # I e Y si somigliano in questa mano: immagine ambigua
]

sessioni = {
    "cieca (nessun contesto)":         prior_irregolare(0, 0),
    "contesto esteso (note, profilo)": prior_irregolare(30, 40),
}

for nome, p_irr in sessioni.items():
    print(f"sessione {nome}: attesa di irregolarità {p_irr:.0%}")
    for l in luoghi:
        scelta, post, esito = leggi(l, *l["img"], p_irr)
        print(f"   {scelta:<10} P(irregolare) = {post:4.0%}   {esito}")
```

Dovete ottenere:

```
sessione cieca (nessun contesto): attesa di irregolarità 10%
   Collegio   P(irregolare) =  21%   SBAGLIATO
   Ignatio    P(irregolare) =   8%   giusto
sessione contesto esteso (note, profilo): attesa di irregolarità 62%
   Colleggio  P(irregolare) =  79%   giusto
   Ygnatio    P(irregolare) =  57%   SBAGLIATO
```

Domanda: rifate a mano il calcolo di `Collegio` nella sessione cieca.

<details><summary>Risposta</summary>

Regolare: 0,3 × 0,9 = 0,27. Irregolare: 0,7 × 0,1 = 0,07. La probabilità a posteriori dell'irregolare è 0,07 / (0,27 + 0,07) ≈ 0,21. Sotto 0,5: si sceglie `Collegio`. L'immagine favoriva la geminata più di due a uno, ma l'attesa la sfavoriva nove a uno.
</details>

### Passo 2. Guardare meglio

Rendete nitida l'immagine di `Ignatio`: cambiate `"img": (0.55, 0.45)` in `"img": (0.9, 0.1)`. Dovete ottenere:

```
sessione cieca (nessun contesto): attesa di irregolarità 10%
   Collegio   P(irregolare) =  21%   SBAGLIATO
   Ignatio    P(irregolare) =   1%   giusto
sessione contesto esteso (note, profilo): attesa di irregolarità 62%
   Colleggio  P(irregolare) =  79%   giusto
   Ignatio    P(irregolare) =  15%   giusto
```

Poi rimettete `(0.55, 0.45)` e rendete nitida l'immagine di `Colleggio`: `"img": (0.1, 0.9)`. La sessione cieca deve dare `Collegio   P(irregolare) =  50%   SBAGLIATO`. Domanda: perché un'immagine nove a uno non basta?

<details><summary>Risposta</summary>

Perché l'attesa della sessione cieca è anch'essa nove a uno, nel verso opposto: 0,1 × 0,9 = 0,09 contro 0,9 × 0,1 = 0,09. È una parità esatta, e il programma, a parità, sceglie la forma regolare. Contro un'attesa forte serve un'immagine più forte ancora: è il motivo per cui le regolarizzazioni silenziose (`segno`, `fù`, `Collegio`) resistono anche a letture ripetute.
</details>

### Passo 3. Un contesto bilanciato

Rimettete le immagini originali. Nella riga della sessione informata, cambiate `prior_irregolare(30, 40)` in `prior_irregolare(15, 40)`: il contesto riporta anche le forme regolari. Dovete ottenere:

```
sessione contesto esteso (note, profilo): attesa di irregolarità 32%
   Colleggio  P(irregolare) =  52%   giusto
   Ignatio    P(irregolare) =  28%   giusto
```

Domanda: a quale caratteristica del vostro profilo corrisponde questa modifica?

<details><summary>Risposta</summary>

Ai conteggi: «`fù` 15, `fu` 1». Un contesto che dice anche quante volte la mano scrive la forma normale abbassa l'attesa di irregolarità verso il suo valore vero. Notate però quanto è stretto il margine: `Colleggio` passa con il 52%.
</details>

### Passo 4. Cercate la finestra

Rimettete `prior_irregolare(30, 40)`. In fondo al programma aggiungete:

```python
print("\nattesa  Colleggio  Ignatio")
for p in range(0, 101, 10):
    esiti = [leggi(l, *l["img"], p / 100)[2] for l in luoghi]
    print(f"{p:>5}%  {esiti[0]:<10} {esiti[1]}")
```

Dovete ottenere, in fondo all'output:

```
attesa  Colleggio  Ignatio
    0%  SBAGLIATO  giusto
   10%  SBAGLIATO  giusto
   20%  SBAGLIATO  giusto
   30%  SBAGLIATO  giusto
   40%  giusto     giusto
   50%  giusto     giusto
   60%  giusto     SBAGLIATO
   70%  giusto     SBAGLIATO
   80%  giusto     SBAGLIATO
   90%  giusto     SBAGLIATO
  100%  giusto     SBAGLIATO
```

Domanda: che cosa vi dice questa tabella sulla possibilità di trovare «il contesto giusto» una volta per tutte?

<details><summary>Risposta</summary>

Che non esiste un'attesa giusta per tutti i luoghi: esiste, se esiste, una finestra stretta che dipende da quanto è nitida ciascuna immagine. A 30% siamo in parità su `Colleggio`, dal 60% in su si sbaglia `Ignatio`. Con un terzo luogo ancora più ambiguo la finestra potrebbe chiudersi del tutto. Per questo la soluzione robusta non è calibrare un solo contesto, ma combinare fonti con attese diverse e far decidere l'originale dove si contraddicono.
</details>

### Passo 5. Dichiarare il contesto come una fonte

Ultimo passo, senza codice. Scrivete, per la sessione primaria del lotto 2, la sua «dichiarazione di fonte», come la scrivereste per un testimone: che cosa aveva in contesto, in quale direzione ci si aspetta che sbagli, quali luoghi vanno controllati con più cura. Confrontatela con la riga `Fonti` del foglio PARAMETRI del log.

<details><summary>Che cosa dovrebbe contenere</summary>

Il contenuto del contesto (protocollo, norme emergenti, unità precedenti, profilo); la direzione attesa del bias (verso l'idioletto: irregolarità assenti dalla pagina, come `Ygnatio`); i luoghi a rischio (immagini ambigue su lettere simili, maiuscole oscillanti come `Compagnia`/`compagnia`); e la regola d'uso: concorre con le passate cieche, non le arbitra. La riga `Fonti` del foglio PARAMETRI dice già che la sessione primaria ha un bias proprio; la vostra dichiarazione ne specifica il verso.
</details>
