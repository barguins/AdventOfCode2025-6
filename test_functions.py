import os
import functions as fn

TEMPORARY_FILE = 'temp_test.txt'

def criar_arq(conteudo):
    with open(TEMPORARY_FILE, 'w') as f:
        f.write(conteudo)

def clean():
    if os.path.exists(TEMPORARY_FILE):
        os.remove(TEMPORARY_FILE)


def test_p1_basico():

    criar_arq("10 5\n2 3\n+ *")
    
    matriz, ops = fn.ler_dados(TEMPORARY_FILE)
    _, total = fn.processar_calculos(matriz, ops)

    assert total == 27, f"Erro, deu {total}"
    print("OK")

def test_p1_soma():
    criar_arq("1 2\n1 2\n+ +")
    
    matriz, ops = fn.ler_dados(TEMPORARY_FILE)
    _, total = fn.processar_calculos(matriz, ops)
    
    assert total == 6, f"Erro, deu {total}"
    print("OK")

def test_p2_basico():

    criar_arq("1 2\n1 3\n+ *")
    
    res = fn.resolver_parte_dois(TEMPORARY_FILE)
    
    assert res == 34, f"Erro! Esperado 34, deu {res}"
    print("OK")

def test_p2_pad():
    criar_arq("1\n2 5\n+ +")
    
    res = fn.resolver_parte_dois(TEMPORARY_FILE)
    
    assert res == 17, f"Erro, deu {res}"
    print("OK")



def test_vazio():
    criar_arq("") 
    m, _ = fn.ler_dados(TEMPORARY_FILE)
    assert m == [], "Erro(teste 1 vazio)"

    res = fn.resolver_parte_dois(TEMPORARY_FILE)
    assert res == 0, "Erro(teste 2 vazio)"
    
    print("OK")


if __name__ == "__main__":
    
    try:
        test_p1_basico()
        test_p1_soma()
        test_p2_basico()
        test_p2_pad()
        test_vazio()
        
        print("\ndeu certo")
        
    except AssertionError as e:
        print(f"\nFALHA: {e}")
    except Exception as e:
        print(f"\nERRO INESPERADO: {e}")
    finally:
        clean() # Garante que apaga o arquivo de teste no final