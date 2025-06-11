"""
Transforma dados de forma genérica (sem renomear fixo)
"""

import pandas as pd


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Limpeza genérica de nulos em todas as colunas.

    :param df: DataFrame de entrada
    :return: DataFrame limpo
    """
    print("🔍 Fazendo limpeza genérica de nulos...")
    df = df.fillna("N/A")
    print("✅ Limpeza concluída.")
    return df
