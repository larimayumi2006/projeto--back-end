# importações de bibliotecas externas
from flask import Flask, request , Blueprint
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity, get_jwt

# importações dentro do projeto
from extensao import limiter
from models.Autentica import Autentica


bpAutenticacao = Blueprint("bpAutenticacao", __name__, url_prefix="/autenticacao")
autenticacao = Autentica()


@bpAutenticacao.route("/logon", methods=["POST"])
@limiter.limit("5 per minute")
def logon():
    dados = request.get_json(silent=True) or {}
    username = (dados.get("username") or "").strip()
    senha = dados.get("password") or ""
    email = (dados.get("email") or "").strip().lower()

    if not username or not senha or not email:
        return {"msg": "Informe username, email e password"}, 400

    if not autenticacao.criar_usuario(username, senha, email):
        return {"msg": "Não foi possível cadastrar"}, 400

    return {"msg": "Usuário criado"}, 201 # 201 fala que o recurso foi criado com sucesso


@bpAutenticacao.route("/login", methods=["POST"])
@limiter.limit("5 per minute")
def login():
    dados = request.get_json(silent=True) or {}
    senha = dados.get("password") or ""
    email = (dados.get("email") or "").strip().lower() #####

    if not email or not senha:
            return {"msg": "Informe email e password"}, 400
    
    usuario = autenticacao.Autenticar_usuario(email)
    if not usuario or not autenticacao.senha_valida(usuario["senha_hash"], senha):
        return {"msg": "Credenciais inválidas"}, 401 # 401 fala que o usuário não está autorizado a acessar o recurso

    token = create_access_token( #assina com a secret key e cria o token JWT (manda dps no header da requisição)
        identity=str(usuario["id"]),
        additional_claims={"email": usuario["email"], "username": usuario["nome"]}, #adiciona informações extras no token
    )
    return {"token": token}, 200


@bpAutenticacao.route("/protegido", methods=["GET"]) #rota teste
@jwt_required()
def protegido():
    user_id = get_jwt_identity() # obtém o ID do usuário autenticado
    info_token_adicionais = get_jwt() # informações adicionadas em additional_claims
    return {"msg": f"Usuário: {info_token_adicionais.get('username')}, email: {info_token_adicionais.get('email')}"}, 200



@bpAutenticacao.route("/logout", methods=["POST"])
@jwt_required()
@limiter.limit("5 per minute")
def logout():
    # LEMBRAR de remover o token 
    return {"msg": "Logout realizado"}, 200