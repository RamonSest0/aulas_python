from pathlib import Path
import csv

def excluir_cliente(nome_procurado):
    caminho = Path("dados/clientes.csv")
    cliente_encontrado = False
    clientes_atualizados = []

    if not caminho.is_file():
        print("Arquivo não encontrado.")
        return None
    if caminho.stat().st_size == 0:
        print("Arquivo vazio.")
        return None

    with caminho.open("r", newline="", encoding="utf-8") as arquivo:
        clientes = list(csv.DictReader(arquivo))

        for cliente in clientes:
            nome = cliente["nome"].lower()

            if not cliente_encontrado:
                if nome == nome_procurado.lower():
                    cliente_encontrado = True
                    continue
            clientes_atualizados.append(cliente)

    if not cliente_encontrado:
        return None

    reescrever_arquivo(clientes_atualizados)
    return True

def reescrever_arquivo(clientes):
    caminho = Path("dados/clientes.csv")
    campos = ["nome", "telefone", "cidade"]

    with caminho.open("w", newline="", encoding="utf-8") as arquivo:
        escrever = csv.DictWriter(arquivo, fieldnames=campos)

        escrever.writeheader()
        escrever.writerows(clientes)
        print("Atualização do arquivo foi feita com sucesso.")
        return True

excluir_cliente("Ramon")