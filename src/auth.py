from src.config import URL_LOGIN, EMAIL, SENHA
from src.logger import logger

def fazer_login(page):

    logger.info("Realizando login...")

    page.goto(
        URL_LOGIN,
        wait_until="domcontentloaded"
    )

    campo_email = page.get_by_role(
        "textbox",
        name="Email"
    )

    campo_email.fill(EMAIL)

    campo_senha = page.get_by_role(
        "textbox",
        name="Senha"
    )

    campo_senha.fill(SENHA)

    botao_entrar = page.get_by_role(
        "button",
        name="Entrar"
    )

    botao_entrar.click()

    page.get_by_role(
        "link",
        name="Lançamentos"
    ).click()

    logger.info("Login realizado com sucesso.")