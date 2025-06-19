"""
Módulo de geração de insights automáticos do NexusMind
"""

import pandas as pd


def get_basic_stats(df: pd.DataFrame) -> pd.DataFrame:
    """
    Retorna estatísticas descritivas básicas, ignorando colunas com tipos não suportados.
    """
    colunas_validas = []
    for col in df.columns:
        try:
            primeiro_valor = df[col].dropna().iloc[0]
            if pd.api.types.is_scalar(primeiro_valor) or pd.api.types.is_numeric_dtype(df[col]):
                colunas_validas.append(col)
        except Exception as e:
            print(f"⚠️ Ignorando coluna '{col}' por erro: {e}")

    try:
        safe_df = df[colunas_validas]
        stats = safe_df.describe(include="all").transpose()
        stats["nulos"] = safe_df.isnull().sum()
        return stats
    except Exception as e:
        print(f"❌ Erro ao gerar estatísticas descritivas: {e}")
        return pd.DataFrame()


def get_correlations(df: pd.DataFrame) -> pd.DataFrame:
    """
    Retorna matriz de correlações para colunas numéricas.
    """
    try:
        numeric_df = df.select_dtypes(include=["number"])
        if numeric_df.empty:
            print("⚠️ Nenhuma coluna numérica para calcular correlações.")
            return pd.DataFrame()
        return numeric_df.corr()
    except Exception as e:
        print(f"❌ Erro ao calcular correlações: {e}")
        return pd.DataFrame()


def get_value_counts(df: pd.DataFrame, top_n: int = 10) -> dict:
    """
    Retorna as contagens dos principais valores em colunas categóricas.
    """
    value_counts = {}
    try:
        categorical_df = df.select_dtypes(include=["object", "category"])
        for col in categorical_df.columns:
            try:
                top_values = df[col].value_counts().head(top_n).to_dict()
                value_counts[col] = top_values
            except Exception as e:
                print(f"⚠️ Erro ao contar valores da coluna '{col}': {e}")
    except Exception as e:
        print(f"❌ Erro geral em get_value_counts: {e}")
    return value_counts


def resumir_estatisticas(basic_stats: pd.DataFrame, max_colunas: int = 5) -> dict:
    """
    Retorna um resumo das estatísticas básicas, limitando a quantidade de colunas para evitar excesso de tokens.
    """
    try:
        colunas = list(basic_stats.index)[:max_colunas]
        return basic_stats.loc[colunas].to_dict()
    except Exception as e:
        print(f"⚠️ Erro ao resumir estatísticas: {e}")
        return {}


def resumir_correlacoes(correlations: pd.DataFrame, top_n: int = 5) -> dict:
    """
    Retorna um resumo das principais correlações, evitando estruturas muito grandes.
    """
    try:
        pares = []
        for i, col in enumerate(correlations.columns):
            for j in range(i + 1, len(correlations.columns)):
                val = correlations.iloc[i, j]
                pares.append(((col, correlations.columns[j]), abs(val)))
        pares.sort(key=lambda x: x[1], reverse=True)
        top_pares = pares[:top_n]
        return {f"{a} ↔ {b}": round(corr, 3) for (a, b), corr in top_pares}
    except Exception as e:
        print(f"⚠️ Erro ao resumir correlações: {e}")
        return {}


def generate_insights_summary(df: pd.DataFrame) -> dict:
    """
    Gera um dicionário resumido com todas as análises de insights, já compactado para uso eficiente em prompts.
    """
    print("🔎 Gerando estatísticas básicas...")
    basic_stats = get_basic_stats(df)

    print("🔎 Calculando correlações...")
    correlations = get_correlations(df)

    print("🔎 Contando valores em colunas categóricas...")
    value_counts = get_value_counts(df)

    summary = {
        "basic_stats": resumir_estatisticas(basic_stats),
        "correlations": resumir_correlacoes(correlations),
        "value_counts": value_counts
    }

    print("✅ Geração de insights concluída!")
    return summary


def gerar_insights_completos(contexto_cliente: dict):
    """
    Gera resposta simulada para teste de API.
    """
    return {"insights": "Insights exemplo para teste de API"}
