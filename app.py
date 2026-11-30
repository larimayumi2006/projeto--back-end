from flask import Flask , render_template
from flask_cors import CORS
from controllers.produto_controllers import bpProduto
from controllers.Users_controllers import bpUsers

app = Flask(__name__)
CORS(app)
app.register_blueprint(bpProduto)
app.register_blueprint(bpUsers)

#Env do HTML do FE qnd a pagina principal é aberta
@app.route('/')
def home():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True, port=3000, host='0.0.0.0')