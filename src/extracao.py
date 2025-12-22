import json

import pandas as pd

from config.settings import DATA_DIR
from helpers.csv_utils import criar_arquivo_csv
from trello import Trello


def extrair_dados(quadro: Trello) -> None:
    """Extrai dados do Trello e salva em arquivos CSV."""
    colunas_cartoes = ["id", "idList", "idLabels", "dateLastActivity", "desc", "name", "url"]
    colunas_etiquetas_cartoes = ["id", "idLabels"]

    cartoes_json = quadro.obter_cartoes()
    etiquetas_json = quadro.obter_etiquetas()
    listas_json = quadro.obter_listas()

    criar_arquivo_csv("cartoes", cartoes_json, colunas_cartoes)
    criar_arquivo_csv("etiquetas", etiquetas_json)
    criar_arquivo_csv("listas", listas_json)
    criar_arquivo_csv("etiquetas_cartoes", cartoes_json, colunas_etiquetas_cartoes)
