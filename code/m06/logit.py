# Dall'ultimo vettore ai logit, dai logit alle probabilità.
# Vocabolario di otto token e vettori a quattro dimensioni, scelti a mano:
# in un modello vero il vocabolario ha decine di migliaia di voci
# e i vettori migliaia di dimensioni, tutti appresi.
import math

# Le quattro dimensioni, per comodità di lettura (in un modello vero non hanno nome):
# 0 = "qui ci vuole una congiunzione", 1 = "grafia latineggiante",
# 2 = "qui ci vuole punteggiatura",    3 = "inizio di frase"
vocabolario = {            # una riga della matrice di uscita (unembedding) per token
    "e":      [1.0, -0.6,  0.0,  0.8],
    "et":     [1.0,  0.9,  0.0,  0.6],
    "ed":     [0.8, -0.2,  0.0,  0.5],
    "&":      [0.6,  0.7,  0.0,  0.2],
    "così":   [0.1,  0.0,  0.0,  0.9],
    "anima":  [-0.5, 0.0,  0.0,  0.3],
    ",":      [0.0,  0.0,  1.0, -0.4],
    ".":      [-0.3, 0.0,  1.2, -0.8],
}

# Il vettore dell'ultima posizione, uscito dall'ultimo strato del transformer
h = [2.0, -0.2, -0.5, 1.2]

def logit(h):
    return {t: sum(a * b for a, b in zip(riga, h)) for t, riga in vocabolario.items()}

def softmax(z):
    m = max(z.values())
    e = {t: math.exp(v - m) for t, v in z.items()}
    s = sum(e.values())
    return {t: v / s for t, v in e.items()}

z = logit(h)
p = softmax(z)
print(f"{'token':>6} {'logit':>7} {'prob.':>7} {'log-prob':>9} {'bit':>6}")
for t in sorted(p, key=p.get, reverse=True):
    print(f"{t:>6} {z[t]:7.2f} {p[t]:7.3f} {math.log(p[t]):9.2f} {-math.log2(p[t]):6.2f}")
print(f"somma delle probabilità: {sum(p.values()):.3f}")
