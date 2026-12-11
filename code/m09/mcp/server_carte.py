# Server "alla MCP" minimo su standard input/output: un messaggio JSON-RPC 2.0 per riga.
# Espone in SOLA LETTURA due carte di A 31 (strumento) e la Nota al testo (risorsa).
# È un esercizio: per un server vero si usa uno degli SDK ufficiali.
import json
import sys

VERSIONE = "2025-06-18"   # una delle versioni pubblicate della specifica

CARTE = {"1v": "si chiamò Giulia, e fù alleuata nel / tempo della sua fanciullezza con",
         "4r": "Riglione. Si hà hauuto notitia da / un sommario della uita"}

STRUMENTI = [{
    "name": "leggi_carta",
    "description": "Restituisce il testo diplomatico validato di una carta di A 31. "
                   "Argomento: la carta, per esempio '4r'. Sola lettura.",
    "inputSchema": {"type": "object",
                    "properties": {"carta": {"type": "string"}},
                    "required": ["carta"]}}]

RISORSE = [{"uri": "a31://nota-al-testo", "name": "Nota al testo 1.0",
            "mimeType": "text/markdown"}]

def log(*a):
    print("[server]", *a, file=sys.stderr, flush=True)   # i log vanno su stderr

def gestisci(req):
    metodo = req.get("method")
    if metodo == "initialize":
        return {"protocolVersion": VERSIONE,
                "capabilities": {"tools": {}, "resources": {}},
                "serverInfo": {"name": "carte-a31", "version": "0.1"}}
    if metodo == "tools/list":
        return {"tools": STRUMENTI}
    if metodo == "tools/call":
        nome = req["params"]["name"]
        args = req["params"].get("arguments", {})
        if nome != "leggi_carta":
            raise LookupError(f"strumento sconosciuto: {nome}")
        testo = CARTE.get(args.get("carta"))
        if testo is None:          # errore di dominio: è un risultato, il modello lo legge
            return {"content": [{"type": "text", "text": "carta non trascritta"}],
                    "isError": True}
        return {"content": [{"type": "text", "text": testo}]}
    if metodo == "resources/list":
        return {"resources": RISORSE}
    if metodo == "resources/read":
        return {"contents": [{"uri": req["params"]["uri"], "mimeType": "text/markdown",
                              "text": "# Nota al testo (estratto finto per l'esercizio)"}]}
    raise NotImplementedError(metodo)

for riga in sys.stdin:
    req = json.loads(riga)
    log("ricevuto", req.get("method"))
    if "id" not in req:            # notifica: nessuna risposta
        continue
    try:
        risposta = {"jsonrpc": "2.0", "id": req["id"], "result": gestisci(req)}
    except NotImplementedError:
        risposta = {"jsonrpc": "2.0", "id": req["id"],
                    "error": {"code": -32601, "message": "metodo sconosciuto"}}
    except LookupError as e:
        risposta = {"jsonrpc": "2.0", "id": req["id"],
                    "error": {"code": -32602, "message": str(e)}}
    print(json.dumps(risposta, ensure_ascii=False), flush=True)
