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
                resposta.encoding = "utf-8"
                dados = json.dumps(resposta.json(), indent=4, ensure_ascii=False)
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
                resposta.encoding = "utf-8"
                dados = json.dumps(resposta.json(), indent=4, ensure_ascii=False)
                logger.info(f"Quadros obtidos com sucesso: {dados}")
            except requests.RequestException as e:
                logger.error(f"Erro ao obter quadros do Trello: {e}")
                return None
            else:
                return dados

    def obter_cartoes(self) -> dict:
        url = f"{self.base_url}boards/{self.board_id}/cards"
        query = {"key": self.api_key, "token": self.token}
        try:
            logger.info("Obtendo cartões do Trello...")
            resposta = requests.get(url, params=query, timeout=10)
            resposta.encoding = "utf-8"
            dados = json.dumps(resposta.json(), indent=4, ensure_ascii=False)
            dados_json = json.loads(dados)
            logger.info("Cartões obtidos com sucesso.")
        except requests.RequestException as e:
            logger.error(f"Erro ao obter cartões do Trello: {e}")
            raise requests.RequestException from e
        else:
            return dados_json

    def obter_etiquetas(self) -> dict:
        url = f"{self.base_url}boards/{self.board_id}/labels"
        query = {"key": self.api_key, "token": self.token, "fields": ("id", "name")}
        try:
            logger.info("Obtendo etiquetas do Trello...")
            resposta = requests.get(url, params=query, timeout=10)
            resposta.encoding = "utf-8"
            dados = json.dumps(resposta.json(), indent=4, ensure_ascii=False)
            dados_json = json.loads(dados)
            logger.info("Etiquetas obtidas com sucesso.")
        except requests.RequestException as e:
            logger.error(f"Erro ao obter etiquetas do Trello: {e}")
            raise requests.RequestException from e
        else:
            return dados_json

    def obter_listas(self) -> dict:
        url = f"{self.base_url}boards/{self.board_id}/lists"
        query = {"key": self.api_key, "token": self.token, "fields": ("id", "name")}
        try:
            logger.info("Obtendo listas do Trello...")
            resposta = requests.get(url, params=query, timeout=10)
            resposta.encoding = "utf-8"
            dados = json.dumps(resposta.json(), indent=4, ensure_ascii=False)
            dados_json = json.loads(dados)
            logger.info("Listas obtidas com sucesso.")
        except requests.RequestException as e:
            logger.error(f"Erro ao obter listas do Trello: {e}")
            raise requests.RequestException from e
        else:
            return dados_json
