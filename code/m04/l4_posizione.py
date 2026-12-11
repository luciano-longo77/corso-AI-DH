# La posizione nell'attenzione: tre esperimenti sugli stessi quattro token
# della lezione 4.2 (stessi embedding, stesse tabelle Wq e Wk).
import math

token = ["il", "3(z)o", "Vin", "cenzo"]
emb = {"il": [1.0, 0.0, 0.0, 0.2], "3(z)o": [0.0, 1.0, 0.1, 0.0],
       "Vin": [0.0, 0.2, 1.0, 0.5], "cenzo": [0.1, 0.0, 0.6, 1.0]}
Wq = [[0.0, 0.1], [0.3, 0.0], [1.0, 0.2], [0.8, 0.1]]
Wk = [[0.1, 0.0], [0.4, 0.1], [0.9, 0.0], [0.7, 0.3]]
THETA = 0.5          # angolo di rotazione per ogni passo di posizione (RoPE)

def proietta(x, W):
    return [sum(x[i] * W[i][j] for i in range(len(x))) for j in range(len(W[0]))]

def ruota(v, pos):   # RoPE in due dimensioni: ruota il vettore di pos * THETA
    a = pos * THETA
    return [v[0] * math.cos(a) - v[1] * math.sin(a),
            v[0] * math.sin(a) + v[1] * math.cos(a)]

def softmax(v):
    m = max(v); e = [math.exp(x - m) for x in v]; s = sum(e)
    return [x / s for x in e]

def pesi_di(parola, seq, rope):
    # attenzione SENZA maschera, per isolare l'effetto della posizione
    Q = [proietta(emb[t], Wq) for t in seq]
    K = [proietta(emb[t], Wk) for t in seq]
    if rope:
        Q = [ruota(q, p) for p, q in enumerate(Q)]
        K = [ruota(k, p) for p, k in enumerate(K)]
    i = seq.index(parola)
    pesi = softmax([sum(a * b for a, b in zip(Q[i], K[j])) / math.sqrt(2)
                    for j in range(len(seq))])
    return "  ".join(f"{t} {pesi[seq.index(t)]:.2f}" for t in token)

print("1. Dove guarda 'cenzo', nell'ordine giusto e in uno mescolato")
mescolato = ["Vin", "il", "3(z)o", "cenzo"]
for rope in (False, True):
    print("   con RoPE" if rope else "   senza posizione")
    print("     giusto:     ", pesi_di("cenzo", token, rope))
    print("     mescolato:  ", pesi_di("cenzo", mescolato, rope))

print("2. RoPE: punteggio fra la query di 'cenzo' e la chiave di 'Vin'")
q, k = proietta(emb["cenzo"], Wq), proietta(emb["Vin"], Wk)
for m, n in ((3, 2), (10, 9), (500, 499), (3, 1), (10, 8)):
    s = sum(a * b for a, b in zip(ruota(q, m), ruota(k, n)))
    print(f"   cenzo in posizione {m:3d}, Vin in posizione {n:3d}"
          f" (distanza {m - n}): punteggio {s:.3f}")

print("3. Codifica sinusoidale (d = 4): il vettore sommato a ogni posizione")
for pos in range(5):
    pe = []
    for i in range(0, 4, 2):
        freq = 1 / 10000 ** (i / 4)
        pe += [math.sin(pos * freq), math.cos(pos * freq)]
    print(f"   posizione {pos}: " + "  ".join(f"{x:6.3f}" for x in pe))
