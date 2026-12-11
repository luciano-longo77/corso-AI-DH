# Memoria della KV cache per una configurazione IPOTETICA di modello medio.
strati, teste_kv, dim_testa, byte_per_numero = 32, 8, 128, 2
per_token = 2 * strati * teste_kv * dim_testa * byte_per_numero   # 2 = chiavi e valori
print(f"byte per token: {per_token}")
for n in [2_000, 8_000, 32_000, 128_000]:
    print(f"{n:>7} token di contesto: {per_token * n / 1e9:5.2f} GB")
