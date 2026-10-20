from flask import Flask , render_template
from flask_cors import CORS
from controllers.produto_controllers import bpProduto

app = Flask(__name__)
CORS(app)
app.register_blueprint(bpProduto)

if __name__ == '__main__':
    app.run(debug=True, port=3000, host='0.0.0.0')