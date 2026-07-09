from openpyxl import load_workbook
from src.models import Lancamento
from src.config import ARQUIVO_EXCEL
from src.logger import logger

def carregar_lancamentos():

    logger.info("Carregando lançamentos da planilha...")

    planilha = load_workbook(ARQUIVO_EXCEL)
    pagina_lancamentos = planilha["Lançamentos"]

    lancamentos = []

    for linha in pagina_lancamentos.iter_rows(
        min_row=2,
        values_only=True
    ):
        descricao = linha[0]
        valor = str(linha[1])
        data = linha[2]
        tipo = linha[3]
        categoria = linha[4]
        status = linha[5]

        lancamento = Lancamento(
            descricao=descricao,
            valor=valor,
            data=data,
            tipo=tipo,
            categoria=categoria,
            status=status,

    )
        lancamentos.append(lancamento)
    
    logger.info(f"{len(lancamentos)} lançamentos carregados.")

    return lancamentos