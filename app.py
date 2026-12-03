from flask import Flask , render_template
from flask_cors import CORS
from flask_jwt_extended import JWTManager

from controllers.produto_controllers import bpProduto
from controllers.Users_controllers import bpUsers
from controllers.Autentica_controller import bpAutenticacao

import logging  
from flask import jsonify  

app = Flask(__name__)
CORS(app)

app.config['JWT_SECRET_KEY'] = 'Chave super secreta'
jwt = JWTManager(app)

app.register_blueprint(bpProduto)
app.register_blueprint(bpUsers)
app.register_blueprint(bpAutenticacao)
app.logger.setLevel(logging.INFO)  # nível de log

@app.errorhandler(Exception)
def handle_exception(e):
    app.logger.error(f"Erro na aplicação: {str(e)}")  # registra erro
    codigo = getattr(e, "code", 500)
    descricao = getattr(e, "description", "Erro interno do servidor")
    return jsonify(error=str(descricao)), codigo

#Env do HTML do FE qnd a pagina principal é aberta
@app.route('/')
def home():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True, port=3000, host='0.0.0.0')
