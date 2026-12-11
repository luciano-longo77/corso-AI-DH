# Accordo fra due lettori: accordo grezzo, kappa di Cohen, e la sua incertezza.
# Dati COSTRUITI: 40 "punti critici" classificati da due lettori
# (C = conserva, K = correggi, D = dubbio).
import random
from collections import Counter

A = list("CCCCCCCCCCCCCCCCCCCCCCCKKKKKKKKKDDDDDDDD")
B = list("CCCCCCCCCCCCCCCCCCCCCKKKKKKKKKKKDDDDDCDK")

def kappa(x, y):
    n = len(x)
    po = sum(a == b for a, b in zip(x, y)) / n                 # accordo osservato
    cx, cy = Counter(x), Counter(y)
    pe = sum(cx[c] / n * cy[c] / n for c in set(x) | set(y))   # atteso per caso
    return po, pe, (po - pe) / (1 - pe)

po, pe, k = kappa(A, B)
print(f"40 punti critici: accordo {po:.3f}, atteso per caso {pe:.3f}, kappa {k:.3f}")

# Incertezza del kappa: bootstrap sulle coppie di giudizi
random.seed(11)
coppie = list(zip(A, B))
stime = []
for _ in range(5000):
    c = [random.choice(coppie) for _ in coppie]
    stime.append(kappa([a for a, _ in c], [b for _, b in c])[2])
stime.sort()
print(f"kappa, intervallo al 95%: {stime[124]:.2f} - {stime[4874]:.2f}")

# Il paradosso: 200 parole qualsiasi, quasi tutte "C"; i due lettori
# concordano sul 92% ma sui pochi casi rari non si trovano quasi mai.
A2 = ["C"] * 182 + ["K"] * 8 + ["C"] * 8 + ["K"] * 2
B2 = ["C"] * 182 + ["C"] * 8 + ["K"] * 8 + ["K"] * 2
po, pe, k = kappa(A2, B2)
print(f"200 parole qualsiasi: accordo {po:.3f}, atteso per caso {pe:.3f}, kappa {k:.3f}")

# PASSO 5: calibrare un giudice. Per ciascuna di 12 coppie di trascrizioni
# si annota quale versione preferisce l'editore (1 o 2) e quale il giudice,
# con le versioni presentate nei due ordini. Dati COSTRUITI.
editore         = list("121121212112")
giudice_ordine1 = list("111211211112")   # versione 1 mostrata per prima
giudice_ordine2 = list("121222222122")   # stesse coppie, versioni scambiate
                                         # (già riportate alla numerazione originale)
coerenti = [i for i in range(12) if giudice_ordine1[i] == giudice_ordine2[i]]
print(f"giudizi coerenti nei due ordini: {len(coerenti)} su 12")
po, pe, k = kappa(editore, giudice_ordine1)
print(f"editore contro giudice, solo ordine 1: kappa {k:.2f}")
po, pe, k = kappa([editore[i] for i in coerenti], [giudice_ordine1[i] for i in coerenti])
print(f"editore contro giudice, solo giudizi coerenti: kappa {k:.2f} su {len(coerenti)} coppie")
