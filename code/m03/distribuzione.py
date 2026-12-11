# L'ipotesi distribuzionale in miniatura: ogni parola è descritta dalle parole che le
# stanno vicino. Mini-corpus COSTRUITO per l'esercizio (non è testo di A 31):
# forme antiche e moderne messe in contesti simili.
import math
from collections import Counter, defaultdict

FINESTRA = 2      # quante parole a sinistra e a destra contano come "vicine"

frasi = """la madre hauea gran deuotione alla vergine
la madre aveva gran devozione alla vergine
il padre hauea molta cura della casa
il padre aveva molta cura della casa
la monaca faceua oratione nella chiesa
la monaca faceva orazione nella chiesa
la città di palermo diede onori al padre
la città di messina diede onori alla madre""".split("\n")

vettori = defaultdict(Counter)
for f in frasi:
    p = f.split()
    for i, w in enumerate(p):
        for j in range(max(0, i - FINESTRA), min(len(p), i + FINESTRA + 1)):
            if j != i:
                vettori[w][p[j]] += 1          # conta i vicini entro la finestra

def coseno(a, b):
    va, vb = vettori[a], vettori[b]
    prodotto = sum(va[k] * vb[k] for k in va)
    norma = math.sqrt(sum(v * v for v in va.values())) * math.sqrt(sum(v * v for v in vb.values()))
    return prodotto / norma

print("vettore di 'hauea':", dict(vettori["hauea"]))
print("vettore di 'aveva':", dict(vettori["aveva"]))
print()
for a, b in [("hauea", "aveva"), ("oratione", "orazione"), ("palermo", "messina"),
             ("hauea", "palermo"), ("madre", "padre"), ("oratione", "casa")]:
    print(f"{a:9s} ~ {b:9s} coseno = {coseno(a, b):.2f}")

def vicini(parola, k=3):
    punti = [(coseno(parola, q), q) for q in vettori if q != parola]
    return [(q, round(s, 2)) for s, q in sorted(punti, reverse=True)[:k]]

print()
for p in ["hauea", "deuotione", "madre"]:
    print(f"vicini di {p:9s}:", vicini(p))
