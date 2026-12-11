# Lezione 7.2 - Uno strumento descritto con JSON Schema, e un validatore minimo.
# Il validatore copre solo le parole chiave usate qui (type, properties, required,
# enum, minLength, additionalProperties): i validatori veri coprono tutto lo standard.
import json

SCHEMA = {
    "type": "object",
    "properties": {
        "forma": {"type": "string", "minLength": 1,
                  "description": "La forma esattamente come compare nella passata, con accenti e maiuscole."},
        "livello": {"type": "string", "enum": ["A", "B"],
                    "description": "A = diplomatico, B = interpretativo."},
    },
    "required": ["forma"],
    "additionalProperties": False,
}

TIPI = {"string": str, "integer": int, "object": dict, "boolean": bool}

def valida(dati, schema, percorso="input"):
    """Restituisce una lista di errori in italiano; lista vuota = chiamata valida."""
    errori = []
    tipo = TIPI[schema["type"]]
    if not isinstance(dati, tipo) or (tipo is int and isinstance(dati, bool)):
        return [f"{percorso}: atteso {schema['type']}, ricevuto {type(dati).__name__}"]
    if "enum" in schema and dati not in schema["enum"]:
        errori.append(f"{percorso}: valore {dati!r} non ammesso; valori ammessi: {schema['enum']}")
    if "minLength" in schema and len(dati) < schema["minLength"]:
        errori.append(f"{percorso}: stringa vuota")
    if tipo is dict:
        for campo in schema.get("required", []):
            if campo not in dati:
                errori.append(f"{percorso}: manca il campo obbligatorio '{campo}'")
        for campo, valore in dati.items():
            if campo in schema["properties"]:
                errori += valida(valore, schema["properties"][campo], f"{percorso}.{campo}")
            elif schema.get("additionalProperties") is False:
                errori.append(f"{percorso}: campo '{campo}' non previsto; campi ammessi: {list(schema['properties'])}")
    return errori

# Alcune chiamate, come potrebbe generarle un modello.
CHIAMATE = [
    {"forma": "segne"},
    {"forma": "segne", "livello": "A"},
    {"parola": "segne"},
    {"forma": "segne", "livello": "diplomatico"},
    {"forma": ""},
    {"forma": 4},
    {"forma": "segne", "carta": "4r"},
]
for c in CHIAMATE:
    errori = valida(c, SCHEMA)
    print(json.dumps(c, ensure_ascii=False).ljust(42), "OK" if not errori else "RIFIUTATA")
    for e in errori:
        print(" " * 44 + e)
