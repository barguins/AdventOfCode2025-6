import math
import os

def ler_dados(nome_arquivo):

    if not os.path.exists(nome_arquivo):
        print(f"ERRO: O arquivo '{nome_arquivo}' não foi encontrado.")
        return [], []

    with open(nome_arquivo, 'r') as arquivo:

        linhas = [l.strip() for l in arquivo.readlines() if l.strip()]

    if not linhas:
        return [], []

    linha_operadores = linhas.pop()
    operadores = linha_operadores.split()

    matriz = []
    for linha in linhas:
        numeros = [int(x) for x in linha.split()]
        matriz.append(numeros)

    return matriz, operadores

def processar_calculos(matriz, operadores):

    if not matriz or not operadores:
        return [], 0

    colunas = [list(c) for c in zip(*matriz)]
    
    resultados_parciais = []
    soma_total = 0

    for i, (coluna, op) in enumerate(zip(colunas, operadores)):
        valor = 0
        
        if op == '+':
            valor = sum(coluna)
        elif op == '*':
 
            valor = math.prod(coluna)
        
        resultados_parciais.append(valor)
        soma_total += valor

    return resultados_parciais, soma_total

def resolver_parte_dois(nome_arquivo):

    if not os.path.exists(nome_arquivo):
        print("Arquivo não encontrado.")
        return 0

    with open(nome_arquivo, 'r') as f:
        lines = f.read().splitlines()

    if not lines:
        return 0

    max_len = max(len(l) for l in lines)
    rows = [line.ljust(max_len) for line in lines]

    operators = rows.pop() 
    
    ans = 0
    values = [] 

    for col in reversed(range(len(operators))):

        val_str = ""
        for row in rows:
            digit = row[col]
  
            if digit != " ":
                val_str += digit
  
        if val_str == "":
            values = []
            continue
        
        numero_atual = int(val_str)
        values.append(numero_atual)

        op = operators[col]

        if op == " ":
            pass 
        elif op == "+":
            soma = sum(values)
            print(f"Soma encontrada na coluna {col}: {values} = {soma}")
            ans += soma
        elif op == "*":
   
            produto = math.prod(values)
            print(f"Multiplicação encontrada na coluna {col}: {values} = {produto}")
            ans += produto

    return ans