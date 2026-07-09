from playwright.sync_api import sync_playwright
from src.auth import fazer_login
from src.excel import carregar_lancamentos
from src.lancamentos import cadastrar_lancamento
from src.logger import logger


def main():

    browser = None

    try:
        with sync_playwright() as p:

            logger.info("Programa iniciado")

            browser = p.chromium.launch(headless=False)
            context = browser.new_context(
                viewport={'width': 1902, 'height': 1080},
                accept_downloads=True,
                locale='pt-BR',
            )
            page = context.new_page()
            page.set_default_timeout(30000)
            page.set_default_navigation_timeout(60000)

            fazer_login(page)

            lancamentos = carregar_lancamentos()

            for lancamento in lancamentos:
                cadastrar_lancamento(page, lancamento)

            logger.info("Automação concluída com sucesso.")

    except Exception as erro:
        logger.error(f"Erro durante a execução: {erro}")

    finally:
        if browser is not None:
            browser.close()
        logger.info("Programa encerrado.")


if __name__ == "__main__":
    main()
