# Evidenza visiva contro attesa linguistica: un modello giocattolo.
# Per ogni candidato il logit è la somma di due contributi:
#   nitidezza x punteggio visivo  +  punteggio linguistico (l'attesa, il "prior").
# Tutti i numeri sono costruiti per l'esercizio, non misurati su un modello.
import math

def softmax(z):
    m = max(z.values())
    e = {k: math.exp(v - m) for k, v in z.items()}
    s = sum(e.values())
    return {k: v / s for k, v in e.items()}

def leggi(visivo, linguistico, nitidezza):
    z = {k: nitidezza * visivo[k] + linguistico[k] for k in visivo}
    return softmax(z)

# c. 4r: il manoscritto ha «segne»; l'italiano si aspetta «segno».
visivo = {"segne": 2.0, "segno": 0.0}       # l'immagine favorisce «segne»
lingua = {"segne": 0.0, "segno": 3.0}       # la lingua favorisce «segno»

print("nitidezza  p(segne)  p(segno)   il greedy scrive")
for nitidezza in (0.5, 1.0, 1.5, 2.0, 3.0):
    p = leggi(visivo, lingua, nitidezza)
    print(f"{nitidezza:9.1f}  {p['segne']:8.2f}  {p['segno']:8.2f}   {max(p, key=p.get)}")
