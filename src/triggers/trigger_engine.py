"""
Engine de gatilhos e alertas inteligentes do NexusMind 🎯
Detecta padrões específicos nos dados que merecem atenção executiva ou ação automatizada.
"""

import pandas as pd
from automations.automation_scripts import enviar_alerta_slack


def detectar_gatilhos(df: pd.DataFrame) -> list[dict]:
    gatilhos = []

    # 🔴 GATILHOS DE FATURAMENTO
    if "Total Vendas" in df.columns:
        vendas_recentes = df["Total Vendas"].iloc[-1]
        vendas_media = df["Total Vendas"].mean()

        if vendas_recentes < 0.95 * vendas_media:
            gatilhos.append({
                "tipo": "faturamento_baixo",
                "mensagem": "⚠️ Faturamento mensal abaixo da média histórica em mais de 5%.",
                "acao_sugerida": "Revisar estratégia comercial urgente.",
                "urgencia": "alta",
                "responsavel": "diretor_comercial",
                "canal_alerta": "email"
            })

    # 🔵 GATILHOS DE TICKET MÉDIO
    if "ticket_medio" in df.columns:
        tm_recente = df["ticket_medio"].iloc[-1]
        tm_media = df["ticket_medio"].mean()

        if tm_recente < 0.90 * tm_media:
            gatilhos.append({
                "tipo": "ticket_medio_baixo",
                "mensagem": "📉 Ticket médio recente abaixo de 90% da média histórica.",
                "acao_sugerida": "Investigar desconto excessivo ou mix de vendas recente.",
                "urgencia": "media",
                "responsavel": "coordenador_regional",
                "canal_alerta": "slack"
            })

    # 🟢 CLIENTES ESTRATÉGICOS SILENCIOSOS
    if "cliente" in df.columns and "DATA FATURAMENTO" in df.columns:
        ultima_compra = df.groupby("cliente")["DATA FATURAMENTO"].max()
        clientes_silenciosos = ultima_compra[ultima_compra < pd.Timestamp.now() - pd.Timedelta(days=60)]

        if not clientes_silenciosos.empty:
            gatilhos.append({
                "tipo": "cliente_silencioso",
                "mensagem": f"🔍 {len(clientes_silenciosos)} clientes estratégicos sem compras há mais de 60 dias.",
                "acao_sugerida": "Ação imediata para reconquistar clientes críticos.",
                "urgencia": "alta",
                "responsavel": "representante_responsavel",
                "canal_alerta": "push_app"
            })

    # 🟡 GATILHOS REGIONAIS
    if "regiao" in df.columns and "Total Vendas" in df.columns:
        vendas_por_regiao = df.groupby("regiao")["Total Vendas"].sum()
        regiao_baixa = vendas_por_regiao[vendas_por_regiao < vendas_por_regiao.mean() * 0.8]

        if not regiao_baixa.empty:
            gatilhos.append({
                "tipo": "queda_regional",
                "mensagem": f"⚠️ Regiões com vendas muito abaixo da média: {regiao_baixa.index.tolist()}",
                "acao_sugerida": "Investigar estratégias locais e equipes comerciais.",
                "urgencia": "media",
                "responsavel": "gerente_regional",
                "canal_alerta": "slack"
            })

    # 🟠 PRODUTOS ESTRATÉGICOS COM BAIXA PERFORMANCE
    if "produto" in df.columns and "Total Vendas" in df.columns:
        vendas_produto = df.groupby("produto")["Total Vendas"].mean()
        produtos_criticos = vendas_produto[vendas_produto < vendas_produto.mean() * 0.7]

        if not produtos_criticos.empty:
            gatilhos.append({
                "tipo": "produto_baixa_venda",
                "mensagem": f"⚠️ Produtos estratégicos com vendas baixas: {produtos_criticos.index.tolist()}",
                "acao_sugerida": "Ajustar estratégia comercial e promocional imediatamente.",
                "urgencia": "alta",
                "responsavel": "gerente_produto",
                "canal_alerta": "email"
            })

    # 🟣 CAMPANHAS COMERCIAIS INEFICIENTES
    if "campanha" in df.columns and "ROI" in df.columns:
        campanhas_negativas = df[df["ROI"] < 0]["campanha"].unique()

        if len(campanhas_negativas) > 0:
            gatilhos.append({
                "tipo": "campanha_roi_negativo",
                "mensagem": f"📢 Campanhas com ROI negativo detectadas: {campanhas_negativas.tolist()}",
                "acao_sugerida": "Revisar ou suspender campanhas imediatamente.",
                "urgencia": "media",
                "responsavel": "analista_marketing",
                "canal_alerta": "email"
            })

    # ⚫ REPRESENTANTES COM ALTA VISITAÇÃO E BAIXA VENDA
    if {"representante", "visitas", "Total Vendas"}.issubset(df.columns):
        conversao = df.groupby("representante").apply(lambda x: x["Total Vendas"].sum() / x["visitas"].sum())
        baixa_conversao = conversao[conversao < conversao.mean() * 0.8]

        if not baixa_conversao.empty:
            gatilhos.append({
                "tipo": "baixa_conversao_representante",
                "mensagem": f"👥 Representantes com baixa conversão: {baixa_conversao.index.tolist()}",
                "acao_sugerida": "Ações corretivas e treinamentos recomendados.",
                "urgencia": "media",
                "responsavel": "supervisor_vendas",
                "canal_alerta": "push_app"
            })

    # 🌐 RISCOS MACROECONÔMICOS
    if "margem_bruta" in df.columns:
        margem_atual = df["margem_bruta"].iloc[-1]
        margem_media = df["margem_bruta"].mean()

        if margem_atual < 0.95 * margem_media:
            gatilhos.append({
                "tipo": "risco_margem_bruta",
                "mensagem": "🌍 Risco macroeconômico afetando margem bruta atual.",
                "acao_sugerida": "Revisar custos, precificação e câmbio imediatamente.",
                "urgencia": "alta",
                "responsavel": "diretoria_financeira",
                "canal_alerta": "email"
            })

    # 🚩 INTEGRIDADE DOS DADOS
    if df.isnull().mean().max() > 0.1:
        gatilhos.append({
            "tipo": "integridade_dados",
            "mensagem": "⚠️ Dados com mais de 10% de valores faltantes identificados.",
            "acao_sugerida": "Checar integridade e coleta dos dados urgentemente.",
            "urgencia": "alta",
            "responsavel": "ti_dados",
            "canal_alerta": "slack"
        })

    return gatilhos


# Automação direta com n8n/Slack/Flutter App
def checar_gatilhos(dados):
    if dados.get('r2_score', 1) < 0.5:
        enviar_alerta_slack(
            mensagem="🚨 Alerta Automático: Modelo de regressão com baixa performance (R²<0.5).",
            webhook_url="https://hooks.slack.com/services/SEU-WEBHOOK"
        )

    if 'mse' in dados and dados['mse'] > 10000:
        enviar_alerta_slack(
            mensagem="🚨 Alerta Automático: Erro quadrático médio (MSE) elevado detectado!",
            webhook_url="https://hooks.slack.com/services/SEU-WEBHOOK"
        )
