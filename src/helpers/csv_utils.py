import pandas as pd

from config.settings import DATA_DIR


def criar_arquivo_csv(nome: str, objeto_trello: dict, colunas: list[str] | None = None) -> None:
    """Extraí dados de cartões no formato JSON e retorna um arquivo CSV com Pandas."""
    arquivo_csv = DATA_DIR / f"{nome}.csv"

    df = pd.json_normalize(objeto_trello)
    if colunas:
        df = df[colunas]

    # Expande etiquetas_cartoes para uma linha por cartao-etiqueta
    if nome == "etiquetas_cartoes":
        linhas = []
        for _, row in df.iterrows():
            cartao_id = row["id"]
            etiquetas = row["idLabels"]
            if etiquetas:
                for etiqueta_id in etiquetas:
                    linhas.append({"cartao_id": cartao_id, "etiqueta_id": etiqueta_id})
        df_expandido = pd.DataFrame(linhas)
        df_expandido.to_csv(arquivo_csv, index=False, sep=";", quoting=1, encoding="utf8")
    else:
        df.to_csv(arquivo_csv, index=False, sep=";", quoting=1, encoding="utf8")
