# Quanto costa la grafia antica? Un tokenizzatore BPE addestrato su testo in grafia
# normalizzata (interpretativa di A 31, cc. 2r-4r) viene applicato a un brano che non ha
# mai visto (cc. 1v-2r), una volta in diplomatica e una volta in interpretativa.
from collections import Counter

N_FUSIONI = 150

addestramento = """La sorella si chiamò Laurea, e si maritò con un gentil uomo par suo chiamato Francesco La Croce, fu donna di molte virtù, ed ebbe tre figli maschi, e due femine, il primo fu fratre cappuccino, chiamato fra Urbano di Palermo famosissimo predicatore, il quale fece una molto aspra, ed esemplare vita, morì santamente. Il secondo per nome Giovan Luigi La Croce entrò nella Compagnia di Gesù, fu buon predicatore, governò, e servì a Dio nostro Signore sino alla morte. Il terzo fu prete secolare, di gran bontà, di vita molto ritirata e da tutti stimato per un buon servo di Dio chiamato don Francesco La Croce. Una delle dette femine si maritò, e fu donna molto virtuosa e l'altra si fece monaca nel monasterio dell'Immaculata Concezione, e si chiamò suoro Benedetta La Croce, la quale stando in compagnia d'una zia tanto santa, s'investì ben presto delle sue virtù, e fu donna di tanto spirito, e prudenza, tant'osservante, e zelante della disciplina religiosa, che la sua buona zia se ne serviva spesso per superiora, se ben contra sua voglia per la sua grande umiltà, avea in quell'offizio sì grande attitudine, e destrezza che si faceva amare, e temere di tutte le monache, doppo la morte della zia, fu eletta per abbadessa del detto monasterio di tutte le monache, e fu la prima abbadessa triennale. Governò con grandissima prudenza, dando a tutte buonissimo esempio di ogni virtù, e mantenne il monasterio in grandissima osservanza. Passò di questa vita un anno ed un mese in circa doppo di essere stata fatta abbadessa, con grandissimo sentimento, e pianto di tutte le monache, avendo perso in sì breve tempo una superiora di tante buone qualità, che avea sempre imitato tutte le virtù della sua buona, e santa zia. Ma tornamo a seguire la vita della nostra veneranda madre, quello che della sua fanciullezza, e gioventù, e della vita, che fece nel secolo, e come entrò a fondare il monasterio del Riglione. Si ha avuto notizia da un sommario della vita e morte di essa venerabil madre scritto a mano in lingua latina dal reverendo padre Francesco Riata della Compagnia di Gesù, quale tenino nelli scritti della Casa Professa di essa Compagnia nella città di Palermo; dice come nelli primi anni della sua infancia diede segne della futura santità che Dio ci avea di dare. Essendo etiam in quella età molto devota, umile, modesta, obediente, tutti li suoi giuochi erano in fare alterine, e fare altre cose di devozione, fu sempre divotissima della Beata Vergine."""

diplomatica = """si chiamò Giulia, e fù alleuata nel tempo della sua fanciullezza con gran cura del timor di Dio, e si uedeua sin dà quella tenera età La buona riuscita, che hauea dà fare, perche fù sempre notata in Lei una grauità senile, et un senno, che s'auanzaua sopra L'ordinario di quell'età fuggiua i giuochi, et altri trattenimenti puerili, e spesso La trouauano ritirata in qualche cantone della Casa, che faceua oratione, ò uero occupata in fare altaretti, ò altre cose di deuotione. Hebbe quattro fratelli, et una sorella, li fratelli si chiamarono il primo Pietro, il 2(ond)o Carlo, il 3(z)o Vincenzo, et il 4(t)o Stefano. li tre primi entrarono nella Compagnia di Gesù. doue uissero, e morirono con fama di molta Santità, e dottrina, poiche Li dui primi furono buonissimi Predicatori, et il terzo fù dottissimo, di uita innocentissima, e nella sua Religione hebbe alcuni gouerni de principali. Stefano poi si casò; fù gentil'huomo di buone e rare uirtù, à cui la Città di Palermo diede honoratissimi carichi, e mentre uisse, fù sempre Protettore del Monasterio dell'Immaculata Concettione."""

interpretativa = """si chiamò Giulia, e fu allevata nel tempo della sua fanciullezza con gran cura del timor di Dio, e si vedeva sin da quella tenera età la buona riuscita, che avea da fare, perché fu sempre notata in lei una gravità senile, ed un senno, che s'avanzava sopra l'ordinario di quell'età. Fuggiva i giuochi, ed altri trattenimenti puerili, e spesso la trovavano ritirata in qualche cantone della casa, che faceva orazione, overo occupata in fare altaretti, o altre cose di devozione. Ebbe quattro fratelli, ed una sorella. Li fratelli si chiamarono il primo Pietro, il secondo Carlo, il terzo Vincenzo, ed il quarto Stefano. Li tre primi entrarono nella Compagnia di Gesù, dove vissero, e morirono con fama di molta santità, e dottrina, poiché li dui primi furono buonissimi predicatori, ed il terzo fu dottissimo, di vita innocentissima, e nella sua religione ebbe alcuni governi de principali. Stefano poi si casò; fu gentil uomo di buone e rare virtù, a cui la città di Palermo diede onoratissimi carichi, e mentre visse, fu sempre protettore del monasterio dell'Immaculata Concezione."""

def parole(t):
    for segno in ",.;:()":
        t = t.replace(segno, "")
    return t.lower().replace("'", " ").split()

def coppie(corpus):
    c = Counter()
    for seq, n in corpus.items():
        for a, b in zip(seq, seq[1:]):
            c[(a, b)] += n
    return c

def fondi_seq(seq, coppia):
    s, i = [], 0
    while i < len(seq):
        if i < len(seq) - 1 and (seq[i], seq[i + 1]) == coppia:
            s.append(seq[i] + seq[i + 1]); i += 2
        else:
            s.append(seq[i]); i += 1
    return tuple(s)

corpus = Counter(tuple(p) + ("_",) for p in parole(addestramento))
regole = []
for _ in range(N_FUSIONI):
    c = coppie(corpus)
    if not c:
        break
    migliore = c.most_common(1)[0][0]
    regole.append(migliore)
    corpus = Counter({fondi_seq(s, migliore): n for s, n in corpus.items()})

def tokenizza(parola):
    seq = tuple(parola) + ("_",)
    for r in regole:
        seq = fondi_seq(seq, r)
    return seq

for nome, testo in [("diplomatica", diplomatica), ("interpretativa", interpretativa)]:
    p = parole(testo)
    n_tok = sum(len(tokenizza(w)) for w in p)
    print(f"{nome:15s} parole {len(p):3d}   token {n_tok:4d}   token per parola {n_tok / len(p):.2f}")

print("\nla stessa parola nelle due grafie:")
for antica, moderna in [("hauea", "avea"), ("uedeua", "vedeva"), ("deuotione", "devozione"),
                        ("honoratissimi", "onoratissimi"), ("uirtù", "virtù"), ("fù", "fu")]:
    a, m = tokenizza(antica), tokenizza(moderna)
    print(f"{antica:14s} {len(a)} token {'|'.join(a):28s} {moderna:13s} {len(m)} token {'|'.join(m)}")
