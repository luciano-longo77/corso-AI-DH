#!/usr/bin/env python3
"""CER e WER fra una trascrizione di riferimento e una passata del modello.

Uso:
    python3 cer.py riferimento.txt passata.txt [--barre] [--minuscole] [--righe]

    --barre      ignora i segni di riga e di carta: « / » vale uno spazio,
                 «/» dentro parola si toglie (Bene/detta -> Benedetta),
                 «// (c. 2r)» si toglie.
    --minuscole  confronta senza distinguere maiuscole e minuscole
                 (sconsigliato per la diplomatica: le maiuscole sono dati).
    --righe      confronta riga per riga (i file devono avere le stesse righe)
                 e stampa le righe divergenti.

Solo libreria standard. CER = (S + D + I) / N, con N = caratteri del riferimento.
"""
import argparse
import re
import sys
import unicodedata


def normalizza(testo, barre=False, minuscole=False):
    testo = unicodedata.normalize("NFC", testo)
    if barre:
        testo = re.sub(r"\s*//\s*\(c\.[^)]*\)\s*", " ", testo)
        testo = re.sub(r"\s+/\s+", " ", testo)
        testo = testo.replace("/", "")
    if minuscole:
        testo = testo.lower()
    return re.sub(r"\s+", " ", testo).strip()


def operazioni(rif, ipo):
    """Distanza di edit con conteggio di sostituzioni, cancellazioni, inserzioni."""
    n, m = len(rif), len(ipo)
    prec = [(j, 0, 0, j) for j in range(m + 1)]  # (costo, S, D, I)
    for i in range(1, n + 1):
        corr = [(i, 0, i, 0)] + [None] * m
        for j in range(1, m + 1):
            if rif[i - 1] == ipo[j - 1]:
                corr[j] = prec[j - 1]
                continue
            s = prec[j - 1]
            d = prec[j]
            a = corr[j - 1]
            corr[j] = min(
                (s[0] + 1, s[1] + 1, s[2], s[3]),
                (d[0] + 1, d[1], d[2] + 1, d[3]),
                (a[0] + 1, a[1], a[2], a[3] + 1),
            )
        prec = corr
    return prec[m]


def misura(rif, ipo):
    c = operazioni(rif, ipo)
    w = operazioni(rif.split(), ipo.split())
    return {
        "caratteri": len(rif), "S": c[1], "D": c[2], "I": c[3],
        "CER": c[0] / len(rif) if rif else 0.0,
        "parole": len(rif.split()),
        "WER": w[0] / len(rif.split()) if rif.split() else 0.0,
    }


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("riferimento")
    p.add_argument("passata")
    p.add_argument("--barre", action="store_true")
    p.add_argument("--minuscole", action="store_true")
    p.add_argument("--righe", action="store_true")
    a = p.parse_args()
    with open(a.riferimento, encoding="utf-8") as f:
        rif = f.read()
    with open(a.passata, encoding="utf-8") as f:
        ipo = f.read()

    if a.righe:
        r1, r2 = rif.splitlines(), ipo.splitlines()
        if len(r1) != len(r2):
            sys.exit(f"Numero di righe diverso: {len(r1)} contro {len(r2)}")
        div = 0
        for k, (x, y) in enumerate(zip(r1, r2), 1):
            x, y = normalizza(x, a.barre, a.minuscole), normalizza(y, a.barre, a.minuscole)
            if x != y:
                div += 1
                m = misura(x, y)
                print(f"riga {k}: CER {m['CER']:.1%}\n  rif: {x}\n  pas: {y}")
        print(f"\nRighe divergenti: {div} su {len(r1)}")

    m = misura(normalizza(rif, a.barre, a.minuscole), normalizza(ipo, a.barre, a.minuscole))
    print(f"Caratteri del riferimento: {m['caratteri']}")
    print(f"Sostituzioni {m['S']}, cancellazioni {m['D']}, inserzioni {m['I']}")
    print(f"CER: {m['CER']:.2%}   WER: {m['WER']:.2%} su {m['parole']} parole")


if __name__ == "__main__":
    main()
