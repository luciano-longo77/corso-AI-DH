# Compattare una sessione senza perdere le decisioni, e scriverle su file.
import json, tempfile
from pathlib import Path

# Una sessione di validazione dell'unità cc. 3v-4r (ricostruita per l'esercizio).
# Ogni turno ha un tipo: routine, proposta, DECISIONE, APERTO, FILE.
sessione = [
    ("routine",   "validate righe 1-5 di c. 3v, nessuna divergenza"),
    ("proposta",  "Gemini legge «segno» a c. 4r r. 10"),
    ("routine",   "validate righe 6-12 di c. 3v"),
    ("DECISIONE", "c. 4r r. 10: si conserva «segne», forma del testimone"),
    ("routine",   "validate righe 13-18 di c. 3v"),
    ("DECISIONE", "c. 4r r. 15: «fu» senza accento, si conserva accanto a «fù»"),
    ("proposta",  "tutte le passate leggono «fù» a c. 4r r. 15"),
    ("APERTO",    "il Prompt B v2.2 non descrive il richiamo che anticipa una parola intera"),
    ("routine",   "validate righe 1-9 di c. 4r"),
    ("FILE",      "aggiornato LOG_editoriale_AI.xlsx, righe A-0xx"),
    ("routine",   "validate righe 10-18 di c. 4r"),
    ("routine",   "prossimo passo: unità cc. 4v-5r con la stessa procedura"),
]
FATTI = ["segne", "fu» senza accento", "richiamo", "LOG_editoriale"]   # ciò che deve sopravvivere

def parole(testi):
    return sum(len(t.split()) for t in testi)

def compatta_ingenua(turni, tieni=3):
    """Riassunto 'generico': le prime quattro parole di ogni turno vecchio."""
    vecchi, recenti = turni[:-tieni], turni[-tieni:]
    riassunto = "RIASSUNTO: " + " / ".join(" ".join(t.split()[:4]) for _, t in vecchi)
    return [riassunto] + [t for _, t in recenti]

def compatta_strutturata(turni, tieni=3):
    """Riassunto con voci obbligatorie: le decisioni non si riassumono via."""
    vecchi, recenti = turni[:-tieni], turni[-tieni:]
    voci = {"DECISIONE": [], "APERTO": [], "FILE": []}
    for tipo, testo in vecchi:
        if tipo in voci:
            voci[tipo].append(testo)
    riassunto = (f"RIASSUNTO di {len(vecchi)} turni. "
                 + " ".join(f"{k}: {'; '.join(v) or '-'}." for k, v in voci.items()))
    return [riassunto] + [t for _, t in recenti]

print(f"sessione intera: {len(sessione)} turni, {parole(t for _, t in sessione)} parole")
for nome, f in [("ingenua", compatta_ingenua), ("strutturata", compatta_strutturata)]:
    c = f(sessione)
    testo = " ".join(c)
    salvi = [x for x in FATTI if x in testo]
    print(f"\ncompattazione {nome}: {parole(c)} parole, fatti salvati {len(salvi)}/{len(FATTI)}")
    print("  " + c[0])

# Memoria su file: ciò che deve durare oltre la sessione si scrive fuori dal contesto.
cartella = Path(tempfile.mkdtemp())
memoria = cartella / "memoria_unita_cc3v-4r.json"
voci = {"DECISIONE": [], "APERTO": [], "FILE": []}
for tipo, testo in sessione:
    if tipo in voci:
        voci[tipo].append(testo)
memoria.write_text(json.dumps(voci, ensure_ascii=False, indent=1), encoding="utf-8")

# ... la sessione finisce. Una sessione NUOVA parte dal file, non dalla conversazione.
riletta = json.loads(memoria.read_text(encoding="utf-8"))
print(f"\nnuova sessione: letto {memoria.name} ({len(memoria.read_text(encoding='utf-8'))} caratteri)")
for d in riletta["DECISIONE"]:
    print("  DECISIONE:", d)
