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

# Passo 3: normalizzare l'ingresso. Righe espresse come distanza dalla media,
# in unità di deviazione standard.
mx = sum(x for x, _ in carte) / n
sx = math.sqrt(sum((x - mx) ** 2 for x, _ in carte) / n)
carte_norm = [((x - mx) / sx, y) for x, y in carte]
for passo in [0.1, 0.5, 0.9]:
    w, b, p = addestra(passo, 50, carte_norm)
    print(f"normalizzate, passo {passo}: dopo 50 passi w={w:7.3f}  b={b:7.3f}  perdita={p:6.3f}")
print(f"in minuti a riga: {w / sx:.3f}; fissi: {b - w * mx / sx:.3f}")

# Passo 4: discesa stocastica. Ogni aggiornamento guarda un lotto di 2 carte.
import random
random.seed(0)
w, b, passo = 0.0, 0.0, 0.5
for epoca in range(1, 31):
    random.shuffle(carte_norm)
    for i in range(0, len(carte_norm), 2):         # 4 lotti da 2 carte
        lotto = carte_norm[i:i + 2]
        gw = sum(2 * (w * x + b - y) * x for x, y in lotto) / len(lotto)
        gb = sum(2 * (w * x + b - y) for x, y in lotto) / len(lotto)
        w, b = w - passo * gw, b - passo * gb
    if epoca in (1, 2, 5, 10, 20, 30):
        print(f"epoca {epoca:2d} (aggiornamenti {4 * epoca:3d}): perdita su tutte le carte {perdita(w, b, carte_norm):7.3f}")
