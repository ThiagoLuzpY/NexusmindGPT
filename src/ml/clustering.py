"""
Módulo de clustering (agrupamento) do NexusMind – Motor de Inteligência Dinâmica
"""

import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

def perform_clustering(df: pd.DataFrame, n_clusters: int = 3) -> pd.DataFrame:
    """
    Executa o clustering nos dados numéricos usando K-Means.

    :param df: DataFrame de entrada.
    :param n_clusters: Número de clusters.
    :return: DataFrame com uma nova coluna 'cluster' indicando o grupo.
    """
    numeric_df = df.select_dtypes(include=["number"])

    if numeric_df.empty:
        print("⚠️ Nenhuma coluna numérica para clustering.")
        df["cluster"] = -1  # Atribui cluster -1 (não agrupado)
        return df

    # Padronizar os dados numéricos
    scaler = StandardScaler()
    scaled_data = scaler.fit_transform(numeric_df)

    # K-Means
    kmeans = KMeans(n_clusters=n_clusters, random_state=42)
    clusters = kmeans.fit_predict(scaled_data)

    # Adiciona a coluna de clusters ao DataFrame original
    df["cluster"] = clusters
    print("✅ Clustering concluído e coluna 'cluster' adicionada ao DataFrame.")
    return df

def get_cluster_centers(df: pd.DataFrame, n_clusters: int = 3) -> pd.DataFrame:
    """
    Retorna os centros dos clusters encontrados.

    :param df: DataFrame de entrada.
    :param n_clusters: Número de clusters.
    :return: DataFrame com os centros dos clusters.
    """
    numeric_df = df.select_dtypes(include=["number"])

    if numeric_df.empty:
        print("⚠️ Nenhuma coluna numérica para calcular centros de cluster.")
        return pd.DataFrame()

    scaler = StandardScaler()
    scaled_data = scaler.fit_transform(numeric_df)

    kmeans = KMeans(n_clusters=n_clusters, random_state=42)
    kmeans.fit(scaled_data)

    centers = scaler.inverse_transform(kmeans.cluster_centers_)
    centers_df = pd.DataFrame(centers, columns=numeric_df.columns)
    print("✅ Centros de clusters calculados.")
    return centers_df
