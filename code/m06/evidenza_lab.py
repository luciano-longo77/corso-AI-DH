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

# Passo 3: il profilo del testimone entra nel contesto e sposta l'attesa.
lingua_profilo = {"segne": 1.5, "segno": 3.0}
p = leggi(visivo, lingua_profilo, 1.0)
print(f"\ncon il profilo, nitidezza 1.0: p(segne) = {p['segne']:.2f}")

# Passo 4: c. 4v, il manoscritto ha «Ignatio». Sessione cieca e sessione
# a contesto esteso, che si aspetta le grafie irregolari del testimone.
visivo_i = {"Ignatio": 1.5, "Ygnatio": 0.0}
cieca    = {"Ignatio": 0.5, "Ygnatio": 0.0}
estesa   = {"Ignatio": 0.0, "Ygnatio": 2.0}
for nome, lingua_i in (("cieca", cieca), ("contesto esteso", estesa)):
    p = leggi(visivo_i, lingua_i, 1.0)
    print(f"sessione {nome:<16} p(Ignatio) = {p['Ignatio']:.2f}  scrive {max(p, key=p.get)}")
