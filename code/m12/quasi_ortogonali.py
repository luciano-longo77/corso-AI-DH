# Quante direzioni "quasi perpendicolari" stanno in d dimensioni?
# Si estraggono 200 direzioni a caso e si misura il coseno più grande (in valore assoluto)
# fra tutte le coppie: più è piccolo, meno le direzioni interferiscono.
import math, random

def direzione(d):
    v = [random.gauss(0, 1) for _ in range(d)]
    norma = math.sqrt(sum(x * x for x in v))
    return [x / norma for x in v]

random.seed(1)
quante = 200
print(f"{quante} direzioni casuali: interferenza fra le coppie")
print("   d   coseno medio |.|   coseno massimo |.|")
for d in (2, 10, 100, 1000):
    D = [direzione(d) for _ in range(quante)]
    coseni = [abs(sum(a * b for a, b in zip(D[i], D[j])))
              for i in range(quante) for j in range(i + 1, quante)]
    print(f"{d:>4}   {sum(coseni)/len(coseni):>16.3f}   {max(coseni):>18.3f}")
