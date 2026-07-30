import pyodbc

def conectar_banco():
    conexao = pyodbc.connect(
        "Driver={SQL Server};"
        "Server=DESKTOP-S21OR6N\\SQLEXPRESS;"
        "Database=SistemaControleChamadas;"
        "Trusted_Connection=yes;"
    )

    return conexao

print("Conexão bem sucedida")