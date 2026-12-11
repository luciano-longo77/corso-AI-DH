# LoRA in miniatura: un "modello" lineare W congelato, e una correzione B·A di rango r.
# Il compito da imparare è uno spostamento del comportamento (una matrice di differenza
# di rango basso), come quando si vuole che il modello smetta di regolarizzare.
import random, sys

random.seed(31)
d = 16                                   # dimensione dei vettori (in un LLM: migliaia)
RANGO_VERO = int(sys.argv[1]) if len(sys.argv) > 1 else 1   # quante "direzioni" cambia il compito
N_ESEMPI = int(sys.argv[2]) if len(sys.argv) > 2 else 40     # esempi di addestramento

def matrice(r, c, s):
    return [[random.gauss(0, s) for _ in range(c)] for _ in range(r)]
def per(M, v):
    return [sum(a * b for a, b in zip(riga, v)) for riga in M]
def somma(M, N):
    return [[a + b for a, b in zip(r1, r2)] for r1, r2 in zip(M, N)]
def prodotto(M, N):
    return [[sum(a * b for a, b in zip(riga, col)) for col in zip(*N)] for riga in M]

W = matrice(d, d, 0.3)                                   # il modello di base, congelato
U, V = matrice(d, RANGO_VERO, 0.5), matrice(RANGO_VERO, d, 0.5)
W_voluto = somma(W, prodotto(U, V))                      # il comportamento desiderato

def dati(n):
    xs = [[random.gauss(0, 1) for _ in range(d)] for _ in range(n)]
    return [(x, per(W_voluto, x)) for x in xs]
addestramento, prova = dati(N_ESEMPI), dati(200)

def errore(Wm, insieme):
    return sum(sum((a - b) ** 2 for a, b in zip(per(Wm, x), y)) for x, y in insieme) / len(insieme)

def addestra_lora(r, passi=1500, lr=0.01):
    B = [[0.0] * r for _ in range(d)]                    # B parte da zero: all'inizio nessuna modifica
    A = matrice(r, d, 0.1)
    for _ in range(passi):
        gB = [[0.0] * r for _ in range(d)]; gA = [[0.0] * d for _ in range(r)]
        for x, y in addestramento:
            Ax = per(A, x)
            e = [a - b for a, b in zip(per(somma(W, prodotto(B, A)), x), y)]
            BTe = [sum(B[i][k] * e[i] for i in range(d)) for k in range(r)]
            for i in range(d):
                for k in range(r):
                    gB[i][k] += 2 * e[i] * Ax[k] / len(addestramento)
            for k in range(r):
                for j in range(d):
                    gA[k][j] += 2 * BTe[k] * x[j] / len(addestramento)
        B = [[b - lr * g for b, g in zip(rb, rg)] for rb, rg in zip(B, gB)]
        A = [[a - lr * g for a, g in zip(ra, rg)] for ra, rg in zip(A, gA)]
    return somma(W, prodotto(B, A))

def addestra_tutto(passi=1500, lr=0.01):
    M = [riga[:] for riga in W]
    for _ in range(passi):
        G = [[0.0] * d for _ in range(d)]
        for x, y in addestramento:
            e = [a - b for a, b in zip(per(M, x), y)]
            for i in range(d):
                for j in range(d):
                    G[i][j] += 2 * e[i] * x[j] / len(addestramento)
        M = [[m - lr * g for m, g in zip(rm, rg)] for rm, rg in zip(M, G)]
    return M

print(f"compito di rango {RANGO_VERO}, {N_ESEMPI} esempi di addestramento, 200 di prova")
print(f"  {'metodo':<22}{'parametri':>10}{'err. addestr.':>15}{'err. prova':>12}")
print(f"  {'modello di base':<22}{0:>10}{errore(W, addestramento):>15.3f}{errore(W, prova):>12.3f}")
for r in [1, 2, 4]:
    M = addestra_lora(r)
    print(f"  {'LoRA rango ' + str(r):<22}{r * 2 * d:>10}{errore(M, addestramento):>15.3f}{errore(M, prova):>12.3f}")
M = addestra_tutto()
print(f"  {'tutti i pesi':<22}{d * d:>10}{errore(M, addestramento):>15.3f}{errore(M, prova):>12.3f}")
