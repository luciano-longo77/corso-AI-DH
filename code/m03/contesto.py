# Da vettori statici a vettori contestuali, in miniatura.
# I vettori sono INVENTATI a mano per l'esercizio, con quattro dimensioni leggibili:
#            persona  sacro  corpo  tempo/azione
statici = {
    "francesco": [1.0, 0.2, 0.0, 0.0],
    "la":        [0.1, 0.1, 0.1, 0.1],
    "croce":     [0.5, 0.8, 0.2, 0.0],   # ambiguo: cognome (La Croce) o oggetto sacro
    "braccia":   [0.1, 0.0, 1.0, 0.0],
    "le":        [0.1, 0.1, 0.1, 0.1],
    "in":        [0.1, 0.1, 0.1, 0.1],
    "chiamato":  [0.8, 0.0, 0.0, 0.3],
    "madre":     [0.9, 0.4, 0.0, 0.0],
    "hauea":     [0.0, 0.0, 0.0, 1.0],
    "aveva":     [0.0, 0.0, 0.1, 1.0],   # quasi lo stesso punto di 'hauea'
    "gran":      [0.1, 0.1, 0.1, 0.2],
    "cura":      [0.2, 0.3, 0.1, 0.4],
}
ALFA = 0.5   # quanto del nuovo vettore viene dal contesto (0 = solo il vettore statico)

import math
def coseno(a, b):
    p = sum(x * y for x, y in zip(a, b))
    return p / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))

def contestualizza(frase, i):
    """Un solo passo di 'mescolamento': vettore statico + media dei vicini.
    È l'attenzione del modulo 4 con tutti i pesi uguali, cioè senza query e chiavi."""
    parole = frase.split()
    io = statici[parole[i]]
    altri = [statici[w] for j, w in enumerate(parole) if j != i]
    media = [sum(col) / len(altri) for col in zip(*altri)]
    return [(1 - ALFA) * x + ALFA * m for x, m in zip(io, media)]

f1, f2 = "chiamato francesco la croce", "le braccia in croce"
c1, c2 = contestualizza(f1, 3), contestualizza(f2, 3)
print("croce statico        ", [round(x, 2) for x in statici["croce"]])
print("croce in frase 1     ", [round(x, 2) for x in c1], " <-", f1)
print("croce in frase 2     ", [round(x, 2) for x in c2], " <-", f2)
print(f"\ncoseno fra le due 'croce' contestuali: {coseno(c1, c2):.2f}")
for rif in ["francesco", "braccia"]:
    print(f"somiglianza con '{rif}':  statico {coseno(statici['croce'], statici[rif]):.2f}"
          f"   frase 1 {coseno(c1, statici[rif]):.2f}   frase 2 {coseno(c2, statici[rif]):.2f}")

# Due forme vicine nello STESSO contesto: il contesto non le separa.
h = contestualizza("la madre hauea gran cura", 2)
a = contestualizza("la madre aveva gran cura", 2)
print(f"\nhauea ~ aveva   statici {coseno(statici['hauea'], statici['aveva']):.3f}"
      f"   nello stesso contesto {coseno(h, a):.3f}")
