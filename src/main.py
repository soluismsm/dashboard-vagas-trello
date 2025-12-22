import json
from pprint import pp
from tarfile import NUL

import requests
from loguru import logger

from config.settings import (
    TRELLO_API_KEY,
    TRELLO_BOARD_ID,
    TRELLO_TOKEN,
    validar_credenciais_trello,
)
from extracao import extrair_dados
from trello import Trello


def main() -> None:
    """Lógica principal do programa."""
    # Validar chave de API e token
    if validar_credenciais_trello():
        logger.info("Credenciais do Trello validadas com sucesso.")

    trello_vagas = Trello(api_key=TRELLO_API_KEY, token=TRELLO_TOKEN, board_id=TRELLO_BOARD_ID)

    logger.info("Extraindo dados do Trello...")
    extrair_dados(trello_vagas)


if __name__ == "__main__":
    main()
