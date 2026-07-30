from models.chamado import Chamado
from repositories.chamado_repository import (
    abrir_chamado,
    listar_chamados,
    buscar_chamado_id,
    atualizar_status,
    excluir_chamado
)


def cadastrar_chamado():
    titulo = input("Título: ")
    descricao = input("Descrição: ")
    solicitante = input("Solicitante: ")
    setor = input("Setor: ")
    prioridade = input("Prioridade: ")

    chamado = Chamado(
        None,
        titulo,
        descricao,
        solicitante,
        setor,
        prioridade,
        "Aberto"
    )

    abrir_chamado(chamado)

    print("Chamado cadastrado com sucesso!")


def listar():
    chamados = listar_chamados()

    for chamado in chamados:
        print(chamado)


def buscar():
    id = int(input("Informe o ID: "))

    chamado = buscar_chamado_id(id)

    print(chamado)


def atualizar():
    id = int(input("Informe o ID: "))
    status = input("Novo status: ")

    atualizar_status(id, status)

    print("Status atualizado com sucesso!")


def excluir():
    id = int(input("Informe o ID: "))

    excluir_chamado(id)

    print("Chamado excluído com sucesso!")