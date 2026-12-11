# Contaminazione: quanto di un testo di prova compare già in un testo "visto"?
# Si contano le sequenze di n parole consecutive (n-grammi) in comune.
# Il testo "visto" è un brano reale della diplomatica di A 31 (c. 4r);
# le due "uscite" sono COSTRUITE per l'esercizio.

def ngrammi(testo, n):
    parole = [p.strip(".,;:").lower() for p in testo.split()]
    return {tuple(parole[i:i + n]) for i in range(len(parole) - n + 1)}

def sovrapposizione(prova, visto, n):
    a, b = ngrammi(prova, n), ngrammi(visto, n)
    return len(a & b) / len(a) if a else 0.0

visto = ("Riglione. Si hà hauuto notitia da un sommario della uita e morte di "
         "essa Venerabil Madre scritto à mano in lingua latina dal Reuerendo P(ad)re "
         "francesco Riata della Compagnia di Gesù, quale tenino nelli scritti "
         "della Casa professa di essa Compagnia nella Città di Palermo; dice come "
         "nelli primi anni della sua infancia diede segne della futura Santità")

# uscita 1: riproduce il testo pubblicato, compresi gli scioglimenti fra parentesi
uscita_1 = ("Si hà hauuto notitia da un sommario della uita e morte di essa "
            "Venerabil Madre scritto à mano in lingua latina dal Reuerendo P(ad)re "
            "francesco Riata della Compagnia di Gesù")
# uscita 2: una lettura indipendente, con le sue oscillazioni
uscita_2 = ("Si ha hauuto notitia da un summario della vita e morte di essa "
            "Venerabil Madre scritta a mano in lingua latina dal Reuerendo Padre "
            "Francesco Biata della Compagnia di Giesù")

for n in (1, 3, 5, 8, 13):
    print(f"n = {n}:  uscita 1 {sovrapposizione(uscita_1, visto, n):5.0%}"
          f"   uscita 2 {sovrapposizione(uscita_2, visto, n):5.0%}")
