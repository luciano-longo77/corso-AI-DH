
# --- Passo 2: una sola testa grande con gli stessi parametri ---
# Affianchiamo le colonne delle due teste: una testa di dimensione 4.
(Wq1, Wk1, Wv1), (Wq2, Wk2, Wv2) = teste["testa 1"], teste["testa 2"]
affianca = lambda A, B: [ra + rb for ra, rb in zip(A, B)]
pesi, out = testa(X, affianca(Wq1, Wq2), affianca(Wk1, Wk2), affianca(Wv1, Wv2))
print("una testa sola · riga di 'cenzo':",
      "  ".join(f"{t} {p:.2f}" for t, p in zip(token, pesi[3])))
print("uscita della testa sola per 'cenzo':", [round(x, 3) for x in out[3]])
