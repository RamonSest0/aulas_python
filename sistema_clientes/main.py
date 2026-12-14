from clientes import (
    registrar_cliente,
    buscar_cliente,
    listar_clientes,
    atualizar_cidade,
    excluir_cliente,
)


def menu():
    while True:
        opcao = input(
            "========== SISTEMA DE CLIENTES ==========\n"
            "1 - Cadastrar cliente\n"
            "2 - Buscar cliente\n"
            "3 - Listar clientes\n"
            "4 - Atualizar cidade\n"
            "5 - Excluir cliente\n"
            "0 - Sair\n"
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

            if not clientes:
                print("Nenhum cliente encontrado.")
            else:
                for cliente in clientes:
                    print(
                        f"Cliente: {cliente['nome']} - Telefone: {cliente['telefone']} - Cidade: {cliente['cidade']}"
                    )

        elif opcao == "4":
            nome_procurado = input(
                "Digite o nome do cliente que deseja alterar a cidade: "
            )
            nova_cidade = input("Digite o nome da nova cidade: ")

            if atualizar_cidade(nome_procurado, nova_cidade):
                print("Cidade atualizada com sucesso!")
            else:
                print("Deu ruim. Tente novamente.")

        elif opcao == "5":
            nome_procurado = input("Digite o nome do cliente que deseja excluir: ")

            if excluir_cliente(nome_procurado):
                print("Cliente foi excluido.")
            else:
                print("Algo deu erro. Tente novamente.")

        elif opcao == "0":
            print("Saindo...")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    menu()

    # bora testar
