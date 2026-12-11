# Confronta due passate riga per riga e conta le righe divergenti.
# Uso: python3 confronta.py passata1.txt passata2.txt
import sys

with open(sys.argv[1], encoding="utf-8") as f:
    a = f.read().splitlines()
with open(sys.argv[2], encoding="utf-8") as f:
    b = f.read().splitlines()

divergenti = 0
for n, (x, y) in enumerate(zip(a, b), start=1):
    if x != y:
        divergenti += 1
        print(f"riga {n}:\n  K1: {x}\n  K2: {y}")
if len(a) != len(b):
    print(f"attenzione: le passate hanno {len(a)} e {len(b)} righe")
print(f"righe divergenti: {divergenti} su {min(len(a), len(b))}")
