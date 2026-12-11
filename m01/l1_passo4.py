# Un modello con due manopole: minuti = w * righe + b
# Dati COSTRUITI per l'esercizio: otto carte, righe e minuti di validazione.
carte = [(18, 44), (20, 45), (22, 51), (25, 55),
         (28, 63), (30, 64), (33, 73), (36, 77)]

def modello(righe, w, b):
    return w * righe + b

def errore_medio(w, b):
    # media degli scarti in valore assoluto: "di quanti minuti sbaglio, in media"
    return sum(abs(modello(x, w, b) - y) for x, y in carte) / len(carte)

w, b = 1.5, 15.0         # una teoria a priori: un minuto e mezzo a riga, un quarto d'ora fisso
print(f"teoria w={w}, b={b}")
for x, y in carte:
    p = modello(x, w, b)
    print(f"  {x:2d} righe: previsti {p:5.1f}, veri {y:3d}, scarto {p - y:+5.1f}")
print(f"errore medio: {errore_medio(w, b):.2f} minuti")

# Passo 3: imparare per tentativi. Proviamo tutte le combinazioni di una griglia.
migliore = None
tentativi = 0
for i in range(1):                  # w bloccato a 0: il modello è una costante
    for j in range(201):            # b da 0 a 100 a passi di 0,5
        w_prova, b_prova = i * 0.1, j * 0.5
        e = errore_medio(w_prova, b_prova)
        tentativi += 1
        if migliore is None or e < migliore[0]:
            migliore = (e, w_prova, b_prova)
print(f"\n{tentativi} tentativi; migliore: w={migliore[1]:.1f}, b={migliore[2]:.1f}, errore medio {migliore[0]:.2f}")
