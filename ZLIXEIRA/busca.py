
from models.conexaoBanco import conexaoBanco
from ZLIXEIRA.selectBanco import selectBanco


def busca(dados):
    conec = conexaoBanco()

    if conec is None:
        return None

    try:
        comando = "SELECT * FROM produtos WHERE nome LIKE %s"
        parametros = (f"%{dados}%",)

        resultado = selectBanco(comando, conec, parametros)

        return resultado

    finally:
        conec.close()
