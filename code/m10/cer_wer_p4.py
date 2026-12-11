# CER e WER con la distanza di Levenshtein, e l'allineamento che la giustifica.
# Le righe di riferimento sono della diplomatica validata di A 31 (c. 4r, c. 5r).
# Le righe "del modello" sono COSTRUITE mettendo insieme errori documentati
# nelle note editoriali (segno per segne, fù per fu, Collegio, un altra...).

def allinea(ref, hyp):
    """Distanza di Levenshtein fra due sequenze e lista delle operazioni."""
    n, m = len(ref), len(hyp)
    D = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        D[i][0] = i
    for j in range(m + 1):
        D[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            costo = 0 if ref[i - 1] == hyp[j - 1] else 1
            D[i][j] = min(D[i - 1][j] + 1,          # cancellazione
                          D[i][j - 1] + 1,          # inserzione
                          D[i - 1][j - 1] + costo)  # sostituzione o uguale
    # ripercorre la tabella all'indietro per ricostruire le operazioni
    ops, i, j = [], n, m
    while i > 0 or j > 0:
        if i > 0 and j > 0 and D[i][j] == D[i - 1][j - 1] + (ref[i - 1] != hyp[j - 1]):
            if ref[i - 1] != hyp[j - 1]:
                ops.append(("S", ref[i - 1], hyp[j - 1]))
            i, j = i - 1, j - 1
        elif i > 0 and D[i][j] == D[i - 1][j] + 1:
            ops.append(("C", ref[i - 1], "")); i -= 1
        else:
            ops.append(("I", "", hyp[j - 1])); j -= 1
    return D[n][m], ops[::-1]

def cer(ref, hyp):
    d, ops = allinea(list(ref), list(hyp))
    return d / len(ref), ops

def wer(ref, hyp):
    d, ops = allinea(ref.split(), hyp.split())
    return d / len(ref.split()), ops

coppie = [
    ("diede segne della futura Santità", "diede segno della futura Santità"),
    ("cose di deuotione, fu sempre diuotis/", "cose di deuotione, fù sempre diuotis/"),
    ("Gesù, à fondare, Colleggio e Casa /", "Gesù, à fondare Collegio e Casa /"),
    ("maritarla in compagnia di un'altra /", "maritarla in compagnia di un altra /"),
    ("francesco Riata della Compagnia", "francesco Biata della Compagnia"),
]
for ref, hyp in coppie:
    c, ops_c = cer(ref, hyp)
    w, ops_w = wer(ref, hyp)
    print(f"RIF  {ref}\nMOD  {hyp}")
    print(f"     CER {c:.1%}  operazioni {ops_c}")
    print(f"     WER {w:.1%}  operazioni {ops_w}\n")

# Il CER di un intero brano: si sommano le distanze e si divide per i caratteri.
tot_d = sum(allinea(list(r), list(h))[0] for r, h in coppie)
tot_n = sum(len(r) for r, h in coppie)
print(f"brano di {len(coppie)} righe: {tot_d} operazioni su {tot_n} caratteri, CER {tot_d / tot_n:.1%}")

# PASSO 2: normalizzare prima di misurare
import string
def normalizza(s):
    s = s.lower()
    return "".join(ch for ch in s if ch not in string.punctuation + "/")
tot_d = sum(allinea(list(normalizza(r)), list(normalizza(h)))[0] for r, h in coppie)
tot_n = sum(len(normalizza(r)) for r, h in coppie)
print(f"normalizzato: {tot_d} operazioni su {tot_n} caratteri, CER {tot_d / tot_n:.1%}")

# PASSO 4: una tassonomia automatica (grossolana) delle operazioni
import unicodedata
def base(ch):
    return "".join(c for c in unicodedata.normalize("NFD", ch)
                   if not unicodedata.combining(c))
def classe(op):
    tipo, r, h = op
    segni = set(string.punctuation + " /")
    if r in segni or h in segni:
        return "punteggiatura o spazio"
    if tipo == "S" and base(r) == base(h) and r != h:
        return "accento"
    if tipo == "S" and r.lower() == h.lower():
        return "maiuscola"
    return "lettera"
from collections import Counter
conteggio = Counter()
for r, h in coppie:
    for op in allinea(list(r), list(h))[1]:
        conteggio[classe(op)] += 1
print(dict(conteggio))
