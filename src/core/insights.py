"""
Módulo de geração de insights automáticos do NexusMind
"""

import pandas as pd

def get_basic_stats(df: pd.DataFrame) -> pd.DataFrame:
    """
    Retorna estatísticas descritivas básicas para todas as colunas.

    :param df: DataFrame de entrada.
    :return: DataFrame de estatísticas básicas.
    """
    stats = df.describe(include="all").transpose()
    stats["nulos"] = df.isnull().sum()
    return stats

def get_correlations(df: pd.DataFrame) -> pd.DataFrame:
    """
    Retorna matriz de correlações para colunas numéricas.

    :param df: DataFrame de entrada.
    :return: DataFrame de correlações.
    """
    numeric_df = df.select_dtypes(include=["number"])
    if numeric_df.empty:
        print("⚠️ Nenhuma coluna numérica para calcular correlações.")
        return pd.DataFrame()
    corr = numeric_df.corr()
    return corr

def get_value_counts(df: pd.DataFrame, top_n: int = 10) -> dict:
    """
    Retorna as contagens dos principais valores em colunas categóricas.

    :param df: DataFrame de entrada.
    :param top_n: Número de top valores para mostrar.
    :return: Dicionário com contagens por coluna.
    """
    value_counts = {}
    categorical_df = df.select_dtypes(include=["object", "category"])
    for col in categorical_df.columns:
        top_values = df[col].value_counts().head(top_n).to_dict()
        value_counts[col] = top_values
    return value_counts

def generate_insights_summary(df: pd.DataFrame) -> dict:
    """
    Gera um dicionário resumido com todas as análises de insights.

    :param df: DataFrame de entrada.
    :return: Dicionário com estatísticas básicas, correlações e contagens.
    """
    print("🔎 Gerando estatísticas básicas...")
    basic_stats = get_basic_stats(df)

    print("🔎 Calculando correlações...")
    correlations = get_correlations(df)

    print("🔎 Contando valores em colunas categóricas...")
    value_counts = get_value_counts(df)

    summary = {
        "basic_stats": basic_stats.to_dict(),
        "correlations": correlations.to_dict(),
        "value_counts": value_counts
    }

    print("✅ Geração de insights concluída!")
    return summary
