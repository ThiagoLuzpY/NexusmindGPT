"""
Módulo de matching dinâmico de schemas do NexusMind
"""

import pandas as pd
from typing import List, Dict
from fuzzywuzzy import fuzz

def suggest_column_mapping(
    dfs: List[pd.DataFrame],
    target_columns: List[str],
    threshold: int = 80
) -> Dict[str, str]:
    """
    Gera sugestões de mapeamento para unificar colunas com nomes parecidos.

    :param dfs: Lista de DataFrames de entrada.
    :param target_columns: Lista de nomes-padrão (ex.: ["uf", "vendedor"]).
    :param threshold: Limite mínimo de similaridade para considerar match.
    :return: Dicionário de mapeamento {coluna_original: coluna_padrao}.
    """
    mapping = {}
    all_columns = set()

    for df in dfs:
        all_columns.update(df.columns)

    for col in all_columns:
        best_match = None
        best_score = 0

        for target in target_columns:
            score = fuzz.ratio(col.lower(), target.lower())
            if score > best_score:
                best_match = target
                best_score = score

        if best_score >= threshold:
            mapping[col] = best_match
            print(f"🔁 Mapeamento sugerido: '{col}' ➜ '{best_match}' (score: {best_score})")

    return mapping

def apply_column_mapping(df: pd.DataFrame, mapping: Dict[str, str]) -> pd.DataFrame:
    """
    Aplica o mapeamento de colunas sugerido ao DataFrame.

    :param df: DataFrame de entrada.
    :param mapping: Mapeamento gerado.
    :return: DataFrame com colunas renomeadas.
    """
    df = df.rename(columns=mapping)
    return df
