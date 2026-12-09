from clientes import (
    registrar_cliente,
    buscar_cliente,
    listar_clientes,
    atualizar_cidade,
    excluir_cliente,
)

while True:
    opcao = input(
        "========== SISTEMA DE CLIENTES ==========\n"
        "1 - Cadastrar cliente\n"
        "2 - Buscar cliente\n"
        "3 - Listar clientes\n"
        "4 - Atualizar cidade\n"
        "5 - Excluir cliente\n"
        "0 - Sair"
    )

    if opcao == "1":
        nome = input("Digite o nome do cliente: ")
        telefone = input("Digite o telefone do cliente: ")
        cidade = input("Digite a cidade do cliente: ")

        if registrar_cliente(nome, telefone, cidade):
            print("Cliente cadastrado com sucesso")
        else:
            print("Algo deu erro.")  # provisório

    elif opcao == "2":
        nome_procurado = input("Digite o nome que deseja procurar: ")

        cliente = buscar_cliente(nome_procurado)
        if cliente is None:
            print("Cliente não encontrado.")
        else:
            print(cliente["nome"], cliente["telefone"], cliente["cidade"])

    elif opcao == "3":
        clientes = listar_clientes()

        for cliente in clientes:
            print(
                f"Cliente: {cliente["nome"]} - Telefone: {cliente["telefone"]} - Cidade: {cliente["cidade"]}"
            )
    elif opcao == "4":
        ...
        #agora aqui...
    elif opcao == "5":
        ...
    elif opcao == "0":
        ...
    else:
        print("Opção inválida. Tente novamente.")
