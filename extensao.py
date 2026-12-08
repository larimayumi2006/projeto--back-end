from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    key_func=get_remote_address, # ip do cliente
    storage_uri="memory://", #guarda limite de requisições na memória (projeto local)
)