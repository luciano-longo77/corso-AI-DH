# Leggi di scala: il costo di un addestramento e la ripartizione fra parametri e dati.
# L(N, D) = E + A / N^alfa + B / D^beta, con le costanti pubblicate da Hoffmann e altri (2022).
E, A, B, alfa, beta = 1.69, 406.4, 410.7, 0.34, 0.28

def perdita(N, D):
    return E + A / N**alfa + B / D**beta

def calcolo(N, D):
    return 6 * N * D                      # operazioni in virgola mobile, stima classica

print("1. Stesso calcolo (1e23 operazioni), ripartito in modi diversi")
C = 1e23
for N in [1e9, 3e9, 1e10, 3e10, 1e11, 3e11]:
    D = C / (6 * N)
    print(f"   parametri {N:7.0e}  token {D:7.1e}  token/parametro {D/N:8.1f}  perdita {perdita(N, D):.3f}")

print("\n2. Lo stesso modello, sempre più dati")
N = 8e9
for D in [1.6e11, 1e12, 4e12, 1.5e13]:
    print(f"   token {D:7.1e}  ({D/N:5.0f} per parametro)  perdita {perdita(N, D):.3f}  calcolo {calcolo(N, D):.1e}")

print("\n3. Quanto pesa un testimone")
token_A31 = 6500 * 1.5                    # circa 6.500 parole edite, circa 1,5 token per parola
D = 1.5e13
print(f"   A 31 edito: circa {token_A31:.0f} token; in {D:.1e} token di addestramento")
print(f"   ne occupa una frazione di {token_A31 / D:.1e}, cioè uno su {D / token_A31:.1e}")
