# Stabilità e accuratezza sono due grandezze diverse.
# Simulazione COSTRUITA: un "modello" legge 36 righe. Tre tipi di riga:
#  - facili (20): legge giusto con probabilità 0,97;
#  - difficili (10): la scrittura è ambigua, legge giusto con probabilità 0,5,
#    altrimenti sceglie a caso fra tre letture sbagliate;
#  - attese (6): la forma del testimone è insolita (come "segne", "fu"):
#    con probabilità 0,9 il modello scrive la forma standard, sempre la stessa.
import random
from collections import Counter

random.seed(3)
TIPI = ["facile"] * 20 + ["difficile"] * 10 + ["attesa"] * 6

def leggi(tipo, bias="standard"):
    if tipo == "facile":
        return "giusta" if random.random() < 0.97 else "svista"
    if tipo == "difficile":
        return "giusta" if random.random() < 0.5 else random.choice(["x", "y", "z"])
    # riga "attesa": il bias decide in che direzione si sbaglia
    if bias == "standard":
        return "standard" if random.random() < 0.6 else "giusta"
    return "giusta" if random.random() < 0.8 else "iper"   # fonte con bias diverso

def passata(bias="standard"):
    return [leggi(t, bias) for t in TIPI]

def errori(p):
    return sum(x != "giusta" for x in p)

def divergenze(p, q):
    return sum(a != b for a, b in zip(p, q))

def maggioranza(passate):
    esito = []
    for righe in zip(*passate):
        (forma, voti), = Counter(righe).most_common(1)
        esito.append(forma if voti > len(righe) / 2 else "pareggio")
    return esito

p1, p2 = passata(), passata()
print(f"due passate: errori {errori(p1)} e {errori(p2)}, righe divergenti {divergenze(p1, p2)}")

for K in (3, 5, 9, 25, 51):
    esito = maggioranza([passata() for _ in range(K)])
    sbagliate = sum(x not in ("giusta", "pareggio") for x in esito)
    attese = sum(x == "standard" for x in esito)
    print(f"maggioranza su K = {K}: righe sbagliate {sbagliate}, "
          f"di cui 'attese' {attese}, pareggi {esito.count('pareggio')}")

# Seconda fonte con un bias diverso sulle righe attese
miste = [passata(), passata(), passata("altro"), passata("altro"), passata("altro")]
esito = maggioranza(miste)
sbagliate = sum(x not in ("giusta", "pareggio") for x in esito)
print(f"maggioranza su 5 passate da due fonti: righe sbagliate {sbagliate}, "
      f"di cui 'attese' {sum(x == 'standard' for x in esito)}, "
      f"pareggi {esito.count('pareggio')}")
