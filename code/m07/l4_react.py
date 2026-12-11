# Lezione 7.4 - Tre modi di affrontare lo stesso compito: solo ragionamento,
# solo azioni, ReAct (ragionamento e azioni alternati). Le "politiche" sono scritte
# a mano: servono a vedere la FORMA delle tracce, non a misurare un modello.
# Caso COSTRUITO: una riga di una carta non ancora trascritta (c. 6r) su cui due
# passate divergono fra "segno" e "segne".
import json, re

PASSATE = {"K1": "diede segno di grande", "K2": "diede segne di grande"}
ETICHETTE = {"K1": "Gemini", "K2": "Claude"}
PROFILO = {"segne": "1 attestazione, c. 4r r. 10: forma medio-dialettale fissata dall'editore, non errore per 'segno'"}

def leggi_passata(nome):
    if nome not in PASSATE:
        elenco = ", ".join(f"{k} ({v})" for k, v in ETICHETTE.items())
        return f"ERRORE: nessuna passata '{nome}'. Passate disponibili: {elenco}"
    return PASSATE[nome]

def cerca_nel_profilo(forma):
    if forma in PROFILO:
        return f"'{forma}': {PROFILO[forma]}"
    return f"nessuna attestazione per '{forma}' nel profilo (che copre solo frontespizio-c. 5r): l'assenza non prova nulla"

STRUMENTI = {"leggi_passata": leggi_passata, "cerca_nel_profilo": cerca_nel_profilo}

def solo_ragionamento(storia):
    return [("pensiero", "La forma attesa in italiano è 'segno'; 'segne' sarà un errore di una passata."),
            ("fine", "Lezione: 'segno'.")][len(storia)]

def solo_azioni(storia):
    piano = [("azione", ("leggi_passata", {"nome": "Claude"})),
             ("azione", ("leggi_passata", {"nome": "Gemini"})),
             ("fine", "Risultati: " + " | ".join(o for t, o in storia if t == "osservazione"))]
    return piano[sum(1 for t, _ in storia if t == "azione")]

def react(storia):
    oss = [o for t, o in storia if t == "osservazione"]
    errori = [o for o in oss if o.startswith("ERRORE")]
    letti = [o for o in oss if not o.startswith("ERRORE") and "attestazion" not in o]
    profilo = [o for o in oss if "attestazion" in o]
    nomi = re.findall(r"(K\d) \(", errori[0]) if errori else []   # nomi letti nell'errore
    if storia == [] or storia[-1][0] == "osservazione":      # prima di ogni azione, un pensiero
        if not oss:
            return ("pensiero", "Prima leggo le due passate. Provo con il nome del modello.")
        if oss[-1].startswith("ERRORE"):
            if not nomi:
                return ("fine", "Non so come si chiamano le passate e lo strumento non lo dice: chiedo all'editore.")
            return ("pensiero", f"I nomi non sono quelli dei modelli: l'errore elenca {' e '.join(nomi)}. Correggo il piano.")
        if len(letti) == 1 and not profilo:
            return ("pensiero", "Ho la prima passata. Leggo la seconda.")
        if len(letti) == 2 and not profilo:
            return ("pensiero", "Divergono su segno/segne. Prima di pensare a un errore, cerco 'segne' nel profilo.")
        if profilo[-1].startswith("nessuna"):
            return ("pensiero", "Nessuna attestazione, ma l'assenza non prova nulla. Segnalo la divergenza senza preferenze.")
        return ("pensiero", "'segne' è una forma del testimone. Non scelgo io: preparo la scheda per l'editore.")
    if not oss:
        return ("azione", ("leggi_passata", {"nome": "Claude"}))
    if len(letti) < 2:
        return ("azione", ("leggi_passata", {"nome": nomi[len(letti)]}))
    if not profilo:
        return ("azione", ("cerca_nel_profilo", {"forma": "segne"}))
    if profilo[-1].startswith("nessuna"):
        return ("fine", "Riga divergente: segno (K1) / segne (K2). Nessun dato nel profilo. Da verificare sull'immagine.")
    return ("fine", "Riga divergente: segno (K1, Gemini) / segne (K2, Claude). 'segne' è attestata "
                    "nel testimone (c. 4r r. 10) come forma medio-dialettale. Da verificare sull'immagine.")

def esegui(nome, politica, max_passi=12):
    print(f"=== {nome}")
    storia = []
    for chiamate in range(1, max_passi + 1):
        tipo, contenuto = politica(storia)
        if tipo == "fine":
            print(f"  RISPOSTA   {contenuto}")
            print(f"  ({chiamate} passi del modello, {sum(1 for t, _ in storia if t == 'azione')} strumenti usati)")
            return
        if tipo == "pensiero":
            print(f"  Pensiero   {contenuto}")
            storia.append(("pensiero", contenuto))
        else:
            strumento, argomenti = contenuto
            print(f"  Azione     {strumento}({json.dumps(argomenti, ensure_ascii=False)})")
            storia.append(("azione", contenuto))
            oss = STRUMENTI[strumento](**argomenti)
            print(f"  Osserv.    {oss}")
            storia.append(("osservazione", oss))
    print("  ARRESTO per limite di passi")

esegui("solo ragionamento", solo_ragionamento)
esegui("solo azioni", solo_azioni)
esegui("ReAct", react)
