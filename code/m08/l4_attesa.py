# L'attesa e l'immagine: come il contesto sposta la lettura.
# Modello giocattolo (numeri inventati): per ogni luogo dubbio ci sono due
# letture, una "regolare" (la forma standard) e una "irregolare".
#   P(lettura | immagine, contesto) è proporzionale a P(immagine | lettura) * P(lettura | contesto)
# La verosimiglianza viene dall'immagine; il prior viene dal contesto.

def prior_irregolare(irregolari_visti, forme_viste, a=1, b=9):
    """Quanto ci si aspetta una forma irregolare dopo aver visto il contesto.
    Senza contesto vale a / (a + b) = 10%: la lingua standard domina."""
    return (a + irregolari_visti) / (a + b + forme_viste)

def leggi(luogo, p_img_regolare, p_img_irregolare, p_irr):
    v_reg = p_img_regolare * (1 - p_irr)
    v_irr = p_img_irregolare * p_irr
    post = v_irr / (v_reg + v_irr)
    scelta = luogo["irregolare"] if post > 0.5 else luogo["regolare"]
    giusto = "giusto" if scelta == luogo["testimone"] else "SBAGLIATO"
    return scelta, post, giusto

# Due luoghi di cc. 4v-5r. Che cosa "dice" l'immagine (inventato):
luoghi = [
    {"regolare": "Collegio", "irregolare": "Colleggio", "testimone": "Colleggio",
     "img": (0.3, 0.7)},     # l'immagine favorisce la geminata
    {"regolare": "Ignatio",  "irregolare": "Ygnatio",   "testimone": "Ignatio",
     "img": (0.55, 0.45)},   # I e Y si somigliano in questa mano: immagine ambigua
]

sessioni = {
    "cieca (nessun contesto)":         prior_irregolare(0, 0),
    "contesto esteso (note, profilo)": prior_irregolare(30, 40),
}

for nome, p_irr in sessioni.items():
    print(f"sessione {nome}: attesa di irregolarità {p_irr:.0%}")
    for l in luoghi:
        scelta, post, esito = leggi(l, *l["img"], p_irr)
        print(f"   {scelta:<10} P(irregolare) = {post:4.0%}   {esito}")
