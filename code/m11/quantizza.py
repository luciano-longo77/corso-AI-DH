# Quantizzazione a mano: quanta memoria si risparmia, quanto errore si introduce,
# e quante "decisioni" di un modello giocattolo cambiano.
import random

BIT = [16, 8, 4, 3, 2]

print("1. Memoria dei soli pesi (GB = miliardi di byte)")
print("   parametri " + "".join(f"{b:>6}bit" for b in BIT))
for miliardi in [1, 8, 14, 70]:
    print(f"   {miliardi:>5} mld " + "".join(f"{miliardi * b / 8:>9.1f}" for b in BIT))

def quantizza(pesi, bit, gruppo=32):
    """Simmetrica per gruppi: ogni gruppo ha la sua scala (il massimo in valore assoluto)."""
    livelli = 2 ** (bit - 1) - 1                 # 4 bit -> interi da -7 a 7
    ricostruiti = []
    for i in range(0, len(pesi), gruppo):
        blocco = pesi[i:i + gruppo]
        m = max(abs(w) for w in blocco) or 1.0
        ricostruiti += [round(w / m * livelli) * m / livelli for w in blocco]
    return ricostruiti

print("\n2. Tre pesi a 4 bit")
pesi = [0.12, -0.40, 0.33]
print("   originali:   ", pesi)
print("   ricostruiti: ", [round(w, 3) for w in quantizza(pesi, 4)])

random.seed(31)
print("\n3. Errore medio su 100.000 pesi casuali")
pesi = [random.gauss(0, 0.02) for _ in range(100_000)]
for b in BIT[1:]:
    q = quantizza(pesi, b)
    errore = sum(abs(a - c) for a, c in zip(pesi, q)) / len(pesi)
    print(f"   {b} bit: errore medio {errore:.5f}  ({100 * errore / 0.02:.1f}% della deviazione dei pesi)")

print("\n4. Decisioni che cambiano: 2.000 scelte fra due forme (es. 'fu' e 'fù')")
d = 256
cambiate = {b: 0 for b in BIT[1:]}
vicine = {b: 0 for b in BIT[1:]}
for prova in range(2000):
    x = [random.gauss(0, 1) for _ in range(d)]
    w_a = [random.gauss(0, 0.02) for _ in range(d)]
    w_b = [random.gauss(0, 0.02) for _ in range(d)]
    margine = sum(p * q for p, q in zip(w_a, x)) - sum(p * q for p, q in zip(w_b, x))
    for b in BIT[1:]:
        qa, qb = quantizza(w_a, b), quantizza(w_b, b)
        m_q = sum(p * q for p, q in zip(qa, x)) - sum(p * q for p, q in zip(qb, x))
        if (margine > 0) != (m_q > 0):
            cambiate[b] += 1
            if abs(margine) < 0.05:
                vicine[b] += 1
for b in BIT[1:]:
    print(f"   {b} bit: {cambiate[b]:>4} decisioni cambiate su 2000, di cui {vicine[b]} con margine < 0,05")
