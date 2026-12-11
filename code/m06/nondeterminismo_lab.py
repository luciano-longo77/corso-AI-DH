# Due fonti di non-determinismo: l'aritmetica e il campionamento.
import random

# 1. In virgola mobile l'ordine delle somme conta.
print("(0.1 + 0.2) + 0.3 =", (0.1 + 0.2) + 0.3)
print("0.1 + (0.2 + 0.3) =", 0.1 + (0.2 + 0.3))

# 2. Un logit è una somma di molti prodotti. Qui sedici contributi per «e»;
#    il logit di «et» è 3.16015. I due candidati sono quasi alla pari.
contributi_e = [0.00269, -0.0519, 0.0559, 0.284, 0.828, 0.628, -0.0008, 0.0068,
                -0.0077, -0.046, 0.998, 0.0491, 0.0387, 0.447, -0.00664, -0.065]
logit_et = 3.16015

def somma(valori):
    s = 0.0
    for v in valori:
        s += v
    return s

ordini = {"in avanti": contributi_e,
          "all'indietro": list(reversed(contributi_e)),
          "dal più piccolo": sorted(contributi_e)}
print()
for nome, valori in ordini.items():
    logit_e = somma(valori)
    vince = "e" if logit_e > logit_et else ("et" if logit_e < logit_et else "pari")
    print(f"somma {nome:<15} logit(e) = {logit_e!r:<20} greedy sceglie: {vince}")

# 3. Una pagina di 36 righe letta due volte (K = 2) con campionamento.
#    Ogni riga ha una probabilità di essere letta giusta, costruita a mano:
#    28 righe chiare, 4 ambigue (lettura giusta al 45%), 4 in cui il modello
#    è sicuro della forma sbagliata (lettura giusta al 5%).
righe = [0.995] * 28 + [0.45] * 4 + [0.05] * 4

def passata(rng):
    return [rng.random() < p for p in righe]       # True = riga letta giusta

rng = random.Random(1)
N = 2000
diverg = errori = silenziosi = 0
for _ in range(N):
    k1, k2 = passata(rng), passata(rng)
    for a, b in zip(k1, k2):
        if a != b:
            diverg += 1
        if not a:
            errori += 1
        if not a and not b:                         # sbagliata in tutte e due le passate
            silenziosi += 1
print(f"\nmedia su {N} pagine simulate:")
print(f"  righe divergenti fra K1 e K2:          {diverg / N:5.1f}")
print(f"  righe sbagliate nella passata K1:      {errori / N:5.1f}")
print(f"  righe sbagliate in entrambe le passate: {silenziosi / N:5.1f}")

# Passo 2: i valori attesi, senza simulazione
def attesi(righe):
    div = sum(2 * p * (1 - p) for p in righe)      # una giusta e una sbagliata
    err = sum(1 - p for p in righe)
    sil = sum((1 - p) ** 2 for p in righe)
    return div, err, sil
print("attesi: divergenti %.2f · sbagliate in K1 %.2f · sbagliate in entrambe %.2f" % attesi(righe))
