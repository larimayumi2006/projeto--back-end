from flask import Blueprint , request, send_from_directory
from models.Produtos import Produtos

produto_controller = Blueprint('produto', __name__)
produtos = Produtos()

