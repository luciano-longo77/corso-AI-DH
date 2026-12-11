
# Passo 3: quanto pesa ciascuna carta nella perdita della retta scelta da MSE?
p, w, b = migliore(mse)
quadrati = [(x, y, (w * x + b - y) ** 2) for x, y in carte]
totale = sum(q for _, _, q in quadrati)
for x, y, q in quadrati:
    print(f"  carta {x:2d} righe, {y:3d} min: quadrato dello scarto {q:7.1f}  ({100 * q / totale:4.1f}% della perdita)")
