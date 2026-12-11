# Sbirciare il test. Venti varianti di un prompt, tutte ugualmente buone:
# ciascuna legge giusta una riga con probabilità 0,80 (dato COSTRUITO).
# Le misuriamo su un'unità di 36 righe e teniamo la migliore.
import random
random.seed(11)
P_VERA, RIGHE, VARIANTI = 0.80, 36, 100

def misura():                      # righe giuste su un'unità di 36 righe
    return sum(random.random() < P_VERA for _ in range(RIGHE))

punteggi = [misura() for _ in range(VARIANTI)]
migliore = max(range(VARIANTI), key=lambda i: punteggi[i])
print("punteggi delle venti varianti:", punteggi)
print(f"variante scelta: n. {migliore + 1}, {punteggi[migliore]}/36 = {punteggi[migliore] / RIGHE:.0%}")
print(f"la stessa variante su un'unità nuova: {misura()}/36")
nuove = [misura() for _ in range(1000)]
print(f"media su mille unità nuove: {sum(nuove) / len(nuove) / RIGHE:.1%}")
