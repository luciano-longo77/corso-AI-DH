# Due teste di attenzione sugli stessi quattro token della lezione 4.2.
# La testa 1 è quella della lezione 4.2; la testa 2 ha tabelle diverse.
# Le uscite si affiancano (concatenazione) e una matrice W_O le ricombina.
# Tutti i numeri sono scelti a mano per l'esercizio.
import math

token = ["il", "3(z)o", "Vin", "cenzo"]
X = [[1.0, 0.0, 0.0, 0.2],    # il
     [0.0, 1.0, 0.1, 0.0],    # 3(z)o
     [0.0, 0.2, 1.0, 0.5],    # Vin
     [0.1, 0.0, 0.6, 1.0]]    # cenzo

def matmul(A, B):
    return [[sum(a * b for a, b in zip(r, c)) for c in zip(*B)] for r in A]

def softmax(v):
    m = max(v); e = [math.exp(x - m) for x in v]; s = sum(e)
    return [x / s for x in e]

def testa(X, Wq, Wk, Wv):
    Q, K, V = matmul(X, Wq), matmul(X, Wk), matmul(X, Wv)
    d = len(Q[0])
    pesi = []
    for i in range(len(X)):
        s = [sum(q * k for q, k in zip(Q[i], K[j])) / math.sqrt(d) if j <= i
             else float("-inf") for j in range(len(X))]   # maschera causale
        pesi.append(softmax(s))
    return pesi, matmul(pesi, V)

teste = {
    # testa 1: la stessa della lezione 4.2 ("cerco il pezzo di nome che mi manca")
    "testa 1": ([[0.0, 0.1], [0.3, 0.0], [1.0, 0.2], [0.8, 0.1]],
                [[0.1, 0.0], [0.4, 0.1], [0.9, 0.0], [0.7, 0.3]],
                [[1.0, 0.0], [0.0, 1.0], [0.5, 0.5], [0.2, 0.8]]),
    # testa 2: le chiavi mettono in evidenza l'ordinale ("cerco chi mi dice che cosa sono")
    "testa 2": ([[0.0, 0.0], [0.0, 0.0], [0.5, 0.0], [2.0, 0.0]],
                [[0.0, 0.0], [2.0, 0.0], [0.2, 0.0], [0.0, 0.0]],
                [[0.0, 0.0], [0.0, 1.0], [0.0, 0.2], [0.0, 0.0]]),
}

uscite = []
for nome, (Wq, Wk, Wv) in teste.items():
    pesi, out = testa(X, Wq, Wk, Wv)
    uscite.append(out)
    print(nome, "· riga di 'cenzo':",
          "  ".join(f"{t} {p:.2f}" for t, p in zip(token, pesi[3])))

# concatenazione: per ogni token, i 2 numeri della testa 1 seguiti dai 2 della testa 2
concat = [u1 + u2 for u1, u2 in zip(*uscite)]
W_O = [[1.0, 0.0, 0.0, 0.0],      # ricombina le 4 colonne e torna a dimensione 4
       [0.0, 1.0, 0.0, 0.0],
       [0.0, 0.0, 1.0, 0.5],
       [0.0, 0.0, 0.5, 1.0]]
finale = matmul(concat, W_O)
print("concatenazione per 'cenzo':", [round(x, 3) for x in concat[3]])
print("dopo W_O per 'cenzo':      ", [round(x, 3) for x in finale[3]])
