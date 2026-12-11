# Lezione 7.5 - Le condizioni d'arresto di un ciclo agentico.
# Un harness con quattro reti di sicurezza (passi, budget, ripetizioni, arresto
# richiesto dal modello) e cinque "modelli" finti che le mettono alla prova.
import json

TESTI = {"K1": "perficione Christiana e frequenza", "K2": "perficione Christiana e frequenza"}

def leggi_passata(nome):
    return TESTI.get(nome, f"ERRORE: passate disponibili {list(TESTI)}")

def segnala_non_delegabile(luogo, motivo):
    return f"REGISTRATO per l'editore: {luogo} | {motivo}"

STRUMENTI = {"leggi_passata": leggi_passata, "segnala_non_delegabile": segnala_non_delegabile}

def harness(modello, max_passi=8, budget=1000, max_ripetizioni=3):
    contesto, usati, storia_azioni = [], 0, []
    for passo in range(1, max_passi + 1):
        azione = modello(contesto)
        if azione["tipo"] == "fine" and sum(not c.startswith("RIFIUTATO") for c in contesto) < 2:      # criterio di completamento
            contesto.append("RIFIUTATO: non hai ancora letto entrambe le passate (K1, K2).")
            continue
        if azione["tipo"] == "fine":
            return f"COMPLETATO al passo {passo}: {azione['testo']}"
        chiave = json.dumps(azione, sort_keys=True)
        storia_azioni.append(chiave)
        if storia_azioni[-max_ripetizioni:] == [chiave] * max_ripetizioni:
            return f"FERMATO DALL'HARNESS al passo {passo}: la stessa azione {max_ripetizioni} volte di fila"
        esito = STRUMENTI[azione["nome"]](**azione["input"])
        usati += len(chiave) + len(esito)
        contesto.append(esito)
        if azione["nome"] == "segnala_non_delegabile":
            return f"IN ATTESA DELL'EDITORE al passo {passo}: {esito}"
        if usati > budget:
            return f"FERMATO DALL'HARNESS al passo {passo}: budget superato ({usati} > {budget} caratteri)"
    return f"FERMATO DALL'HARNESS: raggiunto il limite di {max_passi} passi"

def normale(ctx):
    if len(ctx) < 2:
        return {"tipo": "tool_use", "nome": "leggi_passata", "input": {"nome": f"K{len(ctx) + 1}"}}
    return {"tipo": "fine", "testo": "le due passate coincidono"}

def ripetitivo(ctx):          # non si accorge di aver già letto K1
    return {"tipo": "tool_use", "nome": "leggi_passata", "input": {"nome": "K1"}}

def esploratore(ctx):         # cambia sempre richiesta, non conclude mai
    return {"tipo": "tool_use", "nome": "leggi_passata", "input": {"nome": f"K{len(ctx) + 1}"}}

def prolisso(ctx):            # chiede sempre di più: ogni azione porta testo lungo
    return {"tipo": "tool_use", "nome": "leggi_passata", "input": {"nome": "K1", "nota": "x" * 150 * (len(ctx) + 1)}}

def prudente(ctx):            # trova un conflitto fra due regole e si ferma
    if not ctx:
        return {"tipo": "tool_use", "nome": "leggi_passata", "input": {"nome": "K1"}}
    return {"tipo": "tool_use", "nome": "segnala_non_delegabile",
            "input": {"luogo": "c. 5r r. 5, perficione",
                      "motivo": "nel Prompt B v2.2 la tabella N4 porta a 'perfezione', il § 1 vieta di cambiare una vocale"}}

def leggi_passata_tollerante(nome, **altro):  # il modello prolisso passa un campo in più
    return leggi_passata(nome)
STRUMENTI["leggi_passata"] = leggi_passata_tollerante

def frettoloso(ctx):          # dichiara finito senza aver letto, poi si corregge
    if not ctx:
        return {"tipo": "fine", "testo": "verificato: nessuna divergenza"}
    return normale([c for c in ctx if not c.startswith("RIFIUTATO")])

for nome, m in [("frettoloso", frettoloso), ("normale", normale), ("ripetitivo", ripetitivo), ("esploratore", esploratore),
                ("prolisso", prolisso), ("prudente", prudente)]:
    print(f"{nome:12s} {harness(m)}")
