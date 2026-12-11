# L'affinamento supervisionato insegna a imitare: un modello minimo che impara,
# dalle dimostrazioni, quando scrivere [?] davanti a un punto difficile.
# Tutti i numeri sono costruiti per l'esempio, non misurati su un modello vero.

# Dimostrazioni: (tipo di punto, risposta esemplare) contate per categoria.
dimostrazioni = {
    "leggibile": {"lettura": 180, "[?]": 0},
    "sbiadito":  {"lettura": 20,  "[?]": 0},    # chi ha scritto gli esempi non segnala mai
}

def p_segnala(tipo):
    # stima con lisciatura (+1 / +2): la frequenza di [?] nelle dimostrazioni
    c = dimostrazioni[tipo]
    return (c["[?]"] + 1) / (c["lettura"] + c["[?]"] + 2)

# Collaudo: 100 punti di una carta, 80 leggibili e 20 sbiaditi.
# Su un punto sbiadito, una lettura tentata è giusta solo una volta su due.
collaudo = {"leggibile": (80, 0.98), "sbiadito": (20, 0.50)}

errori_silenziosi = segnalati = 0.0
for tipo, (quanti, p_giusta) in collaudo.items():
    ps = p_segnala(tipo)
    segnalati += quanti * ps
    errori_silenziosi += quanti * (1 - ps) * (1 - p_giusta)
    print(f"{tipo:10s} P([?]) = {ps:5.1%}   segnalati {quanti * ps:4.1f} su {quanti}")

print(f"\nsu 100 punti: {segnalati:4.1f} segnalati con [?], "
      f"{errori_silenziosi:4.1f} letture sbagliate senza segnale")
