# importações de bibliotecas externas
from flask import Blueprint , request

# importações dentro do projeto
from extensao import limiter
from controllers.produto_controllers import extrair_produto
from models.Users import Users


#serve para ligar as rotas no app.py (evitar referencia circular)
bpUsers = Blueprint('bpUsers' , __name__)
produtos_model = Users()


@bpUsers.route('/users', methods=['GET'])
@limiter.limit("15 per minute")
def listar_users():
    pagina = int(request.args.get('pagina', 1))
    limite = int(request.args.get('limite', 2))

    resultado = produtos_model.buscar_users("", pagina=pagina, limite=limite)

    if resultado is None:
        return {"erro": "Não foi possível consultar os usuários"}, 500

    users = []

    for user in resultado:
        users.append({
            "id": user[0],
            "nome": user[1],
            "produtos": extrair_produto(produtos_model.listar_produtos_por_usuario(user[0])) #Arrumar isso aqui
        })

    return users