# Lezione 7.3 - Il ciclo agentico, con un "modello" finto.
# La struttura (strumenti, contesto che cresce, limite di passi, risposta finale) è
# quella di un agente vero; la decisione è scritta a mano al posto della rete neurale.
# Le due passate sono COSTRUITE per l'esercizio, sul modello di errori reali di cc. 3v-4r.
import json

PASSATE = {
    "K1": {10: "diede segno della futura Santità",
           15: "cose di deuotione, fù sempre diuotis",
           17: "dieci fù messa di suo Padre nel"},
    "K2": {10: "diede segne della futura Santità",
           15: "cose di deuotione, fù sempre diuotis",
           17: "dieci fù mesa di suo Padre nel"},
}

for k in PASSATE:                      # Passo 4: 36 righe, come un'unità vera
    for r in range(1, 37):
        PASSATE[k].setdefault(r, "testo di prova lungo come una riga")

def leggi_passata(nome):
    if nome not in PASSATE:
        return f"ERRORE: passata {nome} inesistente. Passate disponibili: {', '.join(PASSATE)}"
    return json.dumps(PASSATE[nome], ensure_ascii=False)

def confronta(a, b):                  # Passo 5: riceve i NOMI delle passate
    a, b = PASSATE[a], PASSATE[b]
    diff = []
    for riga in a:
        for x, y in zip(a[riga].split(), b[riga].split()):
            if x != y:
                diff.append(f"r. {riga}: {x} / {y}")
    return "; ".join(diff) if diff else "nessuna divergenza"

STRUMENTI = {"leggi_passata": leggi_passata, "confronta": confronta}

def modello_finto(contesto):
    """Guarda il contesto e restituisce una chiamata di strumento o una risposta finale."""
    risultati = [m["testo"] for m in contesto if m["ruolo"] == "strumento"]
    if len(risultati) == 0:
        return {"tipo": "tool_use", "nome": "leggi_passata", "input": {"nome": "K1"}}
    if len(risultati) == 1:
        return {"tipo": "tool_use", "nome": "leggi_passata", "input": {"nome": "K2"}}
    if len(risultati) == 2:
        return {"tipo": "tool_use", "nome": "confronta",
                "input": {"a": "K1", "b": "K2"}}
    return {"tipo": "fine", "testo": f"Divergenze: {risultati[2]}. Decide l'editore sull'originale."}

def esegui_agente(compito, max_passi=10):
    contesto = [{"ruolo": "utente", "testo": compito}]
    for passo in range(1, max_passi + 1):
        azione = modello_finto(contesto)
        if azione["tipo"] == "fine":
            print(f"passo {passo}: RISPOSTA FINALE  {azione['testo']}")
            return contesto
        esito = STRUMENTI[azione["nome"]](**azione["input"])
        contesto.append({"ruolo": "assistente", "testo": json.dumps(azione, ensure_ascii=False)})
        contesto.append({"ruolo": "strumento", "testo": esito})
        caratteri = sum(len(m["testo"]) for m in contesto)
        print(f"passo {passo}: {azione['nome']:13s} -> {esito[:60]}{'...' if len(esito) > 60 else ''}")
        print(f"         contesto: {len(contesto)} messaggi, {caratteri} caratteri")
    print(f"ARRESTO: raggiunto il limite di {max_passi} passi")
    return contesto

esegui_agente("Confronta le passate K1 e K2 di c. 4r, righe 10, 15 e 17.")
