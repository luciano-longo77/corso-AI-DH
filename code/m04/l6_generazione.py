# Generazione autoregressiva con il "modello" a testa di induzione della
# lezione 4.3, in due versioni: senza KV cache (ricalcola tutto a ogni passo)
# e con KV cache (calcola solo la posizione nuova). Contiamo il lavoro.
# Le tabelle sono scritte a mano: il meccanismo è quello vero, il modello no.
import math

prompt = "il 3(z)o Vin cenzo et il 4(t)o Stefano . li tre primi entrarono . il 3(z)o"
NUOVI = 8           # quanti token generare
NETTEZZA = 10.0

def softmax(v):
    m = max(v); e = [math.exp(x - m) for x in v]; s = sum(e)
    return [x / s for x in e]

def annota(seq, i):
    # strato 1 per la posizione i: la chiave dello strato 2 è "il token prima di me"
    return seq[i - 1] if i > 0 else None

def prossimo(seq, chiavi):
    # strato 2 per l'ultima posizione: guarda le posizioni il cui token
    # precedente è uguale al token attuale e ne copia il token
    i = len(seq) - 1
    punteggi = [NETTEZZA if chiavi[j] == seq[i] else 0.0 for j in range(i + 1)]
    pesi = softmax(punteggi)
    voto = {}
    for j, p in enumerate(pesi):
        voto[seq[j]] = voto.get(seq[j], 0.0) + p
    return max(voto, key=voto.get), len(punteggi)

def genera(usa_cache):
    seq = prompt.split()
    calcolate, confronti, cache = 0, 0, []
    for _ in range(NUOVI):
        if usa_cache:
            for i in range(len(cache), len(seq)):     # solo le posizioni nuove
                cache.append(annota(seq, i)); calcolate += 1
            chiavi = cache
        else:
            chiavi = [annota(seq, i) for i in range(len(seq))]   # tutto da capo
            calcolate += len(seq)
        tok, n = prossimo(seq, chiavi)
        confronti += n
        seq.append(tok)                               # il token entra nel contesto
    return seq, calcolate, confronti

for usa_cache in (False, True):
    seq, calcolate, confronti = genera(usa_cache)
    print("con KV cache   " if usa_cache else "senza KV cache ",
          f"chiavi calcolate: {calcolate:3d}  confronti query-chiave: {confronti}")
print("testo generato:", " ".join(seq[len(prompt.split()):]))

# Memoria della KV cache per una configurazione IPOTETICA:
# 32 strati, 8 teste chiave/valore, 128 numeri per testa, 2 byte per numero.
strati, teste_kv, d_testa, byte = 32, 8, 128, 2
per_token = 2 * strati * teste_kv * d_testa * byte     # 2 = una chiave e un valore
print(f"\nKV cache, configurazione ipotetica: {per_token // 1024} KiB per token")
for n in (2_000, 8_000, 32_000, 200_000):
    print(f"  {n:>7,d} token: cache {n * per_token / 2**30:6.2f} GiB,"
          f" tabella dei punteggi {n * n:>15,d} caselle per testa e strato")
