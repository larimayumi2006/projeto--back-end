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
