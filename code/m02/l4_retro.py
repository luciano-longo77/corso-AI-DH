# Retropropagazione a mano su una rete minima, e verifica con le differenze finite.
# Rete: x -> h = sig(w1*x + b1) -> y = sig(w2*h + b2) -> perdita L = (y - t)^2
import math
sig = lambda z: 1 / (1 + math.exp(-z))
x, t = 1.0, 1.0
p = {"w1": 0.5, "b1": 0.0, "w2": 0.5, "b2": 0.0}

def avanti(p):
    h = sig(p["w1"] * x + p["b1"])
    y = sig(p["w2"] * h + p["b2"])
    return h, y, (y - t) ** 2

# 1. Passaggio in avanti: si conservano i valori intermedi
h, y, L = avanti(p)
print(f"avanti:    h = {h:.4f}   y = {y:.4f}   perdita = {L:.4f}")

# 2. Passaggio all'indietro: ogni strato riceve il suo "delta" da quello sopra
d2 = 2 * (y - t) * y * (1 - y)          # dL/dz2
d1 = d2 * p["w2"] * h * (1 - h)          # dL/dz1, riusa d2
grad = {"w2": d2 * h, "b2": d2, "w1": d1 * x, "b1": d1}
print(f"indietro:  delta2 = {d2:.4f}   delta1 = {d1:.4f}")

# 3. Controllo: muovo di pochissimo ogni parametro e guardo la perdita
eps = 1e-6
print("\nparametro  retropropagazione  differenze finite")
for nome in ("w2", "b2", "w1", "b1"):
    piu = dict(p); piu[nome] += eps
    meno = dict(p); meno[nome] -= eps
    stima = (avanti(piu)[2] - avanti(meno)[2]) / (2 * eps)
    print(f"{nome:9s}  {grad[nome]:17.6f}  {stima:17.6f}")

# 4. Un passo di discesa del gradiente
passo = 1.0
nuovi = {k: v - passo * grad[k] for k, v in p.items()}
print(f"\ndopo un passo: perdita {avanti(nuovi)[2]:.4f} (prima {L:.4f})")
