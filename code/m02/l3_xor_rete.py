# Una rete 2-H-1 impara lo XOR. Poi guardiamo che cosa calcola lo strato nascosto.
import math, random
SEME, H, PASSO, EPOCHE = 0, 3, 0.5, 10000
random.seed(SEME)
dati = [((0, 0), 0), ((0, 1), 1), ((1, 0), 1), ((1, 1), 0)]
sig = lambda z: 1 / (1 + math.exp(-z))

W1 = [[random.uniform(-1, 1) for _ in range(2)] for _ in range(H)]
b1 = [0.0] * H
W2 = [random.uniform(-1, 1) for _ in range(H)]
b2 = 0.0

def avanti(x):
    h = [sig(W1[j][0] * x[0] + W1[j][1] * x[1] + b1[j]) for j in range(H)]
    y = sig(sum(W2[j] * h[j] for j in range(H)) + b2)
    return h, y

for epoca in range(EPOCHE + 1):
    perdita = 0
    for x, t in dati:
        h, y = avanti(x)
        perdita += (y - t) ** 2
        dy = 2 * (y - t) * y * (1 - y)
        dh = [dy * W2[j] * h[j] * (1 - h[j]) for j in range(H)]
        for j in range(H):
            W2[j] -= PASSO * dy * h[j]
            W1[j][0] -= PASSO * dh[j] * x[0]
            W1[j][1] -= PASSO * dh[j] * x[1]
            b1[j] -= PASSO * dh[j]
        b2 -= PASSO * dy
    if epoca in (0, 1000, 3000, EPOCHE):
        print(f"epoca {epoca:5d}  perdita {perdita:.4f}")

print("\ningresso  atteso  rete   strato nascosto")
for x, t in dati:
    h, y = avanti(x)
    print(f"{str(x):9s} {t:4d}   {y:5.3f}  {[round(v, 2) for v in h]}")
