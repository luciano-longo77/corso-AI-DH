# Il blocco transformer: flusso residuo, normalizzazione, MLP.
# Parte 1: impiliamo molti blocchi con pesi casuali (seme fisso) e misuriamo
#          quanto il vettore di 'cenzo' resta riconoscibile, con e senza
#          connessioni residue.
# Parte 2: contiamo i parametri di due architetture descritte pubblicamente.
import math, random

random.seed(4)
D = 8                       # dimensione del vettore di ogni token (piccola)
token = ["il", "3(z)o", "Vin", "cenzo"]
X0 = [[random.gauss(0, 1) for _ in range(D)] for _ in token]

def matrice(r, c, scala):
    return [[random.gauss(0, scala) for _ in range(c)] for _ in range(r)]

def matmul(A, B):
    return [[sum(a * b for a, b in zip(r, c)) for c in zip(*B)] for r in A]

def softmax(v):
    m = max(v); e = [math.exp(x - m) for x in v]; s = sum(e)
    return [x / s for x in e]

def rmsnorm(x):             # riporta ogni vettore a "lunghezza media" 1
    r = math.sqrt(sum(v * v for v in x) / len(x) + 1e-6)
    return [v / r for v in x]

def attenzione(X, Wq, Wk, Wv, Wo):
    Q, K, V = matmul(X, Wq), matmul(X, Wk), matmul(X, Wv)
    out = []
    for i in range(len(X)):
        p = softmax([sum(a * b for a, b in zip(Q[i], K[j])) / math.sqrt(D)
                     for j in range(i + 1)])            # maschera causale
        out.append([sum(p[j] * V[j][c] for j in range(i + 1)) for c in range(D)])
    return matmul(out, Wo)

def mlp(X, W1, W2):         # D -> 4D -> D, con ReLU in mezzo, token per token
    H = [[max(0.0, h) for h in riga] for riga in matmul(X, W1)]
    return matmul(H, W2)

CONTRIBUTO = 0.2           # quanto "scrive" ogni parte nel flusso (piccolo, come
                           # nelle inizializzazioni dei modelli veri)
def blocco_casuale():
    s = 1 / math.sqrt(D)
    return ([matrice(D, D, s) for _ in range(3)] + [matrice(D, D, CONTRIBUTO * s)],
            matrice(D, 4 * D, s), matrice(4 * D, D, CONTRIBUTO / math.sqrt(4 * D)))

def coseno(a, b):
    return sum(x * y for x, y in zip(a, b)) / math.sqrt(
        sum(x * x for x in a) * sum(y * y for y in b))

blocchi = [blocco_casuale() for _ in range(32)]

def pila(n, residui):
    X = [riga[:] for riga in X0]
    for (Wq, Wk, Wv, Wo), W1, W2 in blocchi[:n]:
        a = attenzione([rmsnorm(x) for x in X], Wq, Wk, Wv, Wo)
        X = [[x + d for x, d in zip(xr, ar)] for xr, ar in zip(X, a)] if residui else a
        m = mlp([rmsnorm(x) for x in X], W1, W2)
        X = [[x + d for x, d in zip(xr, mr)] for xr, mr in zip(X, m)] if residui else m
    return X

print("A: coseno fra 'cenzo' dopo n blocchi e 'cenzo' all'ingresso")
print("B: coseno fra 'cenzo' e 'il' dopo n blocchi (1 = indistinguibili)")
print(f"{'blocchi':>8s} {'con residui A':>14s} {'B':>6s} {'senza residui A':>16s} {'B':>6s}")
print(f"{0:8d} {1.0:14.2f} {coseno(X0[3], X0[0]):6.2f}")
for n in (1, 2, 4, 8, 16, 32):
    con, senza = pila(n, True), pila(n, False)
    print(f"{n:8d} {coseno(con[3], X0[3]):14.2f} {coseno(con[3], con[0]):6.2f}"
          f" {coseno(senza[3], X0[3]):16.2f} {coseno(senza[3], senza[0]):6.2f}")

def parametri(d, strati, vocab, contesto):
    per_strato = (4 * d * d + 4 * d          # attenzione: W_Q, W_K, W_V, W_O e bias
                  + 8 * d * d + 5 * d        # MLP d -> 4d -> d e bias
                  + 4 * d)                   # due normalizzazioni (peso e bias)
    return vocab * d + contesto * d + strati * per_strato + 2 * d

print("\nparametri, contati dalla configurazione pubblicata")
for nome, d, L, V, n in (("GPT-2 piccolo", 768, 12, 50257, 1024),
                         ("GPT-3", 12288, 96, 50257, 2048)):
    tot = parametri(d, L, V, n)
    blocchi_soli = L * 12 * d * d
    print(f"  {nome:14s} d={d:5d} strati={L:3d}  totale {tot:>15,d}"
          f"  di cui nei blocchi (12·d²·strati) {blocchi_soli / tot:.1%}")
