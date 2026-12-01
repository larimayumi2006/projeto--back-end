from werkzeug.security import generate_password_hash, check_password_hash
from models.conexaoBanco import conexaoBanco


class Autentica:

    def Autenticar_usuario(self, nome):
        conexao = conexaoBanco()
        if conexao is None:
            return None

        cursor = None
        try:
            cursor = conexao.cursor(dictionary=True)
            cursor.execute(
                "SELECT id, nome, senha_hash FROM users WHERE nome = %s LIMIT 1",
                (nome.strip(),),
            )
            return cursor.fetchone()
        except Exception as erro:
            print(f"Erro ao buscar usuário: {erro}")
            return None
        finally:
            if cursor:
                cursor.close()
            if conexao and conexao.is_connected():
                conexao.close()

    def criar_usuario(self, nome, senha, email):
        conexao = conexaoBanco()
        if conexao is None:
            return False

        cursor = None
        try:
            senha_hash = generate_password_hash(senha)
            cursor = conexao.cursor()
            cursor.execute(
                "INSERT INTO users (nome, senha_hash , email) VALUES (%s, %s, %s)",
                (nome.strip(), senha_hash, email.strip()),
            )
            conexao.commit()
            return True
        
        except Exception as erro:
            conexao.rollback()
            print(f"Erro ao criar usuário: {erro}")
            return False
        finally:
            if cursor:
                cursor.close()
            if conexao and conexao.is_connected():
                conexao.close()

    def senha_valida(self, senha_hash, senha_digitada):
        pass 
    #usar check_password_hash(senha_hash, senha_digitada) para validar a senha digitada com a senha armazenada no banco de dados