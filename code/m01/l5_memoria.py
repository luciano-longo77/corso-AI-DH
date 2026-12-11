# Sovradattamento: un modello che memorizza contro una retta.
import random
random.seed(7)
tutti = [(x, 2.0 * x + 5.0 + random.gauss(0, 6)) for x in range(10, 50)]
random.shuffle(tutti)
train, valid = tutti[:30], tutti[30:]

def mse(modello, dati):
    return sum((modello(x) - y) ** 2 for x, y in dati) / len(dati)

# Modello 1: memorizza. Per x restituisce la y dell'esempio di addestramento più vicino.
def memoria(x):
    return min(train, key=lambda p: abs(p[0] - x))[1]

# Modello 2: retta ai minimi quadrati (formula chiusa).
n = len(train)
mx = sum(x for x, _ in train) / n
my = sum(y for _, y in train) / n
w = sum((x - mx) * (y - my) for x, y in train) / sum((x - mx) ** 2 for x, _ in train)
b = my - w * mx
def retta(x):
    return w * x + b

for nome, m in [("memoria", memoria), ("retta", retta)]:
    print(f"{nome:8s} errore su addestramento {mse(m, train):7.1f}   su validazione {mse(m, valid):7.1f}")
