from models.conexaoBanco import conexaoBanco

class Produtos:

    def buscar_produtos(self, dados):
        conec = conexaoBanco()

        if conec is None:
            return None

        cursor = None
        try:
            cursor = conec.cursor()

            comando = "SELECT * FROM produtos WHERE nome LIKE %s"
            parametros = (f"%{dados}%",)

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