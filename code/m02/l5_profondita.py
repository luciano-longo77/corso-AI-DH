# Il gradiente attraverso una catena di strati: svanisce, esplode, o passa.
# Ogni strato ha un solo neurone: h_nuovo = att(w * h + b).
# Misuriamo di quanto cambia l'uscita muovendo l'ingresso (la derivata dy/dx):
# è il fattore per cui il gradiente viene moltiplicato risalendo la catena.
import math
sig = lambda z: 1 / (1 + math.exp(-z))

def catena(x, strati, w, att, residuo=False):
    h, deriv = x, 1.0
    for _ in range(strati):
        z = w * h
        if att == "sigmoide":
            a = sig(z); da = a * (1 - a)
        else:                                   # ReLU
            a = max(0.0, z); da = 1.0 if z > 0 else 0.0
        if residuo:                             # h_nuovo = h + att(w*h)
            h, deriv = h + a, deriv * (1 + da * w)
        else:
            h, deriv = a, deriv * da * w
    return deriv

print("strati   sigmoide w=1   sigmoide w=4    ReLU w=1    ReLU w=1.5   sigmoide+residuo w=1")
for n in (1, 2, 5, 10, 20):
    print(f"{n:5d}   {catena(0.5, n, 1, 'sigmoide'):12.2e}   {catena(0.5, n, 4, 'sigmoide'):12.2e}"
          f"   {catena(0.5, n, 1, 'relu'):10.2e}   {catena(0.5, n, 1.5, 'relu'):10.2e}"
          f"   {catena(0.5, n, 1, 'sigmoide', residuo=True):12.2e}")
