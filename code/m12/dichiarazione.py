# Controlla una bozza di dichiarazione d'uso dell'AI.
# Uso: python3 -I dichiarazione.py bozza.txt /percorso/note-editoriali.md
# Verifica: lunghezza, presenza dei quattro elementi, e che ogni versione o modello
# citato compaia davvero nelle note editoriali (il documento che registra il lavoro).
import re, sys

bozza = open(sys.argv[1], encoding="utf-8").read()
note = open(sys.argv[2], encoding="utf-8").read()

parole = len(bozza.split())
print(f"parole: {parole} {'(ok)' if parole <= 200 else '(oltre 200)'}")

ELEMENTI = {
    "che cosa ha fatto la macchina": r"bozz|trascri",
    "modelli": r"Claude|Gemini",
    "versioni dei prompt": r"Prompt [AB] v\d+\.\d+",
    "date": r"\d{4}-\d{2}-\d{2}|novembre|dicembre",
    "che cosa ha deciso l'editore": r"editor",
    "dove sono i dati": r"repository|log|doi|https?://",
}
for nome, schema in ELEMENTI.items():
    print(f"  {'presente' if re.search(schema, bozza, re.I) else 'MANCA   '}  {nome}")

citate = set(re.findall(r"Prompt [AB] v\d+\.\d+|Opus \d+(?:\.\d+)?|Hydrogen Thinking", bozza))
for c in sorted(citate):
    print(f"  {'trovata nelle note' if c in note else 'NON nelle note    '}  {c}")
