# Calibrazione: quando il modello dice «al 90%», ha ragione nove volte su dieci?
# Due elenchi costruiti per l'esempio: (fiducia dichiarata, lettura giusta 1 / sbagliata 0).
prima = [(0.95,1),(0.95,1),(0.9,1),(0.9,1),(0.9,0),(0.75,1),(0.7,1),(0.7,0),(0.7,1),(0.6,0),
         (0.55,1),(0.5,0),(0.5,1),(0.4,0),(0.35,0),(0.3,1),(0.3,0),(0.2,0),(0.2,0),(0.1,0)]
dopo  = [(0.99,1),(0.99,1),(0.99,1),(0.98,1),(0.98,0),(0.97,1),(0.97,1),(0.96,0),(0.95,1),(0.95,0),
         (0.95,1),(0.94,0),(0.93,1),(0.92,0),(0.9,0),(0.9,1),(0.9,0),(0.85,0),(0.8,0),(0.8,0)]

def tabella(nome, dati, fasce=((0.0, 0.5), (0.5, 0.8), (0.8, 1.01))):
    print(nome)
    ece = 0.0
    for basso, alto in fasce:
        dentro = [(c, y) for c, y in dati if basso <= c < alto]
        if not dentro:
            continue
        fiducia = sum(c for c, _ in dentro) / len(dentro)
        esattezza = sum(y for _, y in dentro) / len(dentro)
        ece += len(dentro) / len(dati) * abs(fiducia - esattezza)
        print(f"   fiducia {basso:.1f}-{min(alto, 1):.1f}: {len(dentro):2d} letture, "
              f"fiducia media {fiducia:4.0%}, giuste {esattezza:4.0%}")
    giuste = sum(y for _, y in dati)
    print(f"   giuste in tutto: {giuste} su {len(dati)};  errore di calibrazione {ece:.2f}\n")

tabella("Modello A (prima dell'ottimizzazione sulle preferenze)", prima)
tabella("Modello B (dopo)", dopo)
