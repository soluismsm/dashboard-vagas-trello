import json
from tarfile import NUL

import requests
from loguru import logger

from config.settings import (
    TRELLO_API_KEY,
    TRELLO_BOARD_ID,
    TRELLO_TOKEN,
    validar_credenciais_trello,
)
from trello import Trello


def main() -> None:
    """Lógica principal do programa."""
    # Validar chave de API e token
    if validar_credenciais_trello():
        logger.info("Credenciais do Trello validadas com sucesso.")

    # Com BOARD_ID
    trello_vagas = Trello(api_key=TRELLO_API_KEY, token=TRELLO_TOKEN, board_id=TRELLO_BOARD_ID)
    # Sem BOARD_ID
    trello_vagas2 = Trello(api_key=TRELLO_API_KEY, token=TRELLO_TOKEN)

    logger.info("Obtendo quadros do Trello com BOARD_ID...")
    trello_vagas.obter_quadros()

    logger.info("Obtendo quadros do Trello sem BOARD_ID...")
    trello_vagas2.obter_quadros()


if __name__ == "__main__":
    main()
