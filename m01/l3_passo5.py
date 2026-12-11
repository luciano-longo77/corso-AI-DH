# Discesa del gradiente sulle otto carte (dati COSTRUITI, lezione 1.1).
carte = [(18, 44), (20, 45), (22, 51), (25, 55),
         (28, 63), (30, 64), (33, 73), (36, 77)]

def perdita(w, b):                       # errore quadratico medio
    return sum((w * x + b - y) ** 2 for x, y in carte) / len(carte)

def gradiente(w, b):                     # le due derivate, dalla formula
    n = len(carte)
    gw = sum(2 * (w * x + b - y) * x for x, y in carte) / n
    gb = sum(2 * (w * x + b - y) for x, y in carte) / n
    return gw, gb

def gradiente_a_tentoni(w, b, h=1e-6):   # le stesse derivate, "tastando" il terreno
    gw = (perdita(w + h, b) - perdita(w - h, b)) / (2 * h)
    gb = (perdita(w, b + h) - perdita(w, b - h)) / (2 * h)
    return gw, gb

w, b = 1.5, 15.0                         # la teoria iniziale della lezione 1.1
print("perdita iniziale:", round(perdita(w, b), 3))
print("gradiente dalla formula:  ", [round(g, 3) for g in gradiente(w, b)])
print("gradiente a tentoni:      ", [round(g, 3) for g in gradiente_a_tentoni(w, b)])

passo = 0.0005
for t in range(1, 11):
    gw, gb = gradiente(w, b)
    w = w + passo * gw                   # ERRORE VOLUTO: a favore della pendenza
    b = b + passo * gb
    if t in (1, 2, 10, 100, 1000, 10000, 100000, 200000):
        print(f"passo {t:6d}: w={w:6.3f}  b={b:6.3f}  perdita={perdita(w, b):7.3f}")
