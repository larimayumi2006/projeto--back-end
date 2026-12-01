from flask import Flask, request , Blueprint
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity, get_jwt
# tem que instalar a biblioteca flask_jwt_extended para funcionar: pip install Flask_JWT_extended

from models.Autentica import Autentica

bpAutenticacao = Blueprint("bpAutenticacao", __name__, url_prefix="/autenticacao")
autenticacao = Autentica()


@bpAutenticacao.route("/register", methods=["POST"])
def registrar():
    dados = request.get_json(silent=True) or {}
    username = (dados.get("username") or "").strip()
    password = dados.get("password") or ""

    if not username or not password:
        return {"msg": "Informe username e password"}, 400

    if not autenticacao.criar_usuario(username, password):
        return {"msg": "Não foi possível cadastrar"}, 400

    return {"msg": "Usuário criado"}, 201


@bpAutenticacao.route("/login", methods=["POST"])
def login():
    dados = request.get_json(silent=True) or {}
    username = (dados.get("username") or "").strip()
    password = dados.get("password") or ""

    usuario = autenticacao.Autenticar_usuario(username)
    if not usuario or not autenticacao.senha_valida(usuario["senha_hash"], password):
        return {"msg": "Credenciais inválidas"}, 401

    token = create_access_token(
        identity=str(usuario["id"]),
        additional_claims={"username": usuario["nome"]},
    )
    return {"token": token}, 200


@bpAutenticacao.route("/protected", methods=["GET"])
@jwt_required()
def protegido():
    user_id = get_jwt_identity()
    claims = get_jwt()
    return {"msg": f"Bem-vindo, {claims.get('username')} (id {user_id})!"}, 200


@bpAutenticacao.route("/logout", methods=["POST"])
@jwt_required()
def logout():
    # remover o token 
    return {"msg": "Logout realizado"}, 200