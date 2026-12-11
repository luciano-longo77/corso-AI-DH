# Tra memoria pura e media di tutto: il modello dei "k vicini".
# Dati COSTRUITI con la stessa legge del programma precedente (2 minuti a riga,
# 5 fissi, rumore), ma con 30 esempi di addestramento e 300 di validazione.
import random
random.seed(3)
def esempio():
    x = random.uniform(10, 50)
    return (x, 2.0 * x + 5.0 + random.gauss(0, 6))
valid = [esempio() for _ in range(300)]   # prima la validazione, poi l'addestramento
train = [esempio() for _ in range(150)]

def mse(modello, dati):
    return sum((modello(x) - y) ** 2 for x, y in dati) / len(dati)

def vicini(k):
    # restituisce la media delle y dei k esempi di addestramento più vicini a x
    def m(x):
        vic = sorted(train, key=lambda p: abs(p[0] - x))[:k]
        return sum(y for _, y in vic) / k
    return m

for k in [1, 2, 3, 5, 8, 12, 20, 30]:
    m = vicini(k)
    print(f"k={k:2d}  errore su addestramento {mse(m, train):6.1f}   su validazione {mse(m, valid):6.1f}")

# Per confronto, la retta ai minimi quadrati sugli stessi 30 esempi
n = len(train)
mx = sum(x for x, _ in train) / n
my = sum(y for _, y in train) / n
w = sum((x - mx) * (y - my) for x, y in train) / sum((x - mx) ** 2 for x, _ in train)
b = my - w * mx
print(f"retta  errore su addestramento {mse(lambda x: w * x + b, train):6.1f}   su validazione {mse(lambda x: w * x + b, valid):6.1f}")
