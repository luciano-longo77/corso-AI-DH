# Vettori, prodotto scalare, lunghezza, coseno. Tutto a mano, solo libreria standard.
import math

# Tre parole descritte da quante volte compaiono vicino a tre parole-contesto:
#              madre gran casa
vettori = {"hauea":   [2, 1, 0],
           "aveva":   [2, 1, 1],
           "palermo": [0, 0, 3]}

def prodotto_scalare(a, b):
    return sum(x * y for x, y in zip(a, b))

def lunghezza(a):
    return math.sqrt(prodotto_scalare(a, a))

def coseno(a, b):
    return prodotto_scalare(a, b) / (lunghezza(a) * lunghezza(b))

for p in vettori:
    print(f"lunghezza di {p:8s} = {lunghezza(vettori[p]):.3f}")
print()
for a, b in [("hauea", "aveva"), ("hauea", "palermo"), ("aveva", "palermo")]:
    va, vb = vettori[a], vettori[b]
    print(f"{a:6s} · {b:8s} prodotto scalare = {prodotto_scalare(va, vb):2d}   coseno = {coseno(va, vb):.2f}")

# Il coseno ignora la lunghezza: moltiplichiamo i conteggi di 'aveva' per dieci,
# come se la parola fosse dieci volte più frequente.
aveva10 = [10 * x for x in vettori["aveva"]]
print("\naveva ×10:", aveva10)
print(f"hauea · aveva×10  prodotto scalare = {prodotto_scalare(vettori['hauea'], aveva10)}"
      f"   coseno = {coseno(vettori['hauea'], aveva10):.2f}")

# La tabella degli embedding: una riga per token. Prendere una riga equivale
# a moltiplicare la tabella per un vettore 'one-hot' (tutti zeri e un solo 1).
vocabolario = ["hauea", "aveva", "palermo"]
E = [vettori[p] for p in vocabolario]          # 3 righe (token) × 3 colonne (dimensioni)
one_hot = [0, 1, 0]                            # il token numero 1, cioè 'aveva'
riga = [sum(one_hot[i] * E[i][j] for i in range(3)) for j in range(3)]
print("\none-hot", one_hot, "× tabella =", riga, "= riga di", vocabolario[1])
