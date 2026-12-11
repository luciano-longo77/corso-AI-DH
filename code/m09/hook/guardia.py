# Hook PreToolUse per Claude Code: riceve su stdin, in JSON, la chiamata di strumento
# che l'agente sta per fare. Esce con 0 per lasciarla passare, con 2 per bloccarla;
# in caso di blocco il messaggio su stderr torna al modello come errore dello strumento.
import json
import os
import re
import sys

CARTELLA_LAVORO = os.path.realpath(os.environ.get("CARTELLA_LAVORO", "lavoro"))

COMANDI_VIETATI = [
    (r"\brm\s+-\w*r", "cancellazione ricorsiva"),
    (r"\bgit\s+(commit|push|reset|rebase)\b", "operazione git che scrive la storia o il remoto"),
    (r"\b(curl|wget|ssh|scp)\b", "comunicazione verso l'esterno"),
]

evento = json.load(sys.stdin)
strumento = evento.get("tool_name", "")
argomenti = evento.get("tool_input", {})

if strumento == "Bash":
    comando = argomenti.get("command", "")
    for schema, motivo in COMANDI_VIETATI:
        if re.search(schema, comando):
            print(f"Bloccato dalla guardia ({motivo}): {comando}", file=sys.stderr)
            sys.exit(2)

if strumento in ("Write", "Edit"):
    percorso = os.path.realpath(argomenti.get("file_path", ""))
    if not percorso.startswith(CARTELLA_LAVORO + os.sep):
        print(f"Bloccato dalla guardia: si scrive solo in {CARTELLA_LAVORO}", file=sys.stderr)
        sys.exit(2)

sys.exit(0)
