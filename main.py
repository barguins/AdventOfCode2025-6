import functions as fn

texto = 'numbers.txt'

matriz_numeros, lista_ops = fn.ler_dados(texto)


parciais, total_final = fn.processar_calculos(matriz_numeros, lista_ops)


for i, valor in enumerate(parciais):
    op = lista_ops[i]
    print(f"Coluna {i+1} (op: {op}) = {valor}")

print(f"SOMA TOTAL: {total_final}")

total_cefalo = fn.resolver_parte_dois(texto)
print(f"RESPOSTA FINAL (PARTE 2): {total_cefalo}")
