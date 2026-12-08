# importações de bibliotecas externas
from flask import Blueprint , request
from flask_jwt_extended import jwt_required, get_jwt_identity 
from flask_pydantic import validate
from pydantic import BaseModel, Field, field_validator
import bleach 

# importações dentro do projeto
from extensao import limiter
from models.Produtos import Produtos


#serve para ligar as rotas no app.py (evitar referencia circular)
bpProduto = Blueprint('bpProduto' , __name__)
produtos_model = Produtos()


class ProdutoCreate(BaseModel):
    nome: str = Field(min_length=1, max_length=100)
    preco: float = Field(gt=0)
    avaliacao: int = Field(ge=1, le=5)
    categoria: str = Field(min_length=1, max_length=50)

    @field_validator("nome", "categoria")
    @classmethod
    def sanitizar_texto(cls, valor):
        # limpa tags HTML/JS (XSS)
        texto_limpo = bleach.clean(valor, tags=[], strip=True).strip()
        if not texto_limpo:
            raise ValueError("Campo obrigatório")
        return texto_limpo


@bpProduto.route('/produtos', methods=['GET'])
def listar_produtos():
    pagina = int(request.args.get('pagina', 1))
    limite = int(request.args.get('limite', 8))
    busca = request.args.get('busca', '').strip()

    resultado = produtos_model.buscar_produtos(busca, pagina=pagina, limite=limite)

    if resultado is None:
        return {"erro": "Não foi possível consultar os produtos"}, 500

    return extrair_produto(resultado)

"""
@bpProduto.route('/produtos', methods=['GET'])
@limiter.limit("1 per minute")
def listar_produtos():
    pagina = int(request.args.get('pagina', 1))
    limite = int(request.args.get('limite', 8))

    resultado = produtos_model.buscar_produtos("", pagina=pagina, limite=limite)

    if resultado is None:
        return {"erro": "Não foi possível consultar os produtos"}, 500

    return extrair_produto(resultado)
"""

@bpProduto.route('/produtos_novos', methods=['POST'])
@jwt_required()  
@validate()
@limiter.limit("5 per minute")     
def cadastrar_produto(body: ProdutoCreate):
    id_user = int(get_jwt_identity())

    novo_id = produtos_model.inserir_produtos(
        body.nome,
        body.preco,
        body.avaliacao,
        body.categoria,
        id_user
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
