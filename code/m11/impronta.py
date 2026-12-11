# Impronta digitale di file e dichiarazione d'ambiente: che cosa resta fisso e che cosa no.
import hashlib, sys

def impronta(dati):
    return hashlib.sha256(dati).hexdigest()[:16]   # bastano 16 cifre per riconoscerlo

print("1. Impronte dei file")
for percorso in sys.argv[1:]:
    dati = open(percorso, "rb").read()
    parole = len(dati.decode("utf-8").split())
    print(f"  {impronta(dati)}  {len(dati):>6} byte  {parole:>5} parole  {percorso}")

print("\n2. Basta un carattere")
dati = open(sys.argv[1], "rb").read()
variante = dati + b" "                               # uno spazio in fondo
print("  originale:       ", impronta(dati))
print("  con uno spazio:  ", impronta(variante))

print("\n3. Dichiarazione d'ambiente di due tratti dello stesso lotto")
tratto_1 = {"unita": "1-4", "modello_claude": "claude-opus-4-8",
            "modello_gemini": "Hydrogen Thinking", "prompt_A": "v1.4",
            "prompt_B": "v2.1", "nota_al_testo": "1.0", "modalita": "sub-agenti"}
tratto_2 = {"unita": "5-6", "modello_claude": "Opus 5",
            "modello_gemini": "Hydrogen Thinking", "prompt_A": "v1.5",
            "prompt_B": "v2.2", "nota_al_testo": "1.0", "modalita": "chat indipendenti"}
for campo in tratto_1:
    segno = "  =" if tratto_1[campo] == tratto_2[campo] else "  ≠"
    print(f"{segno} {campo:<15} {tratto_1[campo]:<20} {tratto_2[campo]}")
