# Mini-RAG senza librerie sulla Nota al testo: chunking, indice TF-IDF, recupero, prompt aumentato.
# Uso: python3 -I rag.py Nota_al_testo.md "domanda" [fisso|sezioni] [parole|trigrammi]
import math, re, sys
from collections import Counter

percorso, domanda = sys.argv[1], sys.argv[2]
taglio = sys.argv[3] if len(sys.argv) > 3 else "fisso"
unita = sys.argv[4] if len(sys.argv) > 4 else "parole"
testo = open(percorso, encoding="utf-8").read()

# 1. chunking
brani = []
for blocco in re.split(r"\n(?=##+ )", testo):
    if taglio == "sezioni":
        brani.append(" ".join(blocco.split()))          # una sezione intera = un brano
    else:
        parole = blocco.split()
        for i in range(0, len(parole), 120):             # pezzi da 120 parole
            brani.append(" ".join(parole[i:i + 120]))

# 2. rappresentazione: parole intere oppure trigrammi di caratteri
def pezzi(s):
    parole = re.findall(r"[a-zàèéìòù]+", s.lower())
    if unita == "parole":
        return parole
    return [p[i:i + 3] for p in (f"_{w}_" for w in parole) for i in range(len(p) - 2)]

df = Counter(t for b in brani for t in set(pezzi(b)))
N = len(brani)
def vettore(s):
    tf = Counter(pezzi(s))
    return {t: c * math.log((N + 1) / (df.get(t, 0) + 1)) for t, c in tf.items()}
indice = [vettore(b) for b in brani]

def coseno(u, v):
    num = sum(u[t] * v.get(t, 0) for t in u)
    den = math.sqrt(sum(x * x for x in u.values())) * math.sqrt(sum(x * x for x in v.values()))
    return num / den if den else 0.0

# 3. recupero
q = vettore(domanda)
punteggi = sorted(((coseno(q, indice[i]), i) for i in range(N)), reverse=True)[:3]
print(f"{N} brani ({taglio}, {unita}); domanda: {domanda}")
for s, i in punteggi:
    print(f"  {s:.3f} | {brani[i][:70]}…")

# 4. prompt aumentato con i due brani migliori, numerati per poterli citare
contesto = "\n".join(f"[{k + 1}] {brani[i]}" for k, (s, i) in enumerate(punteggi[:2]))
prompt = ("Rispondi solo in base ai brani numerati della Nota al testo e cita il numero del brano.\n\n"
          + contesto + f"\n\nDomanda: {domanda}")
print(f"prompt aumentato: {len(prompt.split())} parole")
