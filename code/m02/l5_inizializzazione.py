# Un segnale attraversa 20 strati larghi 100 neuroni (ReLU), con pesi casuali.
# Guardiamo quanto è "grande" il segnale (radice della media dei quadrati) strato per strato,
# al variare della scala dei pesi iniziali, e con la normalizzazione.
import math, random
random.seed(0)
N, STRATI = 100, 20
x0 = [random.gauss(0, 1) for _ in range(N)]
rms = lambda v: math.sqrt(sum(a * a for a in v) / len(v))

def normalizza(v):
    m = sum(v) / len(v)
    s = math.sqrt(sum((a - m) ** 2 for a in v) / len(v)) + 1e-5
    return [(a - m) / s for a in v]

def attraversa(scala, norm=False):
    random.seed(1)
    h, misure = x0, []
    for k in range(1, STRATI + 1):
        W = [[random.gauss(0, scala) for _ in range(N)] for _ in range(N)]
        h = [max(0.0, sum(w * a for w, a in zip(riga, h))) for riga in W]
        if norm:
            h = normalizza(h)
        if k in (1, 5, 10, 20):
            misure.append(rms(h))
    return misure

print("scala dei pesi            strato 1   strato 5  strato 10  strato 20")
for nome, scala, norm in (("0,05 (troppo piccola)", 0.05, False),
                          (f"radice di 2/N = {math.sqrt(2 / N):.3f}", math.sqrt(2 / N), False),
                          ("0,3 (troppo grande)", 0.3, False),
                          ("0,3 con normalizzazione", 0.3, True)):
    print(f"{nome:24s}" + "".join(f"{m:11.3g}" for m in attraversa(scala, norm)))
