# Lezione 7.1 - Che cosa passa davvero fra il programma e il modello.
# Nessuna rete neurale e nessuna chiamata in rete: ricostruiamo a mano i messaggi
# nel formato della Messages API di Anthropic (forma semplificata) e li stampiamo.
import json

def mostra(titolo, oggetto):
    testo = json.dumps(oggetto, ensure_ascii=False)
    print(f"--- {titolo} ({len(testo)} caratteri)")
    print(testo)

# 1. DICHIARAZIONE: lo strumento come lo descrive chi scrive l'applicazione.
strumento = {
    "name": "leggi_riga",
    "description": "Restituisce il testo diplomatico validato di una riga di A 31. "
                   "Usalo quando ti serve la lezione accolta dall'editore per una riga precisa.",
    "input_schema": {
        "type": "object",
        "properties": {"carta": {"type": "string"}, "riga": {"type": "integer"}},
        "required": ["carta", "riga"],
    },
}

# La "funzione vera", che vive nel programma e che il modello non vede mai.
TESTO = {("4r", 10): "diede segne della futura Santità",
         ("4r", 15): "cose di deuotione, fu sempre diuotis",
         ("4r", 17): "dieci fù mesa di suo Padre nel"}
def leggi_riga(carta, riga):
    if (carta, riga) in TESTO:
        return TESTO[(carta, riga)]
    disponibili = ", ".join(f"c. {c} r. {r}" for c, r in sorted(TESTO))
    return (f"ERRORE: questo strumento non contiene c. {carta} r. {riga}. "
            f"Righe disponibili: {disponibili}. L'assenza non dice nulla sul manoscritto.")

richiesta = {"tools": [strumento],
             "messages": [{"role": "user", "content": "Che cosa c'è scritto a c. 4r, riga 10?"}]}
mostra("1. richiesta del programma al modello", richiesta)

# 2. RICHIESTA DI STRUMENTO: ciò che il modello genera (qui scritto a mano).
risposta_modello = {"role": "assistant", "stop_reason": "tool_use",
                    "content": [{"type": "tool_use", "id": "toolu_01",
                                 "name": "leggi_riga", "input": {"carta": "4r", "riga": 12}}]}
mostra("2. risposta del modello: una richiesta, non un'azione", risposta_modello)

# 3. ESECUZIONE: la fa il programma (l'harness), non il modello.
blocco = risposta_modello["content"][0]
esito = leggi_riga(**blocco["input"])

# 4. RISULTATO: torna nel contesto come un nuovo messaggio, legato all'id della richiesta.
risultato = {"role": "user", "content": [{"type": "tool_result",
                                          "tool_use_id": blocco["id"], "content": esito}]}
mostra("3-4. risultato rimesso nel contesto", risultato)

# 5. RIPRESA: alla chiamata successiva il modello rilegge TUTTO.
contesto = richiesta["messages"] + [{"role": "assistant", "content": risposta_modello["content"]}, risultato]
totale = len(json.dumps({"tools": [strumento], "messages": contesto}, ensure_ascii=False))
print(f"--- 5. alla seconda chiamata il modello riceve {len(contesto)} messaggi, {totale} caratteri")
print(f"    di cui {len(json.dumps(strumento, ensure_ascii=False))} solo per descrivere lo strumento")
