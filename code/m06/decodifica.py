# Generare un token alla volta: greedy, campionamento, ricerca a fascio.
# Il "modello" è una tabella costruita a mano: per ogni contesto (le ultime
# parole scritte) dà le probabilità della parola successiva. Un LLM vero
# calcola queste probabilità con il transformer, ma il ciclo è identico.
import random, math

modello = {
    ("<inizio>",):          {"E": 0.50, "Et": 0.40, "Hor": 0.10},
    ("<inizio>", "E"):      {"così": 0.50, "quando": 0.25, "poi": 0.25},
    ("<inizio>", "Et"):     {"così": 0.90, "quando": 0.05, "poi": 0.05},
    ("<inizio>", "Hor"):    {"così": 1.00},
    ("E", "così"):          {"l'anima": 0.70, "l'alma": 0.30},
    ("Et", "così"):         {"l'anima": 0.60, "l'alma": 0.40},
    ("Hor", "così"):        {"l'anima": 1.00},
    ("E", "quando"):        {"l'anima": 1.00},
    ("E", "poi"):           {"l'anima": 1.00},
    ("Et", "quando"):       {"l'anima": 1.00},
    ("Et", "poi"):          {"l'anima": 1.00},
}
LUNGHEZZA = 3

def distribuzione(testo):
    contesto = tuple(testo[-2:])           # il modello guarda le ultime due parole
    return modello[contesto]

def greedy():
    testo = ["<inizio>"]
    for _ in range(LUNGHEZZA):
        p = distribuzione(testo)
        testo.append(max(p, key=p.get))    # sempre il favorito
    return testo[1:]

def campiona(rng):
    testo = ["<inizio>"]
    for _ in range(LUNGHEZZA):
        p = distribuzione(testo)
        r, cum = rng.random(), 0.0
        for parola, prob in p.items():
            cum += prob
            if r < cum:
                break
        testo.append(parola)
    return testo[1:]

def probabilita(seq):
    testo, prob = ["<inizio>"], 1.0
    for parola in seq:
        prob *= distribuzione(testo)[parola]
        testo.append(parola)
    return prob

def tutte():                               # elenca tutte le sequenze possibili
    sequenze = [["<inizio>"]]
    for _ in range(LUNGHEZZA):
        sequenze = [s + [w] for s in sequenze for w in distribuzione(s)]
    return [s[1:] for s in sequenze]

g = greedy()
print("greedy:   ", " ".join(g), f"  p = {probabilita(g):.3f}")
migliore = max(tutte(), key=probabilita)
print("migliore: ", " ".join(migliore), f"  p = {probabilita(migliore):.3f}")

rng = random.Random(7)
print("\ncinque generazioni per campionamento:")
for _ in range(5):
    s = campiona(rng)
    print("  ", " ".join(s), f"  p = {probabilita(s):.3f}")
