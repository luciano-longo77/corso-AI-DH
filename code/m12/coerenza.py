# Controllo di coerenza delle versioni dichiarate nei documenti di un repository.
# Uso: python3 -I coerenza.py /percorso/del/repository
# Legge soltanto: non modifica nulla. Per ogni file elenca le versioni dei prompt
# e dei modelli che vi sono nominate; poi confronta con la versione scritta nei prompt stessi.
import re, sys
from pathlib import Path

radice = Path(sys.argv[1])
FILE = ["README.md", "docs/PARAMETRI.md", "data/PARAMETRI.csv",
        "data/trascrizioni/A31_note-editoriali.md", "profili/BCP-2-Qq-A-31.md"]

def versione_nel_prompt(nome):
    testo = (radice / "prompts" / nome).read_text(encoding="utf-8")
    return re.search(r"\*\*Versione:\*\*\s*(\d+\.\d+)", testo).group(1)

attuale = {"A": versione_nel_prompt("prompt-A-diplomatica.md"),
           "B": versione_nel_prompt("prompt-B-interpretativa.md")}
print(f"versioni scritte nei prompt: Prompt A v{attuale['A']}, Prompt B v{attuale['B']}\n")

def chiave(v):
    return tuple(int(x) for x in v.split("."))

for nome in FILE:
    testo = (radice / nome).read_text(encoding="utf-8")
    righe = [f"{nome}"]
    for p in "AB":
        trovate = sorted(set(re.findall(rf"Prompt {p}\s*v(\d+\.\d+)", testo)), key=chiave)
        if trovate:
            nota = "" if trovate[-1] == attuale[p] else f"   <- la più recente nominata non è v{attuale[p]}"
            righe.append(f"    Prompt {p}: " + ", ".join("v" + v for v in trovate) + nota)
    modelli = sorted(set(re.findall(r"claude-opus-[\d-]+|Opus \d+(?:\.\d+)?", testo)))
    if modelli:
        righe.append("    Claude: " + ", ".join(modelli))
    print("\n".join(righe))
