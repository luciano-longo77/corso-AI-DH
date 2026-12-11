
# Passo 3: ora l'attesa viene dal testimone stesso, letto dal file del repository.
# Uso: python3 l6_passo3.py percorso/di/A31_diplomatica.md
testo = open(sys.argv[1], encoding="utf-8").read()
testo = testo.split("## Testo (frontespizio–c. 5r)")[1]     # solo il testo
testo = re.sub(r"<richiamo:[^>]*>", " ", testo)             # il richiamo non si conta
testo = re.sub(r"\(c\. [^)]*\)|\(frontespizio\)", " ", testo) # i marcatori di carta nemmeno
testo = testo.replace("//", " ").replace(" / ", " ").replace("/", "")
testo = testo.replace("(", "").replace(")", "")             # Gio(uan) -> Giouan
conteggi_a31 = conta(testo)
print("\nnel testimone:", {f: conteggi_a31.get(f, 0) for f in ["fu", "fù", "segne", "segno", "mesa", "messa"]})
for evidenza in casi:
    post = leggi(evidenza, conteggi_a31)
    scelta = max(post, key=post.get)
    dettagli = "  ".join(f"{f} {p:.0%}" for f, p in post.items())
    print(f"{dettagli:28s} -> il modello scrive: {scelta}")
