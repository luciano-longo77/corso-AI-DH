# Client minimo: avvia il server come processo e gli parla su stdin/stdout.
# È ciò che fa, dentro l'host, un client MCP per ciascun server configurato.
import json
import subprocess
import sys

registro = open("server.log", "w", encoding="utf-8")        # qui finisce lo stderr del server
server = subprocess.Popen([sys.executable, "server_carte.py"], stdin=subprocess.PIPE,
                          stdout=subprocess.PIPE, stderr=registro,
                          text=True, encoding="utf-8")

def invia(messaggio):
    testo = json.dumps(messaggio, ensure_ascii=False)
    print(">>", testo[:100] + ("…" if len(testo) > 100 else ""), flush=True)
    server.stdin.write(testo + "\n")
    server.stdin.flush()
    if "id" not in messaggio:
        return None
    risposta = server.stdout.readline()
    print("<<", risposta.strip()[:100] + ("…" if len(risposta.strip()) > 100 else ""), flush=True)
    return json.loads(risposta)

invia({"jsonrpc": "2.0", "id": 1, "method": "initialize",
       "params": {"protocolVersion": "2025-06-18", "capabilities": {},
                  "clientInfo": {"name": "client-corso", "version": "0.1"}}})
invia({"jsonrpc": "2.0", "method": "notifications/initialized"})
elenco = invia({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
print("   strumenti:", [t["name"] for t in elenco["result"]["tools"]], flush=True)
# Ciò che l'host mette nel contesto del modello: nome, descrizione, schema.
for t in elenco["result"]["tools"]:
    print(f"   [nel contesto] {t['name']}: {t['description']}", flush=True)
invia({"jsonrpc": "2.0", "id": 3, "method": "tools/call",
       "params": {"name": "leggi_carta", "arguments": {"carta": "4r"}}})
invia({"jsonrpc": "2.0", "id": 4, "method": "tools/call",
       "params": {"name": "leggi_carta", "arguments": {"carta": "5v"}}})
invia({"jsonrpc": "2.0", "id": 5, "method": "tools/call",
       "params": {"name": "scrivi_carta", "arguments": {"carta": "4r", "testo": "..."}}})
invia({"jsonrpc": "2.0", "id": 6, "method": "prompts/list"})
server.stdin.close()
server.wait()
