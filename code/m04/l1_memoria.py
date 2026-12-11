# Una rete ricorrente in miniatura: legge una parola alla volta e tiene
# un "riassunto" (lo stato) di tre numeri. Misuriamo quanto la prima parola
# conta ancora nello stato finale, man mano che la frase si allunga.
# Pesi ed embedding sono scelti a mano per l'esercizio.
import math

RITENZIONE = 0.6      # quanto del vecchio riassunto sopravvive a ogni passo

frase = ("Hebbe quattro fratelli et una sorella li fratelli si chiamarono "
         "il primo Pietro il 2(ond)o Carlo il 3(z)o Vin").split()

def embedding(parola):
    # un vettore di tre numeri ricavato dalle lettere: arbitrario ma fisso
    s = sum(ord(c) for c in parola)
    return [math.sin(s), math.cos(s), math.sin(2 * s)]

W = [[RITENZIONE, 0.0, 0.0],    # come il vecchio stato entra nel nuovo
     [0.0, RITENZIONE, 0.0],
     [0.0, 0.0, RITENZIONE]]
U = [[0.5, 0.1, 0.0],           # come la parola nuova entra nel nuovo stato
     [0.0, 0.5, 0.1],
     [0.1, 0.0, 0.5]]

def passo(h, x):
    return [math.tanh(sum(W[i][j] * h[j] for j in range(3)) +
                      sum(U[i][j] * x[j] for j in range(3))) for i in range(3)]

def leggi(parole):
    h = [0.0, 0.0, 0.0]
    for p in parole:                 # un passo per parola, in fila
        h = passo(h, embedding(p))
    return h

def distanza(a, b):
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))

print("quanto cambia lo stato finale se la prima parola è 'Ebbe' invece di 'Hebbe'")
print(f"{'parole lette':>13s} {'ultima parola':>14s} {'differenza':>11s}")
for n in (1, 2, 4, 8, 12, len(frase)):
    pezzo = frase[:n]
    variante = ["Ebbe"] + pezzo[1:]
    d = distanza(leggi(pezzo), leggi(variante))
    print(f"{n:13d} {pezzo[-1]:>14s} {d:11.6f}")
print("passi in fila per leggere la frase:", len(frase))
