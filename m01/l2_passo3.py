# Due modi di misurare l'errore sulle stesse carte.
# Dati COSTRUITI: le otto carte della lezione 1.1.
carte = [(18, 44), (20, 45), (22, 51), (25, 55),
         (28, 63), (30, 64), (33, 73), (36, 77)]
carte.append((30, 120))   # una carta anomala: due ore di lavoro

def mae(w, b):   # errore assoluto medio: minuti di scarto, in media
    return sum(abs(w * x + b - y) for x, y in carte) / len(carte)

def mse(w, b):   # errore quadratico medio: scarti elevati al quadrato, in media
    return sum((w * x + b - y) ** 2 for x, y in carte) / len(carte)

def migliore(perdita):
    # ricerca a griglia: w da 0 a 4 (passi 0,05), b da -20 a 40 (passi 0,25)
    best = None
    for i in range(81):
        for j in range(241):
            w, b = i * 0.05, -20 + j * 0.25
            p = perdita(w, b)
            if best is None or p < best[0]:
                best = (p, w, b)
    return best

for nome, f in [("MAE", mae), ("MSE", mse)]:
    p, w, b = migliore(f)
    print(f"{nome}: migliore w={w:.2f} b={b:6.2f}  perdita={p:6.2f}  "
          f"previsione per 30 righe: {w * 30 + b:5.1f} min")

# Passo 3: quanto pesa ciascuna carta nella perdita della retta scelta da MSE?
p, w, b = migliore(mse)
quadrati = [(x, y, (w * x + b - y) ** 2) for x, y in carte]
totale = sum(q for _, _, q in quadrati)
for x, y, q in quadrati:
    print(f"  carta {x:2d} righe, {y:3d} min: quadrato dello scarto {q:7.1f}  ({100 * q / totale:4.1f}% della perdita)")
