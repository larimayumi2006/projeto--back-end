import mysql.connector
from mysql.connector import Error

def conexaoBanco():
    try:
        #tenta conectar o BD MSQL
        conexao = mysql.connector.connect(
            host= "127.0.0.1",
            user= "Larissa",
            password= "Larissa.2006",
            database="lojinha"              
        )
         # Retorna a conexão quando ela estiver ativa.
        if conexao.is_connected():
            print("Conexão com o MySQL estabelecida.")
            return conexao

        # Informa que não foi possível estabelecer a conexão.
        conexao.close()
        return None

    except Error as erro:
        # Exibe o erro sem revelar a senha.
        print(f"Erro ao conectar ao MySQL: {erro}")
        return None


