# Lo stesso compito eseguito da un workflow e da un "agente" simulato.
# Il modello è finto: una politica casuale scritta a mano al posto della rete
# neurale. Serve a vedere che cosa cambia quando il percorso lo sceglie il modello.
import random
from collections import Counter

PASSI = ["leggi_diplomatica", "applica_norma", "controlla_marcatori", "scrivi_log"]
P_GIUSTO = 0.75      # probabilità che l'agente scelga il passo che serve davvero
P_FINE = 0.08        # probabilità, a ogni giro, di dichiarare finito il compito
LIMITE = 12          # limite di passi imposto dall'harness

def workflow():
    return list(PASSI)                      # il percorso è scritto nel codice

def agente(rng):
    fatti, percorso = set(), []
    while len(percorso) < LIMITE:
        if rng.random() < P_FINE:           # chiusura (forse prematura)
            return percorso, "dichiarato finito"
        mancanti = [p for p in PASSI if p not in fatti]
        if not mancanti:
            return percorso, "dichiarato finito"
        if rng.random() < P_GIUSTO:
            azione = mancanti[0]
        else:
            azione = rng.choice(PASSI)      # passo inutile o ripetuto
        percorso.append(azione)
        fatti.add(azione)
    return percorso, "fermato dal limite"

def completo(percorso):
    return all(p in percorso for p in PASSI)

print("workflow:", " -> ".join(workflow()))
print()

rng = random.Random(42)
corse = [agente(rng) for _ in range(1000)]
lunghezze = [len(p) for p, _ in corse]
percorsi_distinti = Counter(tuple(p) for p, _ in corse)
print("agente, 1000 esecuzioni dello stesso compito")
print(f"  passi in media:          {sum(lunghezze) / len(lunghezze):.2f}")
print(f"  passi minimo / massimo:  {min(lunghezze)} / {max(lunghezze)}")
print(f"  percorsi diversi:        {len(percorsi_distinti)}")
print(f"  compito completo:        {sum(completo(p) for p, _ in corse) / 10:.1f}%")
print(f"  fermati dal limite:      {sum(m == 'fermato dal limite' for _, m in corse) / 10:.1f}%")
print("  i tre percorsi più frequenti:")
for perc, n in percorsi_distinti.most_common(3):
    print(f"    {n:4d} volte  {' -> '.join(perc) if perc else '(nessun passo)'}")
print()

print("affidabilità di una catena di k passi, ciascuno riuscito con probabilità p")
for p in (0.99, 0.95, 0.90):
    print(f"  p = {p:.2f}: " + "  ".join(f"k={k}: {p ** k:.2f}" for k in (4, 10, 20)))
