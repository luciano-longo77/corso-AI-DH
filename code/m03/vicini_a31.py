# I vicini distribuzionali sul testo vero: la diplomatica di A 31 (frontespizio-c. 5r).
# Uso: python3 vicini_a31.py percorso/di/data/trascrizioni/A31_diplomatica.md
import math, re, sys
from collections import Counter, defaultdict

FINESTRA = 2
t = open(sys.argv[1], encoding="utf-8").read()
t = t[t.index("**(frontespizio)**"):]                        # salta l'intestazione del file
t = re.sub(r"\*\*\(.*?\)\*\*|<richiamo:[^>]*>|//|\*", " ", t)  # sigle di carta, richiami, marcatori
t = t.replace("/", "")                                       # i cambi di riga: ricompone le parole spezzate
parole = re.findall(r"[a-zàèéìòóù']+", t.lower())
parole = [p for w in parole for p in w.split("'") if p]      # l'apostrofo separa le parole
occorrenze = Counter(parole)
print(len(parole), "parole,", len(occorrenze), "forme diverse")

vettori = defaultdict(Counter)
for i, w in enumerate(parole):
    for j in range(max(0, i - FINESTRA), min(len(parole), i + FINESTRA + 1)):
        if j != i:
            vettori[w][parole[j]] += 1

def coseno(a, b):
    va, vb = vettori[a], vettori[b]
    p = sum(va[k] * vb[k] for k in va)
    return p / (math.sqrt(sum(v * v for v in va.values())) * math.sqrt(sum(v * v for v in vb.values())))

def vicini(w, k=4):
    altri = sorted((q for q in vettori if q != w), key=lambda q: -coseno(w, q))
    return [(q, round(coseno(w, q), 2)) for q in altri[:k]]

for w in ["giesù", "gesù", "fù", "fu", "hauea", "monasterio"]:
    print(f"{w:11s} {occorrenze[w]:2d} occ.  vicini: {vicini(w)}")
