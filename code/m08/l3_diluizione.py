# Quanta attenzione riceve l'informazione giusta quando il contesto si riempie.
# Una sola chiave "giusta" (punteggio s) e n chiavi di contorno (punteggio d):
# la softmax dà alla chiave giusta il peso e^s / (e^s + n * e^d).
import math, random, sys
from pathlib import Path

def peso_ago(s, d, n):
    return math.exp(s) / (math.exp(s) + n * math.exp(d))

print("peso della riga giusta, con distanza di punteggio s - d")
print(f"{'righe di contorno':>18} {'s-d = 3':>9} {'s-d = 1':>9}")
for n in [10, 100, 1_000, 10_000, 100_000]:
    print(f"{n:>18} {peso_ago(3, 0, n):>9.2%} {peso_ago(1, 0, n):>9.2%}")

# Conflitto: due enunciati che rispondono alla stessa domanda in modo opposto.
# Con punteggi vicini, l'attenzione si divide quasi a metà.
regole = {"§ 1: non cambiare la qualità di una vocale": 2.1,
          "tabella N4: perficione -> perfezione": 2.0}
z = sum(math.exp(v) for v in regole.values())
print("\nconflitto fra due enunciati:")
for r, v in regole.items():
    print(f"  {math.exp(v) / z:5.1%}  {r}")

# Un "pagliaio" da incollare in una chat vera: una decisione fra molte righe di routine.
def pagliaio(righe, posizione, seme=1):
    random.seed(seme)
    carte = ["c. 3v", "c. 4r", "c. 4v", "c. 5r"]
    testo = [f"riga {i + 1}: {random.choice(carte)}, r. {random.randint(1, 18)}, "
             f"nessuna divergenza fra le passate" for i in range(righe)]
    testo[posizione] = (f"riga {posizione + 1}: DECISIONE dell'editore: a c. 4r r. 10 "
                        f"si conserva «segne», forma del testimone")
    return "\n".join(testo)

esempio = pagliaio(9, 4)
print("\n" + esempio)

# Con una cartella come argomento, scrive tre pagliai da 2000 righe:
# la decisione all'inizio, a metà, alla fine.
if len(sys.argv) > 1:
    cartella = Path(sys.argv[1])
    for nome, pos in [("inizio", 10), ("mezzo", 1000), ("fine", 1990)]:
        f = cartella / f"pagliaio_{nome}.txt"
        f.write_text(pagliaio(2000, pos), encoding="utf-8")
        print(f"scritto {f.name}: {len(f.read_text(encoding='utf-8').split())} parole, decisione alla riga {pos + 1}")
