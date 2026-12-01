from models.conexaoBanco import conexaoBanco

class Users:

    def buscar_users(self, dados , pagina=1, limite=8):
        conec = conexaoBanco()

        if conec is None:
            return None

        cursor = None
        try:
            cursor = conec.cursor()

            comando = """SELECT * FROM users 
            WHERE nome LIKE %s 
            LIMIT %s OFFSET %s""" # não traz todos os produtos de uma vez, mas sim um limite de produtos por página
            parametros = (f"%{dados}%", limite, (pagina - 1) * limite) # Calcula o deslocamento com base na página e no limite

            cursor.execute(comando, parametros)

            # Retorna os registros encontrados.
            return cursor.fetchall()

        except Exception as erro:
            print(f"Erro ao executar SELECT: {erro}")
            return None

        finally:
            # Fecha o cursor mesmo se ocorrer um erro.
            if cursor is not None:
                cursor.close()
            if conec is not None and conec.is_connected():
                conec.close()

    def listar_produtos_por_usuario(self, user_id):
        conec = conexaoBanco()

        if conec is None:
            return None

        cursor = None
        try:
            cursor = conec.cursor()

            comando = """SELECT * FROM produtos 
            WHERE ID_user = %s"""  # 'ID_user' na tabela 'produtos'
            parametros = (user_id,)

            cursor.execute(comando, parametros)

            # Retorna os registros encontrados.
            return cursor.fetchall()

        except Exception as erro:
            print(f"Erro ao executar SELECT: {erro}")
            return None

        finally:
            # Fecha o cursor mesmo se ocorrer um erro.
            if cursor is not None:
                cursor.close()
            if conec is not None and conec.is_connected():
                conec.close()
    