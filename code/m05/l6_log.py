# Conta gli eventi del log della prima applicazione per tipo d'errore e per livello.
# Uso: python3 log.py percorso/di/Archive/data/csv/LOG_ERRORI.csv
import csv, sys
from collections import Counter

with open(sys.argv[1], encoding="utf-8-sig") as f:
    righe = list(csv.DictReader(f))

per_tipo = Counter((r["TIPO_ERRORE"], r["LIVELLO"]) for r in righe)
print(f"{len(righe)} eventi\n")
print(f"{'tipo di errore':34s} {'A':>4s} {'B':>4s}")
for tipo in sorted({t for t, _ in per_tipo}, key=lambda t: -(per_tipo[(t, 'A')] + per_tipo[(t, 'B')])):
    print(f"{tipo:34s} {per_tipo[(tipo, 'A')]:4d} {per_tipo[(tipo, 'B')]:4d}")
