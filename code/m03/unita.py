# Tre modi di tagliare lo stesso testo: parole, caratteri, byte.
# Il brano è c. 1v di A 31 nella trascrizione diplomatica, senza i segni di riga.
from collections import Counter

c1v = ("si chiamò Giulia, e fù alleuata nel tempo della sua fanciullezza con gran cura "
       "del timor di Dio, e si uedeua sin dà quella tenera età La buona riuscita, che hauea "
       "dà fare, perche fù sempre notata in Lei una grauità senile, et un senno, che "
       "s'auanzaua sopra L'ordinario di quell'età fuggiua i giuochi, et altri trattenimenti "
       "puerili, e spesso La trouauano ritirata in qualche cantone della Casa, che faceua "
       "oratione, ò uero occupata in fare altaretti, ò altre cose di deuotione.")
c2r = ("cenzo, et il 4(t)o Stefano. li tre primi entrarono nella Compagnia di Gesù. doue "
       "uissero, e morirono con fama di molta Santità, e dottrina, poiche Li dui primi furono "
       "buonissimi Predicatori, et il terzo fù dottissimo, di uita innocentissima, e nella "
       "sua Religione hebbe alcuni gouerni de principali.")

def parole(t):
    return t.replace(",", "").replace(".", "").split()

# 1. Parole intere: il vocabolario è l'elenco delle forme viste in c. 1v.
voc_parole = sorted(set(parole(c1v)))
print("PAROLE   lunghezza sequenza:", len(parole(c1v)), "  vocabolario:", len(voc_parole))

# 2. Caratteri.
voc_car = sorted(set(c1v))
print("CARATTERI lunghezza sequenza:", len(c1v), "  vocabolario:", len(voc_car))

# 3. Byte (UTF-8): il vocabolario possibile è sempre di 256 valori.
b = c1v.encode("utf-8")
print("BYTE     lunghezza sequenza:", len(b), "  vocabolario possibile: 256")

# Ogni unità riceve un numero: la sua posizione nel vocabolario.
indice = {w: i for i, w in enumerate(voc_parole)}
print("\nprime parole come numeri:", [(w, indice[w]) for w in parole(c1v)[:6]])

# Che cosa succede su una carta nuova? Parole di c. 2r mai viste in c. 1v.
nuove = [w for w in parole(c2r) if w not in indice]
print(f"\nc. 2r: {len(parole(c2r))} parole, {len(nuove)} sconosciute al vocabolario di c. 1v")
print("esempi:", nuove[:8])
car_nuovi = sorted(set(c2r) - set(voc_car))
print("caratteri di c. 2r mai visti in c. 1v:", car_nuovi)

# Le lettere accentate occupano più di un byte.
for w in ["fu", "fù", "dà", "Giesù"]:
    print(f"{w:6s} caratteri {len(w)}  byte {len(w.encode('utf-8'))}  ->", list(w.encode("utf-8")))
