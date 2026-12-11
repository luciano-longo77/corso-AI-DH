# Un neurone artificiale: somma pesata, distorsione, funzione di attivazione.
import math

def sigmoide(z): return 1 / (1 + math.exp(-z))
def relu(z):     return max(0.0, z)
def gelu(z):     return 0.5 * z * (1 + math.erf(z / math.sqrt(2)))
def identita(z): return z

def neurone(x, w, b, att):
    z = sum(xi * wi for xi, wi in zip(x, w)) + b   # 1-2: somma pesata + distorsione
    return att(z)                                   # 3: la "piega"

# 1. Che cosa fanno le attivazioni
print("   z   sigmoide   ReLU    GELU")
for z in (-3, -1, -0.5, 0, 0.5, 1, 3):
    print(f"{z:5.1f}   {sigmoide(z):6.3f}  {relu(z):6.3f}  {gelu(z):6.3f}")

# 2. Un neurone con pesi scelti a mano fa una porta logica
porte = {"AND":  ([10, 10], -15),
         "OR":   ([10, 10], -5),
         "NAND": ([-10, -10], 15)}
print("\ningressi   " + "   ".join(f"{p:>5s}" for p in porte))
for x in [(0, 0), (0, 1), (1, 0), (1, 1)]:
    print(f"{str(x):9s}" + "".join(f"{neurone(x, w, b, sigmoide):8.3f}" for w, b in porte.values()))

# 3. Due strati senza piega equivalgono a uno strato solo
A = [[1.0, -2.0], [0.5, 1.0]]       # primo strato: 2 ingressi -> 2 uscite
B = [2.0, 3.0]                      # secondo strato: 2 ingressi -> 1 uscita
C = [B[0]*A[0][0] + B[1]*A[1][0], B[0]*A[0][1] + B[1]*A[1][1]]   # strato unico
print(f"\nstrato unico equivalente: pesi {C}")
for att, nome in ((identita, "senza piega"), (relu, "con ReLU")):
    print(nome)
    for x in [(1, 0), (0, 1), (1, 1), (2, 1)]:
        h = [neurone(x, riga, 0, att) for riga in A]
        due = neurone(h, B, 0, identita)
        uno = neurone(x, C, 0, identita)
        print(f"  x={x}  due strati {due:6.2f}   strato unico {uno:6.2f}")

# 4. Due neuroni in fila: l'uscita di OR e NAND entra in un AND
print("\nXOR costruito con tre neuroni")
for x in [(0, 0), (0, 1), (1, 0), (1, 1)]:
    o = neurone(x, [10, 10], -5, sigmoide)       # OR
    n = neurone(x, [-10, -10], 15, sigmoide)     # NAND
    y = neurone((o, n), [10, 10], -15, sigmoide) # AND delle due uscite
    print(f"  x={x}  OR={o:.3f}  NAND={n:.3f}  ->  XOR={y:.3f}")
