"""
Módulo de simulação de cenários do NexusMind 🔮
Permite testar hipóteses do tipo “E se…” com base nos dados históricos.
"""

import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.cluster import KMeans
from ai.generative_api import inferir_mapeamento_colunas


def simular_impacto_ticket(df: pd.DataFrame, incremento: float = 0.1):
    """
    Simula impacto no faturamento se o ticket médio aumentar X%.
    """
    mapeamento = inferir_mapeamento_colunas(
        df.columns.tolist(),
        ["ticket_medio", "quantidade"]
    )
    col_ticket = mapeamento.get("ticket_medio")
    col_quantidade = mapeamento.get("quantidade")

    if not col_ticket or not col_quantidade:
        return "⚠️ Dados insuficientes para simulação de ticket médio."

    df["ticket_simulado"] = df[col_ticket] * (1 + incremento)
    df["faturamento_simulado"] = df["ticket_simulado"] * df[col_quantidade]

    total_original = (df[col_ticket] * df[col_quantidade]).sum()
    total_simulado = df["faturamento_simulado"].sum()
    ganho = total_simulado - total_original

    return {
        "ticket_atual_medio": round(df[col_ticket].mean(), 2),
        "ticket_novo_medio": round(df["ticket_simulado"].mean(), 2),
        "ganho_estimado_total": round(ganho, 2),
        "percentual_estimado": round((ganho / total_original) * 100, 2)
    }


def simular_perda_clientes(df: pd.DataFrame, percentual_perda: float = 0.1):
    """
    Simula impacto da perda de X% de clientes.
    """
    mapeamento = inferir_mapeamento_colunas(
        df.columns.tolist(),
        ["_id_cliente", "valor_total"]
    )
    col_cliente = mapeamento.get("id_cliente")
    col_valor = mapeamento.get("valor_total")

    if not col_cliente or not col_valor:
        return "⚠️ Dados insuficientes para simulação de perda de clientes."

    clientes_unicos = df[col_cliente].dropna().unique()
    perda = int(len(clientes_unicos) * percentual_perda)
    clientes_afetados = set(clientes_unicos[:perda])

    df_perdido = df[df[col_cliente].isin(clientes_afetados)]
    impacto = df_perdido[col_valor].sum()

    return {
        "clientes_perdidos": perda,
        "impacto_estimado": round(impacto, 2),
        "percentual_clientes": percentual_perda * 100
    }


def segmentar_clientes(df: pd.DataFrame, n_clusters: int = 3):
    """
    Agrupa clientes com base em ticket médio e frequência de compra.
    """
    mapeamento = inferir_mapeamento_colunas(
        df.columns.tolist(),
        ["id_cliente", "ticket_medio"]
    )
    col_cliente = mapeamento.get("id_cliente")
    col_ticket = mapeamento.get("ticket_medio")

    if not col_cliente or not col_ticket:
        return "⚠️ Dados insuficientes para segmentação de clientes."

    agg = df.groupby(col_cliente).agg({
        col_ticket: "mean",
        col_cliente: "count"
    }).rename(columns={col_ticket: "ticket_medio", col_cliente: "frequencia"})

    modelo = KMeans(n_clusters=n_clusters, random_state=42)
    agg["cluster"] = modelo.fit_predict(agg)

    return agg.reset_index()
