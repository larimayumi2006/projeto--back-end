from flask import Blueprint, render_template , request
from models.Produtos import Produtos


#serve para ligar as rotas no app.py (evitar referencia circular)
bpProduto = Blueprint('bpProduto' , __name__)
produtos_model = Produtos()

#Caminho direto p pasta
#front_d = Path(__file__).resolve().parent.parent / "frontE"

#Env do HTML do FE qnd a pagina principal é abeta
@bpProduto.route('/')
def home():
    return render_template('index.html')
   
#rota pesquisa
@bpProduto.route('/pesquisar', methods=['GET'])
def pesquisar():
    dados_input = request.args.get('nome_Produto', '').strip() #remove espaços extras no inicio e fim

    if not dados_input:
        return {"erro" : "Digite o nome de um produto"}, 400
        
    resultado = produtos_model.buscar_produtos(dados_input)

    if resultado is None:
        return {"erro": "Não foi possivel consultar os produtos"}, 500
    #produtos encontardos
    return{"resultado": resultado}


@bpProduto.route('/produtos', methods=['GET'])
def listar_produtos():
    pagina = int(request.args.get('pagina', 1))
    limite = int(request.args.get('limite', 8))

    resultado = produtos_model.buscar_produtos("", pagina=pagina, limite=limite)

    if resultado is None:
        return {"erro": "Não foi possível consultar os produtos"}, 500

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
