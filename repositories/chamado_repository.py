from database.conexao import conectar_banco

from models.chamado import Chamado

def abrir_chamado(chamado: Chamado):
    conexao = conectar_banco()
    cursor  = conexao.cursor()

    cursor.execute(

        """
        INSERT INTO Chamados
        (Titulo, Descricao, Solicitante, Setor, Prioridade, Status)
        VALUES (?, ?, ?, ?, ?, ?)
                
        """,
        chamado.titulo,
        chamado.descricao,
        chamado.solicitante,
        chamado.setor,
        chamado.prioridade,
        chamado.status,

    )

    conexao.commit(),
    conexao.close(),

def listar_chamados():
        conexao = conectar_banco()
        cursor  = conexao.cursor()

        cursor.execute(

        """
        SELECT
            Id,
            Titulo,
            Descricao,
            Solicitante,
            Setor,
            Prioridade,
            Status
        FROM Chamados
                
        """,

    )   

        chamados = cursor.fetchall()

        conexao.close()

        return chamados

def buscar_chamado_id(id):
        conexao = conectar_banco()
        cursor = conexao.cursor()

        cursor.execute(
        """
        SELECT
            Id,
            Titulo,
            Descricao,
            Solicitante,
            Setor,
            Prioridade,
            Status
        FROM Chamados
        WHERE Id = ?
        """,
        id
    )

        chamado = cursor.fetchone()

        conexao.close()

        return chamado

def atualiar_status(id, novo_status):
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute(
        """
        UPDATE Chamados
        SET Status = ?
        WHERE Id = ?
        """,
        novo_status,
        id
    )

    conexao.commit()
    conexao.close()


def excluir_chamado(id):
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute(
        """
        DELETE FROM Chamados
        WHERE Id = ?
        """,
        id
    )

    conexao.commit()
    conexao.close()
