# Una "testa di induzione" costruita a mano, in due strati.
# Strato 1: ogni posizione guarda quella prima e annota il token che c'era.
# Strato 2: l'ultima posizione cerca le posizioni il cui token precedente è
#   uguale al token attuale, e copia il token che stava lì.
# Le tabelle non sono apprese: sono scritte a mano per mostrare il meccanismo.
import math

testo = "il 3(z)o Vin cenzo et il 4(t)o Stefano . il 3(z)o Vin"
seq = testo.split()
vocab = sorted(set(seq))
NETTEZZA = 10.0     # quanto sono "decise" le query: alto = sguardo quasi secco

def softmax(v):
    m = max(v); e = [math.exp(x - m) for x in v]; s = sum(e)
    return [x / s for x in e]

def uno(tok):                      # vettore "uno-su-tutti" per un token
    return [1.0 if t == tok else 0.0 for t in vocab]

n = len(seq)
# Strato 1: la posizione i guarda la posizione i-1 (la posizione è data come
# etichetta: come la si codifica davvero è l'argomento della lezione 4.4).
precedente = []
for i in range(n):
    if i == 0:
        precedente.append([0.0] * len(vocab))      # nessuno prima del primo
        continue
    punteggi = [NETTEZZA if j == i - 1 else 0.0 for j in range(i + 1)]
    pesi = softmax(punteggi)
    precedente.append([sum(pesi[j] * uno(seq[j])[k] for j in range(i + 1))
                       for k in range(len(vocab))])

# Strato 2: query = token attuale; chiavi = "token precedente" scritto dallo
# strato 1; valori = token della posizione guardata.
i = n - 1
q = [NETTEZZA * x for x in uno(seq[i])]
punteggi = [sum(a * b for a, b in zip(q, precedente[j])) for j in range(i + 1)]
pesi = softmax(punteggi)

print("ultima parola:", seq[i])
print("dove guarda la testa di induzione (pesi sopra 0.05):")
for j in range(i + 1):
    if pesi[j] > 0.05:
        print(f"  posizione {j:2d} '{seq[j]}'  peso {pesi[j]:.2f}")
voto = {t: 0.0 for t in vocab}
for j in range(i + 1):
    voto[seq[j]] += pesi[j]
migliore = max(voto, key=voto.get)
print(f"token copiato in uscita: '{migliore}' (peso {voto[migliore]:.2f})")
