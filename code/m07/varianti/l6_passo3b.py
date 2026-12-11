# Lezione 7.6 - Come si accumulano gli errori lungo un ciclo, e quanto vale correggersi.
# Modello didattico: passi indipendenti, probabilità costanti. Prima la formula,
# poi una simulazione che la verifica, poi la differenza fra "almeno una volta" e "ogni volta".
import random

def successo(p, n, q=0.0):
    """Probabilità che n passi vadano tutti a buon fine. Un passo fallisce con
    probabilità 1-p; l'errore viene notato e corretto con probabilità q."""
    fallimento_definitivo = (1 - p) * (1 - q)
    return (1 - fallimento_definitivo) ** n

print("passi   p=0,95   p=0,99   p=0,95 con correzione q=0,6")
for n in [1, 5, 10, 20, 50]:
    print(f"{n:5d}   {successo(0.95, n):6.2f}   {successo(0.99, n):6.2f}   {successo(0.95, n, 0.6):6.2f}")

# Simulazione: 10.000 esecuzioni di un agente da 20 passi.
random.seed(31)
def simula(p, n, q, prove=10_000):
    riusciti = 0
    for _ in range(prove):
        ok = True
        for _ in range(n):
            if random.random() > p and random.random() > q:   # sbaglia e non se ne accorge
                ok = False
                break
        riusciti += ok
    return riusciti / prove

print(f"\nsimulazione, 20 passi, p=0,95:        {simula(0.95, 20, 0.0):.3f}  (formula {successo(0.95, 20):.3f})")
print(f"simulazione, 20 passi, p=0,95, q=0,6: {simula(0.95, 20, 0.6):.3f}  (formula {successo(0.95, 20, 0.6):.3f})")

# Ripetere un compito k volte: "riesce almeno una volta" contro "riesce ogni volta".
s = successo(0.95, 20, 0.6)
print("\nk   almeno una volta   tutte le volte")
for k in [1, 2, 4, 8]:
    print(f"{k}   {1 - (1 - s) ** k:16.2f}   {s ** k:14.2f}")

# --- Passo 3: errori indipendenti ed errori condivisi su 36 righe, due passate.
def unita(righe=36, indipendente=0.10, condiviso=0.05, prove=2000):
    visibili = invisibili = 0
    for _ in range(prove):
        for _ in range(righe):
            if random.random() < condiviso:          # la stessa attesa agisce su entrambe
                invisibili += 1                      # le passate concordano, ed è sbagliato
                continue
            e1 = random.random() < indipendente
            e2 = random.random() < indipendente
            if e1 or e2:
                visibili += 1                        # semplificazione: due errori indipendenti divergono
    return visibili / prove, invisibili / prove

v, i = unita(indipendente=0.05)
print(f"\nper unità di 36 righe: {v:.1f} righe divergenti (si vedono), {i:.1f} righe concordi ma sbagliate (non si vedono)")
