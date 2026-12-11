# Quale strada? Un albero di decisione esplicito per i problemi di un progetto di edizione.
# Non è un oracolo: rende visibili le domande, nell'ordine in cui conviene porsele.

def scegli(caso):
    motivi = []
    if caso["dati_riservati"]:
        motivi.append("dati riservati: solo modelli eseguiti in locale o con garanzie contrattuali")
    if caso["tipo"] == "lettura":
        return "HTR o modello addestrato sulla mano", motivi + ["è un problema di immagine, non di norma"]
    if caso["tipo"] == "norma" and not caso["prompt_provato"]:
        return "prompting", motivi + ["la norma non è ancora scritta bene: si corregge il prompt"]
    if caso["tipo"] == "conoscenza":
        if caso["documenti_entrano_nel_contesto"]:
            return "documenti nel contesto", motivi + ["entrano interi: niente recupero da sbagliare"]
        return "RAG con citazioni", motivi + ["troppi documenti: si recupera, si cita, si controlla"]
    if caso["esempi_validati"] < 200:
        return "prompting + controllo a valle", motivi + [
            f"solo {caso['esempi_validati']} esempi validati: troppo pochi per adattare un modello"]
    return "fine-tuning (LoRA) su pesi aperti", motivi + [
        "il prompting non basta e ci sono esempi validati sotto la norma vigente"]

casi = {
    "perficione > perfezione al livello B": dict(tipo="norma", prompt_provato=False,
        dati_riservati=False, documenti_entrano_nel_contesto=True, esempi_validati=10),
    "collaboratore chiede come si applica N8": dict(tipo="conoscenza", prompt_provato=True,
        dati_riservati=False, documenti_entrano_nel_contesto=True, esempi_validati=10),
    "Colleggio > collegio al livello B": dict(tipo="norma", prompt_provato=True,
        dati_riservati=False, documenti_entrano_nel_contesto=True, esempi_validati=10),
    "iniziale del toponimo cambia a ogni passata": dict(tipo="lettura", prompt_provato=True,
        dati_riservati=False, documenti_entrano_nel_contesto=True, esempi_validati=10),
}
for nome, caso in casi.items():
    strada, motivi = scegli(caso)
    print(f"{nome}\n  -> {strada}")
    for m in motivi:
        print(f"     · {m}")
