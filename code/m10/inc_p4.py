# Quanto è incerto un numero misurato su poche righe?
# Parte 1 e 2: dati COSTRUITI (36 righe, ordine di grandezza del pilota).
# Parte 3: i conteggi reali del lotto 1 di A 31 (docs/PARAMETRI.md).
import math
import random

random.seed(7)

def bootstrap(valori, statistica, ripetizioni=5000):
    stime = sorted(statistica([random.choice(valori) for _ in valori])
                   for _ in range(ripetizioni))
    return stime[int(0.025 * ripetizioni)], stime[int(0.975 * ripetizioni) - 1]

media = lambda v: sum(v) / len(v)

# 1. Un modello giusto in 24 righe su 36: l'intervallo cambia con il numero di righe
for molt in (1, 3, 10):
    righe = ([1] * 24 + [0] * 12) * molt
    basso, alto = bootstrap(righe, media)
    print(f"{len(righe):4d} righe: accuratezza {media(righe):.3f}, "
          f"intervallo al 95% {basso:.3f} - {alto:.3f} (ampiezza {alto - basso:.3f})")

# 2. Due modelli sulle stesse 36 righe (1 = riga giusta). Costruiti:
#    A sbaglia 13 righe, B ne sbaglia 11; 8 righe le sbagliano entrambi.
A = [0] * 8 + [0] * 5 + [1] * 3 + [1] * 20
B = [0] * 8 + [1] * 5 + [0] * 3 + [1] * 20
diff = [b - a for a, b in zip(A, B)]
basso, alto = bootstrap(diff, media)
print(f"\nB meno A: {media(diff):+.3f}, intervallo al 95% {basso:+.3f} - {alto:+.3f}")
solo_A = sum(a == 1 and b == 0 for a, b in zip(A, B))
solo_B = sum(a == 0 and b == 1 for a, b in zip(A, B))
print(f"righe discordanti: giuste solo per A {solo_A}, solo per B {solo_B}")
# test dei segni esatto sulle sole righe discordanti (idea del test di McNemar)
n, k = solo_A + solo_B, min(solo_A, solo_B)
p = min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n)
print(f"probabilità di uno squilibrio almeno così forte per puro caso: {p:.2f}")

# 3. Densità di intervento D = interventi / (parole / 1000), con intervallo di Poisson
def poisson_ic(x, livello=0.95):
    """Intervallo esatto (di Garwood) per un conteggio x, per bisezione."""
    def cdf(k, mu):
        return sum(math.exp(-mu) * mu ** i / math.factorial(i) for i in range(k + 1))
    def cerca(f, lo, hi):
        for _ in range(100):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if f(mid) else (lo, mid)
        return (lo + hi) / 2
    a = (1 - livello) / 2
    basso = 0.0 if x == 0 else cerca(lambda mu: 1 - cdf(x - 1, mu) < a, 0, 10 * x + 10)
    alto = cerca(lambda mu: cdf(x, mu) > a, 0, 10 * x + 10)
    return basso, alto

print()
for nome, x, parole in [("livello A, totale", 68, 969),
                        ("livello B, totale", 22, 949),
                        ("livello B, punteggiatura_errata", 7, 949)]:
    lo, hi = poisson_ic(x)
    k = 1000 / parole
    print(f"{nome}: D = {x * k:.1f}, intervallo al 95% {lo * k:.1f} - {hi * k:.1f}")

# PASSO 4: le divergenze interne di cc. 3v-4r, livello A (note editoriali)
claude = [1] * 16 + [0] * 20      # 1 = riga divergente fra le due passate
gemini = [1] * 9 + [0] * 27
for nome, v in (("Claude", claude), ("Gemini", gemini)):
    basso, alto = bootstrap(v, media)
    print(f"{nome}: {sum(v)} righe divergenti su 36, intervallo al 95% "
          f"{basso * 36:.0f} - {alto * 36:.0f} righe")
