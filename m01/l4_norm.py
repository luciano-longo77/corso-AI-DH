
# Passo 3: normalizzare l'ingresso. Righe espresse come distanza dalla media,
# in unità di deviazione standard.
mx = sum(x for x, _ in carte) / n
sx = math.sqrt(sum((x - mx) ** 2 for x, _ in carte) / n)
carte_norm = [((x - mx) / sx, y) for x, y in carte]
for passo in [0.1, 0.5, 0.9]:
    w, b, p = addestra(passo, 50, carte_norm)
    print(f"normalizzate, passo {passo}: dopo 50 passi w={w:7.3f}  b={b:7.3f}  perdita={p:6.3f}")
print(f"in minuti a riga: {w / sx:.3f}; fissi: {b - w * mx / sx:.3f}")
