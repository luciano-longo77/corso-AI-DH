# Quanto costa il lotto 2 via API? Stima con prezzi IPOTETICI, da sostituire con il listino vero.
import json, sys

CARATTERI_PER_TOKEN = 3.5      # ipotesi grossolana per l'italiano; contate con lo strumento del fornitore
PREZZO_IN, PREZZO_OUT = 3.0, 15.0   # unità di costo per milione di token (ipotetiche)
FATTORE_CACHE = 0.1            # una lettura dalla cache costa un decimo (ipotesi)
TOKEN_IMMAGINE = 1500          # token per facciata fotografata (ipotesi: dipende dalla risoluzione)
TOKEN_RAGIONAMENTO = 2000      # token di "pensiero" per passata, fatturati come uscita (ipotesi)

def token(percorso):
    return len(open(percorso, encoding="utf-8").read()) / CARATTERI_PER_TOKEN

prompt_a, prompt_b, profilo, diplo = (token(p) for p in sys.argv[1:5])
unita_nel_file = 6
diplo_unita = diplo / unita_nel_file          # una diplomatica di unità, in token

# 1. la forma di una richiesta: si costruisce, non si spedisce
richiesta = {"model": "nome-del-modello", "max_tokens": 16000,
             "system": "<Prompt B v2.3, testo integrale>",
             "messages": [{"role": "user", "content": "<profilo> <diplomatica cc. 5v-6r>"}]}
print(json.dumps(richiesta, ensure_ascii=False, indent=1))

def passata(ingresso_fisso, ingresso_variabile, uscita, cache=False):
    fisso = ingresso_fisso * (FATTORE_CACHE if cache else 1)
    return ((fisso + ingresso_variabile) * PREZZO_IN + (uscita + TOKEN_RAGIONAMENTO) * PREZZO_OUT) / 1e6

# 2. una passata per livello
pa = passata(prompt_a + profilo, 2 * TOKEN_IMMAGINE, diplo_unita)
pb = passata(prompt_b + profilo, diplo_unita, diplo_unita * 1.2)
print(f"\ntoken stimati: Prompt A {prompt_a:.0f} · Prompt B {prompt_b:.0f} · profilo {profilo:.0f} · diplomatica di un'unità {diplo_unita:.0f}")
print(f"una passata A: {pa:.4f}   una passata B: {pb:.4f}")

# 3. il lotto 2: 5 unità, 5 passate al livello A, 4 al livello B
lotto = 5 * (5 * pa + 4 * pb)
print(f"lotto 2 senza cache: {lotto:.3f}")

# 4. con la parte fissa in cache (prompt e profilo identici byte per byte)
pa_c = passata(prompt_a + profilo, 2 * TOKEN_IMMAGINE, diplo_unita, cache=True)
pb_c = passata(prompt_b + profilo, diplo_unita, diplo_unita * 1.2, cache=True)
lotto_c = 5 * (5 * pa_c + 4 * pb_c)
print(f"lotto 2 con cache:   {lotto_c:.3f}  ({100 * (1 - lotto_c / lotto):.0f}% in meno)")

# 5. dove vanno i soldi in una passata B senza cache
quota_in = (prompt_b + profilo + diplo_unita) * PREZZO_IN / 1e6
quota_out = (diplo_unita * 1.2) * PREZZO_OUT / 1e6
quota_pens = TOKEN_RAGIONAMENTO * PREZZO_OUT / 1e6
for nome, q in [("ingresso", quota_in), ("uscita visibile", quota_out), ("ragionamento", quota_pens)]:
    print(f"  {nome:<16} {100 * q / pb:5.1f}%")
