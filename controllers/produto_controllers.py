from flask import Blueprint , request
from models.Produtos import Produtos


#serve para ligar as rotas no app.py (evitar referencia circular)
bpProduto = Blueprint('bpProduto' , __name__)
produtos_model = Produtos()

@bpProduto.route('/produtos', methods=['GET'])
def listar_produtos():
    pagina = int(request.args.get('pagina', 1))
    limite = int(request.args.get('limite', 8))

    resultado = produtos_model.buscar_produtos("", pagina=pagina, limite=limite)

    if resultado is None:
        return {"erro": "Não foi possível consultar os produtos"}, 500

    return extrair_produto(resultado)
# Rota REST para cadastrar um novo produto (versão inicial sem validação/JWT)
@bpProduto.route('/produtos', methods=['POST'])
def cadastrar_produto():
    # Lê o JSON enviado no corpo da requisição POST
    dados = request.get_json() or {}

    # Por enquanto usa um ID_user fixo (ex.: 1) só para testar o INSERT antes de ligar o JWT
    novo_id = produtos_model.inserir_produtos(
        dados.get('nome'),
        dados.get('preco'),
        dados.get('avaliacao'),
        dados.get('categoria'),
        1
    )

    if novo_id is None:
        return {"erro": "Não foi possível cadastrar o produto"}, 500

    return {
        "mensagem": "Produto cadastrado com sucesso",
        "id": novo_id
    }, 201
def extrair_produto(resultado):
    produtos = []

    for produto in resultado:
        produtos.append({
            "id": produto[0],
            "nome": produto[1],
            "preco": float(produto[2]),
            "avaliacao": produto[3],
            "categoria": produto[4]
        })

    return produtos
