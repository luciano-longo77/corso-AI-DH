# Entropia incrociata su un caso vero: nel tratto frontespizio-c. 5r di A 31
# il profilo del testimone conta 15 occorrenze di "fù" e 1 di "fu".
import math
osservate = ["fù"] * 15 + ["fu"]

def perdita(p_accento):
    # il modello dà probabilità p_accento a "fù" e 1 - p_accento a "fu"
    tot = 0.0
    for forma in osservate:
        p = p_accento if forma == "fù" else 1 - p_accento
        tot += -math.log(p)              # costo di questa occorrenza
    return tot / len(osservate)

for p in [0.01, 0.5, 0.8, 0.9, 15 / 16, 0.97, 0.99, 0.999]:
    print(f"P(fù)={p:.4f}  P(fu)={1 - p:.4f}  perdita media={perdita(p):.4f}  "
          f"costo dell'unico 'fu'={-math.log(1 - p):.2f}")
