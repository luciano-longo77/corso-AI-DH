# BPE (byte pair encoding) in miniatura, addestrato su un brano di A 31 (c. 1v, diplomatica).
from collections import Counter

N_FUSIONI = 30          # quante fusioni imparare = quanti token nuovi aggiungere

testo = ("si chiamò Giulia, e fù alleuata nel tempo della sua fanciullezza con gran cura "
         "del timor di Dio, e si uedeua sin dà quella tenera età La buona riuscita, che hauea "
         "dà fare, perche fù sempre notata in Lei una grauità senile, et un senno, che "
         "s'auanzaua sopra L'ordinario di quell'età fuggiua i giuochi, et altri trattenimenti "
         "puerili, e spesso La trouauano ritirata in qualche cantone della Casa, che faceua "
         "oratione, ò uero occupata in fare altaretti, ò altre cose di deuotione.")

# Ogni parola diventa una sequenza di caratteri, con "_" come segno di fine parola.
parole = Counter(tuple(p) + ("_",) for p in testo.lower().replace(",", "").replace(".", "").split())

def coppie(parole):
    """Conta quante volte ogni coppia di unità adiacenti compare nel corpus."""
    c = Counter()
    for seq, n in parole.items():
        for a, b in zip(seq, seq[1:]):
            c[(a, b)] += n
    return c

def fondi(parole, coppia):
    """Sostituisce ogni occorrenza della coppia con un'unica unità."""
    nuove = Counter()
    for seq, n in parole.items():
        s, i = [], 0
        while i < len(seq):
            if i < len(seq) - 1 and (seq[i], seq[i + 1]) == coppia:
                s.append(seq[i] + seq[i + 1]); i += 2
            else:
                s.append(seq[i]); i += 1
        nuove[tuple(s)] += n
    return nuove

regole = []
for passo in range(N_FUSIONI):
    conteggi = coppie(parole)
    if not conteggi:
        break
    migliore, freq = conteggi.most_common(1)[0]   # a parità vince la coppia vista per prima
    regole.append(migliore)
    parole = fondi(parole, migliore)
    if passo < 8 or passo == N_FUSIONI - 1:
        print(f"fusione {passo + 1:2d}: {migliore[0]!r} + {migliore[1]!r} (vista {freq} volte)")

def tokenizza(parola):
    seq = tuple(parola) + ("_",)
    for r in regole:                    # le regole si applicano nell'ordine in cui sono state apprese
        seq = next(iter(fondi(Counter({seq: 1}), r)))
    return list(seq)

for p in ["oratione", "orazione", "deuotione", "uedeua", "vedeva", "hauea"]:
    t = tokenizza(p)
    print(f"{p:10s} -> {len(t)} token: {t}")
