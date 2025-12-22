import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

# Acessar as variáveis de ambiente do Trello
TRELLO_API_KEY = os.getenv("TRELLO_API_KEY", "")
TRELLO_TOKEN = os.getenv("TRELLO_TOKEN", "")

# Nome do quadro do Trello
TRELLO_BOARD_ID = os.getenv("TRELLO_BOARD_ID", None)

# Pasta de saída dos dados extraídos via API
PROJECT_DIR = Path(__file__).parent.parent.parent
DATA_DIR = PROJECT_DIR / "data"


def validar_credenciais_trello() -> bool:
    """Valida se as variáveis de ambiente necessárias estão definidas."""
    if not TRELLO_API_KEY:
        msg = "A variável de ambiente TRELLO_API_KEY não está definida."
        raise ValueError(msg)
    if not TRELLO_TOKEN:
        msg = "A variável de ambiente TRELLO_TOKEN não está definida."
        raise ValueError(msg)
    return True
