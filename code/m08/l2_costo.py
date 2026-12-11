# Quanto costa un agente che rilegge il contesto a ogni passo.
# c0 = token iniziali (istruzioni, strumenti, documenti)
# a  = token aggiunti a ogni passo (richiesta + risultato dello strumento)
# n  = numero di passi (chiamate al modello)

def token_in_ingresso(c0, a, n, ogni=None, r=0):
    """Somma dei token letti dal modello in n chiamate.
    Se ogni=m, ogni m passi la storia accumulata è sostituita da un riassunto di r token."""
    totale, storia = 0, 0
    for k in range(n):
        if ogni and k > 0 and k % ogni == 0:
            storia = r                      # compattazione
        totale += c0 + storia               # il modello legge tutto, ogni volta
        storia += a
    return totale

c0, a, n = 20_000, 2_000, 30
base = token_in_ingresso(c0, a, n)
print(f"contesto finale: {c0 + (n - 1) * a} token; letti in tutto: {base} token")
print(f"formula chiusa n*c0 + a*n*(n-1)/2 = {n * c0 + a * n * (n - 1) // 2}")

OGNI, R = 10, 3_000        # compattazione: ogni quanti passi, e lunghezza del riassunto
comp = token_in_ingresso(c0, a, n, ogni=OGNI, r=R)
print(f"con compattazione ogni {OGNI} passi a {R} token: {comp} ({comp / base:.0%} del totale)")

# Prompt caching: il prefisso identico fra una chiamata e l'altra si paga meno.
# SCONTO è un'IPOTESI per l'esercizio: controllate la tariffa del vostro fornitore.
SCONTO = 0.10
def costo_relativo(c0, a, n, sconto):
    """Prezzo in 'token pieni': c0 pieno alla prima chiamata, scontato dopo."""
    return sum((c0 if k == 0 else c0 * sconto) + k * a for k in range(n))
cache = costo_relativo(c0, a, n, SCONTO)
print(f"con il prefisso in cache (sconto ipotetico {SCONTO:.0%}): {cache:.0f} token pieni "
      f"({cache / base:.0%})")

# Perché la parte fissa deve stare in testa: la cache vale per il prefisso comune.
def prefisso_comune(x, y):
    i = 0
    while i < min(len(x), len(y)) and x[i] == y[i]:
        i += 1
    return i

ISTRUZIONI = "Prompt B v2.3 ... (testo stabile della norma) " * 40
PROFILO = "Profilo del testimone BCP 2 Qq A 31 ... " * 25
def contesto(unita, ordine):
    variabile = f"Unità corrente: {unita}. "
    if ordine == "fisso in testa":
        return ISTRUZIONI + PROFILO + variabile
    return variabile + ISTRUZIONI + PROFILO

print()
for ordine in ["fisso in testa", "variabile in testa"]:
    c1, c2 = contesto("cc. 5v-6r", ordine), contesto("cc. 6v-7r", ordine)
    p = prefisso_comune(c1, c2)
    print(f"{ordine:<20} riutilizzabile {p:>5} caratteri su {len(c2)} ({p / len(c2):.0%})")
