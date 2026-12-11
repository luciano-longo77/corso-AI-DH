# Sotto-agenti, voto a maggioranza e indipendenza degli errori.
# Simulazione costruita: 36 righe per unità, come le unità di A 31,
# ma probabilità scelte a mano, non misurate.
import random
from collections import Counter

RIGHE = 36
Q_TRAPPOLA = 0.30     # quota di righe in cui il prior di una famiglia "attende" una forma sbagliata
P_ERR_TRAPPOLA = 0.90 # su quelle righe la passata cade nella forma attesa
P_ERR_CASO = 0.10     # sulle altre righe sbaglia ogni tanto, in modo casuale

def unita(rng, famiglie):
    """Per ogni famiglia di modelli, l'insieme delle righe-trappola di questa unità."""
    return {f: {i for i in range(RIGHE) if rng.random() < Q_TRAPPOLA} for f in famiglie}

def passata(rng, trappole_famiglia, forma_attesa):
    lezioni = []
    for i in range(RIGHE):
        if i in trappole_famiglia and rng.random() < P_ERR_TRAPPOLA:
            lezioni.append(forma_attesa)             # lo stesso errore, sempre
        elif rng.random() < P_ERR_CASO:
            lezioni.append(f"svista{rng.randint(1, 50)}")  # errore casuale
        else:
            lezioni.append("giusta")
    return lezioni

def voto(lezioni):
    (forma, n), = Counter(lezioni).most_common(1)
    if n <= len(lezioni) // 2:              # serve più della metà dei voti
        return "nessuna maggioranza"
    return "giusta" if forma == "giusta" else "sbagliata"

def esperimento(nome, famiglie_delle_passate, attesa_comune=False, prove=2000, seme=1):
    rng = random.Random(seme)
    esiti, singola = Counter(), 0
    for _ in range(prove):
        trappole = unita(rng, dict.fromkeys(famiglie_delle_passate))   # ordine stabile
        # attesa_comune: tutte le famiglie, se sbagliano, sbagliano verso la stessa forma
        passate = [passata(rng, trappole[f], "attesa" if attesa_comune else "attesa_" + f)
                   for f in famiglie_delle_passate]
        singola += sum(l == "giusta" for l in passate[0])
        for i in range(RIGHE):
            esiti[voto([p[i] for p in passate])] += 1
    tot = prove * RIGHE
    print(f"{nome:31s} una passata {singola / tot:5.1%} | maggioranza giusta "
          f"{esiti['giusta'] / tot:5.1%}  sbagliata {esiti['sbagliata'] / tot:5.1%}  "
          f"assente {esiti['nessuna maggioranza'] / tot:5.1%}")

esperimento("3 passate, stesso modello", ["C", "C", "C"])
esperimento("3 famiglie, attese diverse", ["C", "G", "X"])
esperimento("3 famiglie, stessa forma attesa", ["C", "G", "X"], attesa_comune=True)
esperimento("2 dello stesso + 1 diverso", ["C", "C", "G"])

p = 0.70
print(f"\nformula per passate indipendenti, p = {p}: "
      f"p³ + 3p²(1−p) = {p**3 + 3 * p**2 * (1 - p):.3f}")

# Quanto contesto risparmia il principale delegando a sotto-agenti?
FILE, TOKEN_FILE, TOKEN_RIASSUNTO, TOKEN_ISTRUZIONI = 12, 3000, 300, 400
diretto = FILE * TOKEN_FILE
delegato = FILE * (TOKEN_ISTRUZIONI + TOKEN_RIASSUNTO)
print(f"\ncontesto del principale: legge tutto {diretto} token, "
      f"delega a {FILE} sotto-agenti {delegato} token")
print(f"token elaborati in totale con la delega: {delegato + FILE * (TOKEN_ISTRUZIONI + TOKEN_FILE)}")
