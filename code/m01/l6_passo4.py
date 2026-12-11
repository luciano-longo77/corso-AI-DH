# Che cosa si porta dietro un modello: una lettura giocattolo.
# Il modello sceglie fra due forme combinando due cose:
#   - l'evidenza dell'immagine: quanto ciascuna forma è compatibile con i tratti visti
#   - l'attesa: quanto spesso ha visto ciascuna forma nei suoi dati di addestramento
# Il corpus "moderno" qui sotto è COSTRUITO per l'esercizio.
import re, sys

moderno = """
Fu un segno dei tempi. Il collegio fu fondato nel secolo scorso e fu subito
un segno di rinnovamento. La messa fu celebrata nella chiesa del collegio.
Dopo la messa il rettore parlò della perfezione cristiana come di un segno
di maturità. Ogni domenica c'era la messa delle undici. Il collegio fu
chiuso dopo la guerra e la messa non fu più celebrata. Fu un segno anche
questo. La perfezione non è di questo mondo, disse, ma la messa resta un
segno di speranza. Il segno della croce, la messa, il collegio: fu tutto.
"""

def conta(testo):
    conteggi = {}
    for parola in re.findall(r"[a-zàèéìòù]+", testo.lower()):
        conteggi[parola] = conteggi.get(parola, 0) + 1
    return conteggi

def leggi(evidenza, conteggi):
    # evidenza: {forma: compatibilità con l'immagine}
    # attesa: frequenza nel corpus, con +1 perché nessuna forma abbia probabilità zero
    attesa = {f: conteggi.get(f, 0) + 1 for f in evidenza}
    punteggio = {f: evidenza[f] * attesa[f] for f in evidenza}
    tot = sum(punteggio.values())
    return {f: punteggio[f] / tot for f in evidenza}

casi = [  # l'immagine favorisce la prima forma, che è quella del testimone
    {"segne": 0.7, "segno": 0.3},
    {"mesa": 0.7, "messa": 0.3},
    {"fu": 0.7, "fù": 0.3},
]

conteggi = {}                 # nessuna attesa: decide solo l'immagine
for evidenza in casi:
    post = leggi(evidenza, conteggi)
    scelta = max(post, key=post.get)
    dettagli = "  ".join(f"{f} {p:.0%}" for f, p in post.items())
    print(f"{dettagli:28s} -> il modello scrive: {scelta}")
