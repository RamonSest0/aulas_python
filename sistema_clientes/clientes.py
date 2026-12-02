import csv
from arquivos import CAMINHO_ARQUIVO, reescrever_arquivo, garantir_diretorio

def registrar_cliente(nome, telefone, cidade):

    header = ["nome", "telefone", "cidade"]
    cliente = {
        "nome": nome,
        "telefone": telefone,
        "cidade": cidade
    }

    garantir_diretorio()

    criar_cabecalho = (not CAMINHO_ARQUIVO.exists() or CAMINHO_ARQUIVO.stat().st_size == 0)
        
    with CAMINHO_ARQUIVO.open("a", newline="", encoding="utf-8") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=header)

        if criar_cabecalho:
            escritor.writeheader()

        escritor.writerow(cliente)

    return True

def buscar_cliente(nome_procurado):

    if not CAMINHO_ARQUIVO.exists() or CAMINHO_ARQUIVO.stat().st_size == 0:
        return None

    with CAMINHO_ARQUIVO.open("r", newline="", encoding="utf-8") as arquivo:
        clientes = csv.DictReader(arquivo)

        for cliente in clientes:
            if cliente["nome"].lower() == nome_procurado.lower():
                return cliente

        return None

def listar_clientes():

    if not CAMINHO_ARQUIVO.exists():
        return []

    with CAMINHO_ARQUIVO.open("r", newline="", encoding="utf-8") as arquivo:

        clientes = list(csv.DictReader(arquivo))

    return clientes

def atualizar_cidade(nome_procurado, nova_cidade):
    clientes = listar_clientes()

    if not clientes:
        return False

    cliente_encontrado = False
    for cliente in clientes:
        nome = cliente["nome"]
        if nome.lower() == nome_procurado.lower():
            cliente["cidade"] = nova_cidade
            cliente_encontrado = True
            break

    if not cliente_encontrado:
        return False

    reescrever_arquivo(clientes)
    return True

def excluir_cliente(nome_procurado):
    clientes = listar_clientes()

    if not clientes:
        return False

    cliente_encontrado = False
    clientes_atualizados = []

    for cliente in clientes:
        nome = cliente["nome"].lower()

        if nome == nome_procurado.lower() and not cliente_encontrado:
            cliente_encontrado = True
            continue
        clientes_atualizados.append(cliente)

    if not cliente_encontrado:
        return False

    reescrever_arquivo(clientes_atualizados)
    return True