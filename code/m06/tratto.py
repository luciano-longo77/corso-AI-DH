# Che cosa succede a un tratto sottile quando l'immagine si riduce.
# Disegniamo una «o» con un titulus sopra (lo svolazzo che abbrevia una nasale),
# su una griglia di 24x24 pixel: 1 = inchiostro, 0 = carta.
N = 24
img = [[0] * N for _ in range(N)]
for x in range(6, 18):                 # titulus: un tratto alto un solo pixel
    img[4][x] = 1
for y in range(10, 22):                # corpo della lettera: tratti spessi tre pixel
    for x in range(6, 18):
        bordo = y < 13 or y > 18 or x < 9 or x > 14
        if bordo:
            img[y][x] = 1

def riduci(img, f):                    # media su blocchi f x f (come un ridimensionamento)
    n = len(img) // f
    return [[sum(img[y * f + j][x * f + i] for j in range(f) for i in range(f)) / (f * f)
             for x in range(n)] for y in range(n)]

def mostra(img, titolo):
    print(titolo)
    simboli = " .:#"                   # 0, poco, metà, pieno
    for riga in img:
        print("  " + "".join(simboli[min(3, int(v * 3 + 0.5))] for v in riga))

def intensita_titulus(img, f):
    riga = 4 // f
    return max(img[riga])

mostra(img, "originale 24x24")
for f in (2, 4):
    r = riduci(img, f)
    mostra(r, f"ridotta di {f} volte ({N // f}x{N // f})")
    print(f"  inchiostro massimo sulla riga del titulus: {intensita_titulus(r, f):.2f}\n")
