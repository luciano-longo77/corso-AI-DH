# Caricare solo ciò che serve: catalogo progressivo e recupero di una classe della norma.
# Uso: python3 recupero.py CARTELLA_DEL_REPOSITORY
import re, sys
from pathlib import Path

radice = Path(sys.argv[1])
def parole(t):
    return len(t.split())

# 1. Caricamento progressivo. Nel contesto entra una riga per documento;
#    il testo intero entra solo quando il compito lo chiede.
catalogo = {
    "prompt-A": ("prompts/prompt-A-diplomatica.md", "trascrizione diplomatica da immagine"),
    "prompt-B": ("prompts/prompt-B-interpretativa.md", "normalizzazione dal diplomatico validato"),
    "nota":     ("docs/Nota_al_testo.md", "criteri dell'edizione interpretativa, classi N1-N9"),
    "profilo":  ("profili/BCP-2-Qq-A-31.md", "abitudini grafiche della mano di A 31"),
    "note-ed":  ("data/trascrizioni/A31_note-editoriali.md", "esiti validati e confronto dei modelli"),
}
testi = {k: (radice / f).read_text(encoding="utf-8") for k, (f, _) in catalogo.items()}
tutto = sum(parole(t) for t in testi.values())
indice = sum(parole(f"{k}: {d}") for k, (_, d) in catalogo.items())
compito = ["prompt-B", "profilo"]          # che cosa serve per una passata B
progressivo = indice + sum(parole(testi[k]) for k in compito)
print(f"tutto nel contesto:       {tutto:>6} parole")
print(f"solo il catalogo:         {indice:>6} parole")
print(f"catalogo + {' + '.join(compito)}: {progressivo:>6} parole ({progressivo / tutto:.0%})")

# 2. Recupero al bisogno: dalla Nota si carica solo la classe pertinente alla domanda.
nota = testi["nota"]
classi = dict(re.findall(r"^### (N\d) · .*?\n(.*?)(?=^##)", nota, re.S | re.M))
VUOTE = {"a", "di", "e", "che", "il", "la", "lo", "le", "un", "una", "o", "va", "si",
         "non", "in", "per", "come", "del", "della", "devo", "faccio", "è"}
def bag(t):
    return {w for w in re.findall(r"\w+", t.lower()) if w not in VUOTE}

def recupera(domanda):
    q = bag(domanda)
    punti = {c: len(q & bag(t)) for c, t in classi.items()}
    migliore = max(punti, key=punti.get)
    return migliore, punti[migliore], parole(classi[migliore])

print(f"\nla Nota intera: {parole(nota)} parole; classi trovate: {', '.join(classi)}")
for d in ["come tratto et davanti a vocale?",
          "che faccio di havea e huomo?",
          "devo unire o separare gentil uomo?",
          "Casa Professa va maiuscolo?",
          "come rendo la nota tironiana?"]:
    c, p, n = recupera(d)
    print(f"  {d:<36} -> {c} ({p} parole in comune; carico {n} parole)")
