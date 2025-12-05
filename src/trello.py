import json

import requests
from loguru import logger


class Trello:
    def __init__(self, api_key: str, token: str, board_id: str | None = None) -> None:
        self.api_key = api_key
        self.token = token
        self.board_id = board_id
        self.base_url = "https://api.trello.com/1/"

    def obter_quadros(self) -> str | None:
        if self.board_id is not None:
            url = f"{self.base_url}members/me/boards/"
            query = {"key": self.api_key, "token": self.token, "id": self.board_id}
            try:
                logger.info("Obtendo quadros do Trello...")
                resposta = requests.get(url, params=query, timeout=10)

                dados = json.dumps(resposta.json(), indent=4)
                logger.info(f"Quadros obtidos com sucesso: {dados}")

            except requests.RequestException as e:
                logger.error(f"Erro ao obter quadros do Trello: {e}")
                return None
            else:
                return dados
        else:
            logger.warning("Nenhum ID de quadro fornecido. Exibindo todos os quadros disponíveis.")
            query = {"fields": ["name", "url"], "key": self.api_key, "token": self.token}
            url = f"{self.base_url}members/me/boards?"
            try:
                resposta = requests.get(url, params=query, timeout=10)

                dados = json.dumps(resposta.json(), indent=4)
                logger.info(f"Quadros obtidos com sucesso: {dados}")

            except requests.RequestException as e:
                logger.error(f"Erro ao obter quadros do Trello: {e}")
                return None
            else:
                return dados
