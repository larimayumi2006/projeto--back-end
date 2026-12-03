from models.conexaoBanco import conexaoBanco

class Produtos:

    def buscar_produtos(self, dados , pagina=1, limite=8):
        conec = conexaoBanco()

        if conec is None:
            return None

        cursor = None
        try:
            cursor = conec.cursor()

            comando = """SELECT * FROM produtos 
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

    def inserir_produtos(self, nome, preco, avaliacao, categoria, id_user):
        conec = conexaoBanco()

        if conec is None:
            return None

        cursor = None
        try:
            cursor = conec.cursor()
            
            #%s: evitar SQL Injection
            comando = """INSERT INTO produtos (nome, preco, avaliacao, categoria, ID_user)
                         VALUES (%s, %s, %s, %s, %s)"""
            parametros = (nome, preco, avaliacao, categoria, id_user)

            cursor.execute(comando, parametros)
            conec.commit() 

            return cursor.lastrowid  

        except Exception as erro:
            conec.rollback()  
            print(f"Erro ao executar INSERT: {erro}")
            return None

        finally:
            if cursor is not None:
                cursor.close()
            if conec is not None and conec.is_connected():
                conec.close()

