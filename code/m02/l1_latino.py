# Lo XOR: nessuna retta separa i casi "1" dai casi "0".
# Proviamo moltissime rette: w1*x1 + w2*x2 + b > 0  significa "risposta 1".
xor = [((0, 0), 0), ((0, 1), 0), ((1, 0), 1), ((1, 1), 0)]   # nesso, latino -> normalizza
PRODOTTO = False   # se True, aggiungiamo un terzo ingresso: x1*x2

valori = [i / 4 for i in range(-20, 21)]          # da -5 a 5, passo 0,25
migliore, esempio, provate = 0, None, 0
for w1 in valori:
    for w2 in valori:
        for w3 in (valori if PRODOTTO else [0.0]):
            for b in valori:
                provate += 1
                giusti = sum((w1*x1 + w2*x2 + w3*x1*x2 + b > 0) == (t == 1)
                             for (x1, x2), t in xor)
                if giusti > migliore:
                    migliore, esempio = giusti, (w1, w2, w3, b)
print(f"rette provate: {provate}")
print(f"massimo di casi giusti: {migliore} su 4, per esempio con (w1, w2, w3, b) = {esempio}")
