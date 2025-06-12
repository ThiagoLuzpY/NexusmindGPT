"""
Engine de gatilhos e alertas inteligentes do NexusMind 🎯

Detecta padrões específicos nos dados que merecem atenção executiva ou ação automatizada.
"""

import pandas as pd


def detectar_gatilhos(df: pd.DataFrame) -> list[dict]:
    """
    Varre o DataFrame em busca de gatilhos estratégicos.
    Retorna uma lista de alertas/dicas formatadas.
    """

    gatilhos = []

    # 🎯 Exemplo 1: Queda brusca de ticket médio
    if "ticket_medio" in df.columns:
        ticket_medio_series = df["ticket_medio"]
        if len(ticket_medio_series) >= 7:
            queda = ticket_medio_series.iloc[-1] < 0.9 * ticket_medio_series.iloc[-7]
            if queda:
                gatilhos.append({
                    "tipo": "risco",
                    "mensagem": "⚠️ Queda superior a 10% no ticket médio nos últimos 7 registros.",
                    "acao_sugerida": "Verificar promoções excessivas, mix de produtos e perfil dos clientes recentes."
                })

    # 🎯 Exemplo 2: Produto com alta concentração de vendas
    if "produto" in df.columns:
        produto_freq = df["produto"].value_counts(normalize=True)
        if not produto_freq.empty and produto_freq.iloc[0] > 0.5:
            gatilhos.append({
                "tipo": "alerta",
                "mensagem": "🔍 Mais de 50% das vendas estão concentradas em um único produto.",
                "acao_sugerida": "Avaliar dependência e diversificar mix de vendas."
            })

    # 🎯 Exemplo 3: Região com desempenho anômalo
    if "regiao" in df.columns and "vendas" in df.columns:
        media_vendas = df.groupby("regiao")["vendas"].mean()
        if (media_vendas.max() / (media_vendas.min() + 1e-5)) > 3:
            gatilhos.append({
                "tipo": "anomalia",
                "mensagem": "📊 Uma região está vendendo 3x mais que outra.",
                "acao_sugerida": "Investigar causas: canais, equipe, perfil local ou concorrência."
            })

    return gatilhos
