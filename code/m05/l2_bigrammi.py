# Un modello a bigrammi di caratteri: impara P(carattere successivo | carattere corrente)
# contando, in un brano di A 31 (c. 1r-1v, minuscolo, senza barre), e misura la perplessita'.
import math
from collections import Counter, defaultdict

addestramento = ("nacque questa venerabil madre nella città di palermo in giorno di vennerdì "
    "alli 13 di maggio festa di santa restituta l'anno 1534 suo padre si chiamò gio luigi riggio "
    "e fù di nobil sangue come anche la madre che si chiamaua giouanna d'afflitto nel battesimo "
    "si chiamò giulia e fù alleuata nel tempo della sua fanciullezza con gran cura del timor di dio")
prove = [("già visto", "e fù di nobil sangue come anche la madre"),
         ("nuovo, stesso testimone", "diede segne della futura santità che dio ci hauea di dare"),
         ("nuovo, italiano moderno", "il modello calcola la probabilità del token successivo")]

alfabeto = sorted(set(addestramento + "".join(t for _, t in prove)))
conteggi = defaultdict(Counter)
for a, b in zip(addestramento, addestramento[1:]):
    conteggi[a][b] += 1

def prob(a, b, alfa=0.1):
    # lisciatura additiva: nessuna coppia ha probabilita' zero
    c = conteggi[a]
    return (c[b] + alfa) / (sum(c.values()) + alfa * len(alfabeto))

def entropia_incrociata(testo):
    # media di -log2 P(carattere vero): bit per carattere
    coppie = list(zip(testo, testo[1:]))
    return sum(-math.log2(prob(a, b)) for a, b in coppie) / len(coppie)

print(f"caratteri di addestramento: {len(addestramento)}, alfabeto: {len(alfabeto)} simboli\n")
for nome, t in prove:
    h = entropia_incrociata(t)
    print(f"{nome:26s} entropia incrociata {h:.2f} bit/car  perplessità {2**h:5.2f}")

print()
for c in "qh":
    print(f"dopo '{c}' il modello si aspetta:",
          ", ".join(f"'{b}' {prob(c, b):.0%}" for b, _ in conteggi[c].most_common(3)))
