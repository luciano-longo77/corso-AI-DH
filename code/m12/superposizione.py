# Superposizione in miniatura: n "concetti" rappresentati in uno spazio di sole 2 dimensioni.
# Uso: python3 superposizione.py [n] [b]     (default: n = 5, b = -0.3)
# Ogni concetto è una direzione (vertici di un poligono regolare). Se i concetti sono rari
# (pochi attivi insieme) si ricostruiscono quasi bene; se sono frequenti, interferiscono.
import math, random, sys

n = int(sys.argv[1]) if len(sys.argv) > 1 else 5
b = float(sys.argv[2]) if len(sys.argv) > 2 else -0.3
d = 2
W = [(math.cos(2 * math.pi * i / n), math.sin(2 * math.pi * i / n)) for i in range(n)]
nomi = ["abbreviazione", "richiamo", "maiuscola", "latinismo", "cassatura",
        "accento", "geminata", "titulus", "et", "h"][:n]

def codifica(x):            # n valori -> 2 numeri: h = Σ xᵢ·wᵢ
    return [sum(x[i] * W[i][k] for i in range(n)) for k in range(d)]

def decodifica(h):          # 2 numeri -> n valori: x̂ᵢ = ReLU(wᵢ·h + b)
    return [max(0.0, W[i][0] * h[0] + W[i][1] * h[1] + b) for i in range(n)]

print(f"n = {n} concetti in d = {d} dimensioni, soglia b = {b}")
print("interferenza con 'abbreviazione' (prodotto scalare):")
for i in range(1, n):
    print(f"  {nomi[i]:<9} {W[0][0]*W[i][0] + W[0][1]*W[i][1]:+.2f}")

print("neurone 1 (prima coordinata): quanto risponde a ciascun concetto")
print("  " + "  ".join(f"{nomi[i]} {W[i][0]:+.2f}" for i in range(n)))

random.seed(3)
for p in (0.1, 0.5):        # probabilità che ciascun concetto sia attivo
    errore = 0.0
    for _ in range(2000):
        x = [1.0 if random.random() < p else 0.0 for _ in range(n)]
        xh = decodifica(codifica(x))
        errore += sum((a - c) ** 2 for a, c in zip(x, xh)) / n
    print(f"concetti attivi con prob. {p}: errore medio di ricostruzione {errore/2000:.3f}")

x = [1.0] + [0.0] * (n - 1)
print("solo 'abbreviazione' attivo ->", [round(v, 2) for v in decodifica(codifica(x))])
