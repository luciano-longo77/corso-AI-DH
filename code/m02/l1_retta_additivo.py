# Il limite della retta: un modello lineare non sa rappresentare un'interazione.
# Dati costruiti: minuti per validare una riga, secondo due caratteristiche.
#   abbr = 1 se la riga ha abbreviazioni, danno = 1 se la riga è danneggiata.
dati = [((0, 0), 2.0),   # riga pulita
        ((1, 0), 3.0),   # solo abbreviazioni
        ((0, 1), 3.0),   # solo danno
        ((1, 1), 4.0)]   # abbreviazioni su riga danneggiata

def addestra(dati, passo=0.1, epoche=5000):
    # modello lineare: minuti = w1*abbr + w2*danno + b
    w1 = w2 = b = 0.0
    n = len(dati)
    for _ in range(epoche):
        g1 = sum(2 * (w1*x1 + w2*x2 + b - y) * x1 for (x1, x2), y in dati) / n
        g2 = sum(2 * (w1*x1 + w2*x2 + b - y) * x2 for (x1, x2), y in dati) / n
        gb = sum(2 * (w1*x1 + w2*x2 + b - y) for (x1, x2), y in dati) / n
        w1 -= passo * g1; w2 -= passo * g2; b -= passo * gb
    return w1, w2, b

w1, w2, b = addestra(dati)
print(f"retta migliore: minuti = {w1:.2f}*abbr + {w2:.2f}*danno + {b:.2f}")
for (x1, x2), y in dati:
    p = w1*x1 + w2*x2 + b
    print(f"  abbr={x1} danno={x2}  veri {y:5.1f}  previsti {p:5.2f}  errore {p-y:+5.2f}")
