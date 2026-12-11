# Temperatura, top-k e top-p su quattro candidati per la prima parola della riga
# «Et così l'anima entra nel primo appartamento».
# I logit sono costruiti per l'esercizio: il modello preferisce «e» a «et».
import math, random

logit = {"e": 2.9, "et": 2.3, "ed": 1.8, "&": 1.0}

def softmax(z, T=1.0):
    m = max(v / T for v in z.values())        # sottrarre il massimo evita overflow
    e = {k: math.exp(v / T - m) for k, v in z.items()}
    s = sum(e.values())
    return {k: v / s for k, v in e.items()}

def filtra(p, top_k=None, top_p=None):
    ordinati = sorted(p.items(), key=lambda kv: -kv[1])
    if top_k:
        ordinati = ordinati[:top_k]
    if top_p:
        tenuti, cum = [], 0.0
        for k, v in ordinati:
            tenuti.append((k, v)); cum += v
            if cum >= top_p:
                break
        ordinati = tenuti
    s = sum(v for _, v in ordinati)
    return {k: v / s for k, v in ordinati}   # rinormalizza: la somma torna 1

def campiona(p, rng):
    r, cum = rng.random(), 0.0
    for k, v in p.items():
        cum += v
        if r < cum:
            return k
    return k

prove = [(0.3, None, None), (0.7, None, None), (1.0, None, None), (1.5, None, None),
         (1.0, 2, None), (1.0, None, 0.8)]
rng = random.Random(42)
for T, k, tp in prove:
    p = filtra(softmax(logit, T), k, tp)
    conta = {t: 0 for t in logit}
    for _ in range(1000):
        conta[campiona(p, rng)] += 1
    probs = "  ".join(f"{t}:{v:.2f}" for t, v in p.items())
    print(f"T={T:<4} top_k={str(k):<4} top_p={str(tp):<4} | {probs:<34}| 'et' {conta['et']:4d} su 1000")

# Passo 4: dove taglia top-p
for soglia in (0.49, 0.50):
    p = filtra(softmax(logit, 1.0), top_p=soglia)
    print(f"top_p={soglia}: " + "  ".join(f"{t}:{v:.2f}" for t, v in p.items()))

# Passo 5: min-p, una soglia relativa al favorito
def min_p(p, soglia):
    massimo = max(p.values())
    tenuti = {k: v for k, v in p.items() if v >= soglia * massimo}
    s = sum(tenuti.values())
    return {k: v / s for k, v in tenuti.items()}

for T in (1.0, 3.0):
    a = min_p(softmax(logit, T), 0.3)
    b = filtra(softmax(logit, T), top_p=0.8)
    print(f"T={T}  min_p=0.3: " + "  ".join(f"{t}:{v:.2f}" for t, v in a.items())
          + "   |  top_p=0.8: " + "  ".join(f"{t}:{v:.2f}" for t, v in b.items()))
