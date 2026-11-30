from arquivos import reescrever_arquivo

def excluir_cliente():
    lista = ["Ramon", "Ana Julia"]
    reescrever_arquivo(lista)

print("Módulo clientes carregado!")

"Módulo arquivos carregado!"
"Módulo clientes carregado!"
# Ao importarmos o módulo clientes, em main.py, ele irá começar importando o módulo arquivos. sendo assim o print() de arquivos.py será executado no ato da importação, e por fim, depois da importação, clientes vai executar o "seu" print(). 