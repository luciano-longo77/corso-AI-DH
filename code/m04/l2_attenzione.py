# Self-attention a una testa, con maschera causale, su quattro token.
# Embedding e matrici sono piccoli e scelti a mano: in un modello vero
# sono appresi e hanno migliaia di dimensioni.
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

# Proiezioni (dimensione del modello 4, dimensione della testa 2)
Wq = [[0.0, 0.1], [0.3, 0.0], [1.0, 0.2], [0.8, 0.1]]
Wk = [[0.1, 0.0], [0.4, 0.1], [0.9, 0.0], [0.7, 0.3]]
Wv = [[1.0, 0.0], [0.0, 1.0], [0.5, 0.5], [0.2, 0.8]]
Q, K, V = matmul(X, Wq), matmul(X, Wk), matmul(X, Wv)
d = len(Q[0])

pesi = []
for i in range(len(token)):
    punteggi = []
    for j in range(len(token)):
        if j > i:
            punteggi.append(float("-inf"))   # maschera causale: niente futuro
        else:
            punteggi.append(sum(q * k for q, k in zip(Q[i], K[j])) / math.sqrt(d))
    pesi.append(softmax(punteggi))

print("pesi di attenzione (riga = chi guarda, colonna = chi è guardato)")
print(" " * 8 + "".join(f"{t:>8s}" for t in token))
for t, riga in zip(token, pesi):
    print(f"{t:>8s}" + "".join(f"{p:8.2f}" for p in riga))

uscita = matmul(pesi, V)                     # media pesata dei vettori valore
print("\nnuovo vettore di 'cenzo':", [round(x, 3) for x in uscita[3]])
