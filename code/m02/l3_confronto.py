# Perdita finale della rete XOR al variare dei neuroni nascosti (H) e del seme.
import math, random
sig = lambda z: 1 / (1 + math.exp(-z))
dati = [((0, 0), 0), ((0, 1), 1), ((1, 0), 1), ((1, 1), 0)]

def addestra(H, seme, passo=0.5, epoche=10000):
    random.seed(seme)
    W1 = [[random.uniform(-1, 1) for _ in range(2)] for _ in range(H)]
    b1 = [0.0] * H
    W2 = [random.uniform(-1, 1) for _ in range(H)]
    b2 = 0.0
    for _ in range(epoche):
        perdita = 0
        for x, t in dati:
            h = [sig(W1[j][0]*x[0] + W1[j][1]*x[1] + b1[j]) for j in range(H)]
            y = sig(sum(W2[j]*h[j] for j in range(H)) + b2)
            perdita += (y - t) ** 2
            dy = 2 * (y - t) * y * (1 - y)
            dh = [dy * W2[j] * h[j] * (1 - h[j]) for j in range(H)]
            for j in range(H):
                W2[j] -= passo * dy * h[j]
                W1[j][0] -= passo * dh[j] * x[0]; W1[j][1] -= passo * dh[j] * x[1]
                b1[j] -= passo * dh[j]
            b2 -= passo * dy
    return perdita

for H in (1, 2, 3, 8):
    print(f"H={H}  parametri={4*H+1:3d}  perdita finale per i semi 0-3:",
          "  ".join(f"{addestra(H, s):.4f}" for s in range(4)))
