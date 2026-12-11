# Perché il voto fra passate ratifica il bias, e che cosa cambia con una fonte
# che sbaglia nel verso opposto. SIMULAZIONE: i parametri sono inventati,
# scelti solo per avere errori della forma osservata nelle note editoriali di A 31.
import random
from collections import Counter

random.seed(7)
RIGHE = 20000
P_TRAPPOLA = 0.3      # righe in cui c'è una forma standard "a una lettera" (segne/segno)
STABILITA = 0.8       # probabilità che una passata ripeta la scelta del proprio modello

def scelta_cieca(trappola):
    if trappola:
        return "standard" if random.random() < 0.7 else "giusta"
    return "giusta" if random.random() < 0.95 else f"svista{random.randint(1, 99)}"

def scelta_contesto(trappola):
    if trappola:
        return "standard" if random.random() < 0.1 else "giusta"
    return "irregolare" if random.random() < 0.1 else "giusta"

def passate(modello, k, trappola):
    """k passate dello stesso modello: tendono a ripetere la stessa scelta."""
    preferita = modello(trappola)
    return [preferita if random.random() < STABILITA else modello(trappola) for _ in range(k)]

def voto(forme):
    conta = Counter(forme).most_common()
    if len(conta) > 1 and conta[0][1] == conta[1][1]:
        return "pareggio"
    vincente = conta[0][0]
    return vincente if vincente in ("giusta", "standard") else "altro errore"

CONFIGURAZIONI = {
    "2 ciechi x 2 passate":         [(scelta_cieca, 2), (scelta_cieca, 2)],
    "2 ciechi x 4 passate":         [(scelta_cieca, 4), (scelta_cieca, 4)],
    "3 ciechi x 1 (bias allineati)": [(scelta_cieca, 1)] * 3,
    "2 ciechi + contesto x 1":      [(scelta_cieca, 1), (scelta_cieca, 1), (scelta_contesto, 1)],
}

print("righe su 36, secondo l'esito del voto a maggioranza semplice")
print(f"{'configurazione':<30} {'giusta':>7} {'standard':>9} {'altro errore':>13} {'pareggio':>9}")
for nome, fonti in CONFIGURAZIONI.items():
    esiti = Counter()
    for _ in range(RIGHE):
        trappola = random.random() < P_TRAPPOLA
        forme = [f for modello, k in fonti for f in passate(modello, k, trappola)]
        esiti[voto(forme)] += 1
    print(f"{nome:<30} " + " ".join(f"{36 * esiti[e] / RIGHE:{w}.1f}"
                                      for e, w in (("giusta", 7), ("standard", 9), ("altro errore", 13), ("pareggio", 9))))
