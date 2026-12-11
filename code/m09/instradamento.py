# Instradamento (routing) e catena con controllo (gate) sulle righe vere di A 31.
# Uso: python3 instradamento.py percorso/di/A31_diplomatica.md
# Il classificatore è un programma, non un modello: regole esplicite sui marcatori.
import re
import sys
from collections import Counter

testo = open(sys.argv[1], encoding="utf-8").read()
testo = testo.split("## Testo", 1)[1].split("\n", 1)[1]      # solo il testo
testo = testo.replace("**", "").replace("*", "").replace("(frontespizio)", "")

# Una "riga" è ciò che sta fra due barre: "/" cambio di riga, "//" cambio di carta.
righe = [r.strip() for r in re.split(r"/(?!/)|//", testo) if r.strip()]

ACCENTATI = re.compile(r"(?<!\w)(fù|frà|à|ò|dà|hà|sì|nè|fà|stà)(?!\w)")

def classifica(riga):
    """Restituisce il percorso a cui mandare la riga."""
    if "<richiamo:" in riga or re.search(r"\(c\. [0-9]+[rv]\)", riga):
        return "confine di carta"        # -> editore, sempre
    if "[?]" in riga or "[...]" in riga or "‹" in riga:
        return "dubbio o fenomeno materiale"   # -> non delegabile
    if ACCENTATI.search(riga):
        return "monosillabo accentato"   # -> più passate e controllo mirato
    if re.search(r"\((?!c\. )[^)]*\)", riga):
        return "abbreviazione sciolta"   # -> passata ordinaria con verifica N1
    return "ordinaria"                   # -> passata ordinaria

percorsi = Counter()
esempi = {}
for r in righe:
    p = classifica(r)
    percorsi[p] += 1
    esempi.setdefault(p, r)

print(f"righe trovate: {len(righe)}\n")
for p, n in percorsi.most_common():
    print(f"{n:4d}  {p:28s} es.: {esempi[p][:45]}")

# --- Catena con gate -------------------------------------------------------
# Passo B finto: toglie tutte le parentesi tonde, ma "dimentica" di trattare
# il richiamo. Il gate è un controllo in codice fra un passo e il successivo.
def passo_b_finto(diplomatico):
    t = diplomatico.replace("(", "").replace(")", "")
    return t

def gate(diplomatico, interpretativo):
    problemi = []
    if "<richiamo:" in interpretativo:
        problemi.append("richiamo ancora presente")
    carte_a = re.findall(r"c\. ?[0-9]+[rv]", diplomatico)
    carte_b = re.findall(r"c\. ?[0-9]+[rv]", interpretativo)
    if carte_a != carte_b:
        problemi.append(f"marcatori di carta: {len(carte_a)} in A, {len(carte_b)} in B")
    return problemi

campione = "il 3(z)o Vin <richiamo: cenzo> // (c. 2r) cenzo, et il 4(t)o Stefano."
uscita = passo_b_finto(campione)
print("\nuscita del passo B finto:", uscita)
print("gate:", gate(campione, uscita) or "passa")
