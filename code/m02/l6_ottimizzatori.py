# Tre modi di scendere: discesa semplice, momento, Adam.
# Stessi dati costruiti del modulo 1: minuti di lavoro in funzione delle righe di una carta.
import math, random
random.seed(1)
dati = [(x, 2.0 * x + 5.0 + random.gauss(0, 2)) for x in range(10, 40, 2)]
n = len(dati)

def perdita(w, b):
    return sum((w * x + b - y) ** 2 for x, y in dati) / n

def gradiente(w, b):
    gw = sum(2 * (w * x + b - y) * x for x, y in dati) / n
    gb = sum(2 * (w * x + b - y) for x, y in dati) / n
    return gw, gb

def discesa(passo, epoche):
    w = b = 0.0
    for _ in range(epoche):
        gw, gb = gradiente(w, b)
        w, b = w - passo * gw, b - passo * gb
    return w, b

def momento(passo, epoche, beta):
    w = b = vw = vb = 0.0
    for _ in range(epoche):
        gw, gb = gradiente(w, b)
        vw, vb = beta * vw + gw, beta * vb + gb     # la "velocità" accumula i passi
        w, b = w - passo * vw, b - passo * vb
    return w, b

def adam(passo, epoche, b1=0.9, b2=0.999, eps=1e-8):
    w = b = 0.0
    m = [0.0, 0.0]; v = [0.0, 0.0]
    for k in range(1, epoche + 1):
        g = gradiente(w, b)
        for i in range(2):
            m[i] = b1 * m[i] + (1 - b1) * g[i]          # direzione media
            v[i] = b2 * v[i] + (1 - b2) * g[i] ** 2     # variabilità
        mh = [mi / (1 - b1 ** k) for mi in m]           # correzione per l'avvio da zero
        vh = [vi / (1 - b2 ** k) for vi in v]
        w -= passo * mh[0] / (math.sqrt(vh[0]) + eps)
        b -= passo * mh[1] / (math.sqrt(vh[1]) + eps)
    return w, b

print("metodo                       epoche       w        b    perdita")
for epoche in (100, 1000, 5000):
    for nome, f in (("discesa semplice, passo 0,001", lambda e: discesa(0.001, e)),
                    ("momento 0,99, passo 0,0001", lambda e: momento(0.0001, e, 0.99)),
                    ("Adam, passo 0,1", lambda e: adam(0.1, e))):
        w, b = f(epoche)
        print(f"{nome:29s} {epoche:6d}  {w:7.3f}  {b:7.3f}  {perdita(w, b):8.3f}")

# Per confronto: la retta migliore, calcolata con la formula chiusa dei minimi quadrati
mx = sum(x for x, _ in dati) / n; my = sum(y for _, y in dati) / n
w = sum((x - mx) * (y - my) for x, y in dati) / sum((x - mx) ** 2 for x, _ in dati)
print(f"retta migliore (formula chiusa)      {w:7.3f}  {my - w * mx:7.3f}  {perdita(w, my - w * mx):8.3f}")
