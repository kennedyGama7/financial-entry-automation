import re
from src.logger import logger

def cadastrar_lancamento(page, lancamento):

    logger.info(
        f"Cadastrando lançamento | "
        f"Descrição: {lancamento.descricao} | "
        f"Valor: {lancamento.valor} | "
        f"Data: {lancamento.data} | "
        f"Tipo: {lancamento.tipo} | "
        f"Categoria: {lancamento.categoria} | "
        f"Status: {lancamento.status}"
    )
    
    
    page.get_by_role(
        "button",
        name="Novo Lançamento"
    ).click()
   
    campo_descricao = page.get_by_test_id("input-description")
    campo_descricao.click()
    campo_descricao.fill(lancamento.descricao)
    
    campo_valor = page.get_by_test_id("input-amount")
    campo_valor.click()
    campo_valor.fill(lancamento.valor)
    
    campo_data = page.get_by_test_id("input-date")
    campo_data.click()
    campo_data.fill(lancamento.data)

    
    campo_tipo = page.get_by_test_id("select-type")
    campo_tipo.select_option(
        lancamento.tipo.upper()
)
    
    campo_categoria = page.get_by_test_id("select-category")
    campo_categoria.select_option(
        lancamento.categoria
)
    
    campo_status = page.locator("div").filter(has_text=re.compile(r"^StatusPendentePagoAtrasado$")).get_by_role("combobox")
    campo_status.select_option(lancamento.status.upper())
    
    page.get_by_test_id("btn-save").click()
    page.wait_for_timeout(2000)
    
    logger.info(
    f"Lançamento '{lancamento.descricao}' cadastrado com sucesso."
)
