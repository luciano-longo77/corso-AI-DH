# Il pre-addestramento in miniatura: un solo contesto, cinque candidati,
# e la discesa del gradiente che alza la probabilita' del token vero.
import math

candidati = ["segno", "segni", "segne", "segnale", "sogno"]
logit = [2.0, 1.2, -0.5, 0.3, 0.0]     # punteggi grezzi iniziali (inventati)
vero = "segne"                          # cio' che il testimone scrive davvero (c. 4r)
passo = 0.5                             # tasso di apprendimento

def softmax(v):
    m = max(v); e = [math.exp(x - m) for x in v]; s = sum(e)
    return [x / s for x in e]

def mostra(titolo, p):
    print(titolo)
    for c, x in zip(candidati, p):
        print(f"   {c:8s} {x:6.1%}")

p = softmax(logit)
mostra("Contesto: «diede ...»  (prima dell'addestramento)", p)
i = candidati.index(vero)
print(f"perdita = -ln P({vero}) = -ln {p[i]:.3f} = {-math.log(p[i]):.2f}\n")

for t in range(1, 6):
    p = softmax(logit)
    # gradiente dell'entropia incrociata rispetto ai logit: p - 1 sul vero, p altrove
    grad = [pk - (1 if k == i else 0) for k, pk in enumerate(p)]
    logit = [l - passo * g for l, g in zip(logit, grad)]
    p = softmax(logit)
    print(f"passo {t}: P({vero}) = {p[i]:5.1%}   perdita = {-math.log(p[i]):.2f}")

mostra("\nDopo cinque passi:", softmax(logit))
