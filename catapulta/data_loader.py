import pandas as pd

def carregar_dados_catapulta(caminho_csv):
    """
    Usa o Pandas para ler o arquivo CSV de experimentos.
    """
    df = pd.read_csv(caminho_csv)
    return df