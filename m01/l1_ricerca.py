
# Passo 3: imparare per tentativi. Proviamo tutte le combinazioni di una griglia.
migliore = None
tentativi = 0
for i in range(41):                 # w da 0,0 a 4,0 a passi di 0,1
    for j in range(41):             # b da 0,0 a 20,0 a passi di 0,5
        w_prova, b_prova = i * 0.1, j * 0.5
        e = errore_medio(w_prova, b_prova)
        tentativi += 1
        if migliore is None or e < migliore[0]:
            migliore = (e, w_prova, b_prova)
print(f"\n{tentativi} tentativi; migliore: w={migliore[1]:.1f}, b={migliore[2]:.1f}, errore medio {migliore[0]:.2f}")
