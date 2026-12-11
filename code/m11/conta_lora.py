# Parametri di un aggiornamento completo e di un adattatore LoRA per una matrice d x k.
d = k = 4096
for r in [4, 8, 16, 64]:
    lora = r * (d + k)
    print(f"rango {r:>2}: {lora:>9,} parametri contro {d * k:,}  ({100 * lora / (d * k):.2f}%)")
