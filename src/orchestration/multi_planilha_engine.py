"""
Engine de cruzamento automático de múltiplos DataFrames para o NexusMind 🔀

Detecta chaves comuns, realiza merge inteligente e prepara os dados para análise unificada.
"""

import pandas as pd
from typing import List, Tuple


def detectar_chaves_comuns(dataframes: List[pd.DataFrame]) -> List[str]:
    """
    Detecta colunas presentes em todos os DataFrames.
    """
    colunas_comuns = set(dataframes[0].columns)
    for df in dataframes[1:]:
        colunas_comuns &= set(df.columns)
    return list(colunas_comuns)


def cruzar_dataframes(dataframes: List[pd.DataFrame], chave: str = None) -> pd.DataFrame:
    """
    Realiza merge inteligente entre os DataFrames com base em uma chave comum.
    Se nenhuma chave viável for encontrada, concatena com tolerância.
    """
    if not dataframes or len(dataframes) < 2:
        raise ValueError("São necessários pelo menos dois DataFrames para cruzamento.")

    colunas_comuns = detectar_chaves_comuns(dataframes)

    # 🧠 Heurística para evitar colunas ruins como chave (ex: 'Tipo de Cliente')
    colunas_boas = [col for col in colunas_comuns if "cliente" in col.lower() or "cod" in col.lower() or "id" in col.lower()]

    chave_merge = chave or (colunas_boas[0] if colunas_boas else None)

    if not chave_merge:
        print("⚠️ Nenhuma chave confiável detectada. Usando concatenação vertical como fallback.")
        return pd.concat(dataframes, ignore_index=True)

    print(f"🔗 Chave de cruzamento detectada: {chave_merge}")

    try:
        resultado = dataframes[0]
        for df in dataframes[1:]:
            resultado = pd.merge(resultado, df, on=chave_merge, how="outer")
        return resultado

    except MemoryError as e:
        print("💥 Erro de memória durante merge! Executando fallback com concat.")
        return pd.concat(dataframes, ignore_index=True)



def carregar_multiplos_arquivos(caminhos: List[str]) -> List[pd.DataFrame]:
    """
    Lê múltiplos arquivos (CSV, XLSX ou JSON) e retorna uma lista de DataFrames.
    """
    dataframes = []
    for caminho in caminhos:
        if caminho.endswith(".csv"):
            df = pd.read_csv(caminho)
        elif caminho.endswith(".xlsx"):
            df = pd.read_excel(caminho)
        elif caminho.endswith(".json"):
            df = pd.read_json(caminho)
        else:
            raise ValueError(f"Formato não suportado: {caminho}")
        dataframes.append(df)
    return dataframes
