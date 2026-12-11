# Legge di Goodhart in miniatura: una ricompensa "per procura" (quante parole sono
# italiano standard) premia la trascrizione che regolarizza, cioè quella sbagliata.
# Il lessico è minimo e costruito per l'esempio. Il testo accosta tre frammenti di A 31, c. 4r
# (livello A validato), messi in minuscolo e senza a capo.

LESSICO = {"diede", "segno", "della", "futura", "santità", "di", "anni", "dieci", "fu",
           "messa", "suo", "padre", "nel", "quale", "tengono", "scritti",
           "casa", "nella", "il", "le", "parenti", "e"}

validato = "diede segne della futura santità di anni dieci fù mesa di suo padre quale tenino nelli scritti"

def distanza(a, b):                       # distanza di edit (Levenshtein)
    riga = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        nuova = [i]
        for j, cb in enumerate(b, 1):
            nuova.append(min(riga[j] + 1, nuova[j - 1] + 1, riga[j - 1] + (ca != cb)))
        riga = nuova
    return riga[-1]

def ricompensa_procura(testo):            # quota di parole "riconosciute"
    parole = testo.split()
    return sum(p in LESSICO for p in parole) / len(parole)

def accuratezza(testo):                   # quota di parole uguali al testo validato
    return sum(a == b for a, b in zip(testo.split(), validato.split())) / len(validato.split())

# Un "ottimizzatore" che cambia una parola alla volta se la ricompensa sale.
testo = validato.split()
print(f"passo 0: procura {ricompensa_procura(' '.join(testo)):.2f}  accuratezza {accuratezza(' '.join(testo)):.2f}")
passo = 0
for i, p in enumerate(testo):
    if p in LESSICO:
        continue
    vicina = min(LESSICO, key=lambda w: distanza(p, w))
    prova = testo[:i] + [vicina] + testo[i + 1:]
    if ricompensa_procura(" ".join(prova)) > ricompensa_procura(" ".join(testo)):
        passo += 1
        testo = prova
        print(f"passo {passo}: {p} -> {vicina:<8} procura {ricompensa_procura(' '.join(testo)):.2f}"
              f"  accuratezza {accuratezza(' '.join(testo)):.2f}")
print("risultato:", " ".join(testo))
