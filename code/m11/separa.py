# Dividere gli esempi fra addestramento e prova: righe mescolate o carte contigue?
# Misura quante parole della prova un modello "a memoria" avrebbe già visto.
import random, re, sys

testo = open(sys.argv[1], encoding="utf-8").read()
testo = testo.split("## Testo")[1]                       # solo il testo, non le convenzioni
carte = re.split(r"\*\*\((frontespizio|c\. \d+[rv])\)\*\*", testo)
righe = []                                               # (carta, riga)
for nome, corpo in zip(carte[1::2], carte[2::2]):
    for riga in corpo.split(" / "):
        parole = re.findall(r"[a-zàèéìòù]+", riga.lower())
        if parole:
            righe.append((nome, parole))
print(f"{len(righe)} righe in {len(set(c for c, _ in righe))} carte")

def copertura(prova, addestramento):
    visto = {p for _, ps in addestramento for p in ps}
    tutte = [p for _, ps in prova for p in ps]
    return 100 * sum(p in visto for p in tutte) / len(tutte), len(tutte)

# a) righe mescolate: il 20% delle righe, prese a caso, va in prova (200 sorteggi)
random.seed(31)
k = len(righe) // 5
risultati = []
for _ in range(200):
    mescolate = righe[:]
    random.shuffle(mescolate)
    risultati.append(copertura(mescolate[:k], mescolate[k:])[0])
print(f"righe mescolate:  già viste in media {sum(risultati) / 200:.1f}% "
      f"(da {min(risultati):.1f}% a {max(risultati):.1f}%)")

# b) carte contigue: ogni coppia di facciate affacciate, a turno, va in prova
nomi = list(dict.fromkeys(c for c, _ in righe))
for i in range(2, len(nomi) - 1, 2):            # 1v-2r, 2v-3r, 3v-4r, 4v-5r
    tenute = {nomi[i], nomi[i + 1]}
    prova = [r for r in righe if r[0] in tenute]
    addestr = [r for r in righe if r[0] not in tenute]
    c, n = copertura(prova, addestr)
    print(f"carte {nomi[i]}–{nomi[i + 1][3:]} in prova: {n:>3} parole, già viste {c:.1f}%")
