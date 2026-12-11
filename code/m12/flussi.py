# Inventario dei flussi di dati di un progetto, e domande da chiudere per ciascuno.
# Non dà risposte giuridiche: trasforma le caratteristiche di ogni flusso in domande
# a cui il progetto deve saper rispondere per iscritto, con la fonte della risposta.
FLUSSI = [
    # nome, che cosa esce, verso dove, caratteristiche
    ("F1", "immagini di A 31", "Claude (servizio esterno)", {"immagini_istituto", "esterno"}),
    ("F2", "immagini di A 31", "Gemini (servizio esterno)", {"immagini_istituto", "esterno"}),
    ("F3", "diplomatica validata", "Claude e Gemini, livello B", {"esterno"}),
    ("F4", "trascrizioni, log, prompt", "repository pubblico", {"pubblicazione"}),
    ("F5", "lettere del Novecento (ipotesi)", "servizio esterno", {"dati_personali", "esterno"}),
]

DOMANDE = {
    "immagini_istituto": "Le condizioni dell'istituto consentono di inviare le riproduzioni a un servizio terzo? Dove è scritto?",
    "esterno": "Il fornitore conserva i dati, e per quanto? Li usa per addestrare? Con quale contratto o impostazione l'avete escluso?",
    "pubblicazione": "Con quale licenza si pubblica, e chi ne detiene i diritti? Il materiale pubblicato contiene riproduzioni dell'istituto?",
    "dati_personali": "Ci sono dati di persone viventi o di categorie particolari? Base giuridica, minimizzazione, alternativa locale?",
}

for codice, cosa, dove, tratti in FLUSSI:
    print(f"{codice}  {cosa} -> {dove}")
    for tratto in sorted(tratti):
        print(f"      [{tratto}] {DOMANDE[tratto]}")
conteggio = {t: sum(t in f[3] for f in FLUSSI) for t in DOMANDE}
print("\nflussi per tipo di domanda:", conteggio)
