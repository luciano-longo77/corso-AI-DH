# Un "modello" senza memoria e il programma che gli rimanda la storia.
# Il modello finto risponde solo con ciò che trova nel contesto ricevuto:
# è una caricatura, ma rispetta la regola vera: i parametri non cambiano
# fra una chiamata e l'altra, e ciò che non è nel contesto non esiste.
import sys
from pathlib import Path

def modello(contesto):
    """Riceve una lista di messaggi e risponde guardando SOLO quelli."""
    domanda = contesto[-1]["testo"]
    if domanda.endswith("?"):
        for m in reversed(contesto[:-1]):
            if "DECISIONE" in m["testo"]:
                return "Secondo quanto abbiamo deciso: " + m["testo"].split("DECISIONE: ")[1]
        return "La forma attesa è «segno»."      # senza informazioni, la forma più probabile
    return "Ricevuto."

def chat(turni, finestra=None, fissi=()):
    """finestra = quanti messaggi recenti spedire (None = tutti);
    fissi = messaggi spediti sempre in testa, come le istruzioni di sistema."""
    storia = []
    for t in turni:
        storia.append({"ruolo": "utente", "testo": t})
        recenti = list(storia) if finestra is None else storia[-finestra:]
        contesto = list(fissi) + recenti
        risposta = modello(contesto)
        storia.append({"ruolo": "modello", "testo": risposta})
        print(f"  [{len(contesto)} messaggi spediti] {t[:46]:<46} -> {risposta}")

turni = ["Validiamo insieme l'unità cc. 3v-4r.",
         "DECISIONE: a c. 4r r. 10 si legge «segne», forma del testimone.",
         "Passiamo alla riga successiva.",
         "Come avevamo deciso di scrivere a c. 4r r. 10?"]

print("Chat che rimanda tutta la storia:")
chat(turni)
print("\nChat con finestra ridotta:")
chat(turni, finestra=1)

# Seconda parte: quanto pesa il materiale che vorreste nel contesto.
# Passate come argomento la cartella del repository del protocollo.
if len(sys.argv) > 1:
    radice = Path(sys.argv[1])
    file = ["prompts/prompt-A-diplomatica.md", "prompts/prompt-B-interpretativa.md",
            "docs/Nota_al_testo.md", "profili/BCP-2-Qq-A-31.md",
            "data/trascrizioni/A31_note-editoriali.md"]
    print("\nMateriale candidato al contesto:")
    tot_p = tot_c = 0
    for f in file:
        testo = (radice / f).read_text(encoding="utf-8")
        p, c = len(testo.split()), len(testo)
        tot_p += p; tot_c += c
        print(f"  {f:<42} {p:>6} parole {c:>7} caratteri")
    print(f"  {'totale':<42} {tot_p:>6} parole {tot_c:>7} caratteri")
