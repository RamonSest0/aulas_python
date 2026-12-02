import csv
from pathlib import Path

CAMINHO_ARQUIVO = Path("dados/clientes.csv")

def reescrever_arquivo(clientes):

    campos = ["nome", "telefone", "cidade"]

    garantir_diretorio()

    with CAMINHO_ARQUIVO.open("w", newline="", encoding="utf-8") as arquivo:

        escrever = csv.DictWriter(
            arquivo, 
            fieldnames=campos
            )

        escrever.writeheader()
        escrever.writerows(clientes)
        return True

def garantir_diretorio():
    CAMINHO_ARQUIVO.parent.mkdir(
        parents=True, 
        exist_ok=True
        ) 