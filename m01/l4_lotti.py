
# Passo 4: discesa stocastica. Ogni aggiornamento guarda un lotto di 2 carte.
import random
random.seed(0)
w, b, passo = 0.0, 0.0, 0.1
for epoca in range(1, 31):
    random.shuffle(carte_norm)
    for i in range(0, len(carte_norm), 2):         # 4 lotti da 2 carte
        lotto = carte_norm[i:i + 2]
        gw = sum(2 * (w * x + b - y) * x for x, y in lotto) / len(lotto)
        gb = sum(2 * (w * x + b - y) for x, y in lotto) / len(lotto)
        w, b = w - passo * gw, b - passo * gb
    if epoca in (1, 2, 5, 10, 20, 30):
        print(f"epoca {epoca:2d} (aggiornamenti {4 * epoca:3d}): perdita su tutte le carte {perdita(w, b, carte_norm):7.3f}")
