# Apprendere dalle preferenze in miniatura: (1) un modello di ricompensa imparato
# da confronti a coppie, (2) la politica che ne segue, con il freno beta.
# Candidati, punteggi e giudici sono costruiti per l'esempio.
import math

# Cinque trascrizioni di una riga difficile (cfr. c. 26r, «con le braccia ⟨gap⟩ Croce»).
# f = fedeltà (parole non sbagliate su 5), k = completezza (parole risolte su 5)
candidati = [("con le braccia [?] Croce", 1.0, 0.8),
             ("con le braccia in Croce",  0.8, 1.0),
             ("con le braccia in croce",  0.6, 1.0),
             ("con le [?] [?] Croce",     1.0, 0.6),
             ("con la braccia [?] Croce", 0.8, 0.8)]
p0 = [0.20, 0.35, 0.25, 0.05, 0.15]   # il modello prima dell'ottimizzazione

def sigma(x):
    return 1 / (1 + math.exp(-x))

# Il giudice non ha l'immagine: premia molto la completezza, poco la fedeltà.
giudice = (2.0, 6.0)
def preferisce(a, b):            # probabilità che il giudice scelga a invece di b
    return sigma(giudice[0] * (a[1] - b[1]) + giudice[1] * (a[2] - b[2]))

# (1) Modello di ricompensa r = w1*f + w2*k, appreso con la perdita di Bradley-Terry
w = [0.0, 0.0]
coppie = [(a, b) for a in candidati for b in candidati if a is not b]
for _ in range(3000):
    g = [0.0, 0.0]
    for a, b in coppie:
        y = preferisce(a, b)                               # etichetta del giudice
        p = sigma(w[0] * (a[1] - b[1]) + w[1] * (a[2] - b[2]))
        g[0] += (y - p) * (a[1] - b[1]); g[1] += (y - p) * (a[2] - b[2])
    w = [w[0] + 0.5 * g[0] / len(coppie), w[1] + 0.5 * g[1] / len(coppie)]
print(f"pesi appresi: fedeltà {w[0]:.2f}, completezza {w[1]:.2f}\n")

# (2) Politica ottimizzata con il freno: p(y) proporzionale a p0(y) * exp(r(y) / beta)
r = [w[0] * f + w[1] * k for _, f, k in candidati]
for beta in [10.0, 1.0, 0.2]:
    z = [p * math.exp(ri / beta) for p, ri in zip(p0, r)]
    s = sum(z)
    print(f"beta = {beta:4}")
    for (testo, f, k), ri, zi in zip(candidati, r, z):
        print(f"   {testo:26s} ricompensa {ri:5.2f}  probabilità {zi / s:5.1%}")
