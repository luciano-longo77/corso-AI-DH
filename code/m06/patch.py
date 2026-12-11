# Un'immagine diventa token visivi: ridimensionamento e patch.
# La regola di ridimensionamento è quella documentata da Anthropic per Claude
# (patch di 28 pixel; due fasce di limiti); altri fornitori hanno regole proprie.
import math

def token_visivi(w, h):
    return math.ceil(w / 28) * math.ceil(h / 28)

def ridimensiona(w, h, lato_max, token_max):
    def entra(w, h):
        return (math.ceil(w / 28) * 28 <= lato_max and math.ceil(h / 28) * 28 <= lato_max
                and token_visivi(w, h) <= token_max)
    if entra(w, h):
        return w, h
    if h > w:
        h2, w2 = ridimensiona(h, w, lato_max, token_max)
        return w2, h2
    proporzione = w / h
    lo, hi = 1, w
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if entra(mid, max(round(mid / proporzione), 1)):
            lo = mid
        else:
            hi = mid
    return lo, max(round(lo / proporzione), 1)

FASCE = {"standard": (1568, 1568), "alta risoluzione": (2576, 4784)}
IMMAGINI = {"una facciata": (3000, 4000), "due facciate affiancate": (6000, 4000)}
RIGHE_PER_FACCIATA = 18

for nome_img, (w, h) in IMMAGINI.items():
    print(f"{nome_img}, {w}x{h} px")
    for nome_fascia, (lato, tmax) in FASCE.items():
        w2, h2 = ridimensiona(w, h, lato, tmax)
        print(f"  {nome_fascia:<17} -> {w2}x{h2} px, {token_visivi(w2, h2)} token visivi, "
              f"{h2 / RIGHE_PER_FACCIATA:.0f} px di altezza per riga")
