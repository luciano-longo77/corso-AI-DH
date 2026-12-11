# Più passate aiutano? Dipende da due cose: se esiste un verificatore,
# e se gli errori delle passate vanno in direzioni diverse o nella stessa.
# Probabilità costruite per l'esempio; i conti sono esatti, non simulati.
from itertools import product
from math import prod

def con_verificatore(p, n):
    # problema verificabile (un conto, un programma con i suoi test):
    # si ritenta finché il controllo automatico non dà ragione, basta un successo
    return 1 - (1 - p) ** n

def maggioranza(dist, giusta, n):
    # probabilità che la lezione più votata sia quella giusta (i pareggi non decidono)
    esito_ok = 0.0
    for voti in product(dist, repeat=n):
        conteggio = {}
        for v in voti:
            conteggio[v] = conteggio.get(v, 0) + 1
        massimo = max(conteggio.values())
        vincitori = [v for v, c in conteggio.items() if c == massimo]
        if vincitori == [giusta]:
            esito_ok += prod(dist[v] for v in voti)
    return esito_ok

# Lettura con errori sparsi: ogni passata sbaglia in un modo suo
sparsi = {"segne": 0.4, "segno": 0.15, "segni": 0.15, "sogne": 0.15, "segue": 0.15}
# Lettura con errore allineato: tutte le passate tirano verso la forma attesa
allineati = {"segne": 0.4, "segno": 0.5, "segni": 0.1}

print(" passate | verificatore (p=0,4) | maggioranza, errori sparsi | maggioranza, errori allineati")
for n in [1, 3, 5, 7, 9]:
    print(f" {n:7d} | {con_verificatore(0.4, n):20.0%} | {maggioranza(sparsi, 'segne', n):26.0%} |"
          f" {maggioranza(allineati, 'segne', n):29.0%}")
