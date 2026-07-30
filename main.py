from repositories.chamado_repository import *
from models.chamado import Chamado

while True:

    print("""
========= HELP DESK =========
1 - Abrir chamado
2 - Listar chamados
3 - Buscar chamado por ID
4 - Atualizar status
5 - Excluir chamado
0 - Sair
=============================
""")

    opcao = input("Escolha: ")

    if opcao == "1":

        chamado = Chamado(
            None,
            input("Título: "),
            input("Descrição: "),
            input("Solicitante: "),
            input("Setor: "),
            input("Prioridade: "),
            "Aberto"
        )

        abrir_chamado(chamado)

        print("Chamado cadastrado!")

    elif opcao == "2":

        chamados = listar_chamados()

        for chamado in chamados:
            print("--------------------------------")
            print("ID:", chamado.Id)
            print("Título:", chamado.Titulo)
            print("Descrição:", chamado.Descricao)
            print("Solicitante:", chamado.Solicitante)
            print("Setor:", chamado.Setor)
            print("Prioridade:", chamado.Prioridade)
            print("Status:", chamado.Status)

    elif opcao == "3":

        id = int(input("ID: "))

        chamado = buscar_chamado_id(id)

        print(chamado)

    elif opcao == "4":

        id = int(input("ID: "))
        status = input("Novo status: ")

        atualiar_status(id, status)

        print("Status atualizado!")

    elif opcao == "5":

        id = int(input("ID: "))

        excluir_chamado(id)

        print("Chamado excluído!")

    elif opcao == "0":
        break

    else:
        print("Opção inválida.")