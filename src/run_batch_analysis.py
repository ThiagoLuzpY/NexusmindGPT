"""
Executa análise em lote de múltiplas planilhas para um mesmo cliente 💼
Permite o cruzamento e raciocínio entre datasets via orquestração.
"""

import os
from pathlib import Path
from dotenv import load_dotenv
import sys
from datetime import datetime
import pandas as pd
from sklearn.linear_model import LinearRegression

# Adiciona a pasta src ao sys.path
sys.path.append(str(Path(__file__).resolve().parent))

from src.orchestration.multi_planilha_engine import cruzar_dataframes
from src.agents.agent_loop import ciclo_agent_nexus
from src.db.cliente_context import buscar_contexto_cliente
from src.db.log_decisoes import registrar_decisao
from src.core.insights import generate_insights_summary
from src.etl.extractor import extract_data
from src.etl.transformer import clean_data
from src.memory.cache import cache
from src.ai.generative_api import inferir_mapeamento_colunas
from src.db.resultados_graficos import salvar_resultados_graficos
from triggers.trigger_engine import detectar_gatilhos

# 🔐 Carrega variáveis de ambiente
load_dotenv()

# Marca de tempo da análise
momento_analise = datetime.now().strftime("%d/%m/%Y %H:%M")


def run_batch(file_paths: list[str], id_cliente: int = 1, pergunta_usuario: str = ""):
    print("📂 Iniciando análise em lote...")

    if not file_paths:
        print("⚠️ Nenhum arquivo fornecido.")
        return

    contexto_cliente = buscar_contexto_cliente(id_cliente)

    dfs = []
    for file_path in file_paths:
        path_obj = Path(file_path)
        print(f"📥 Processando: {path_obj.name}")
        df = extract_data(path_obj)
        df_cleaned = clean_data(df)
        dfs.append(df_cleaned)

    df_integrado = cruzar_dataframes(dfs)
    print(f"🔗 Dados integrados: {df_integrado.shape[0]} linhas x {df_integrado.shape[1]} colunas")

    insights = generate_insights_summary(df_integrado)
    table_preview = df_integrado.head(10).to_markdown(index=False)

    resposta_final = ciclo_agent_nexus(
        insights,
        df_integrado,
        table_preview,
        contexto_cliente,
        id_cliente,
        pergunta_usuario
    )
    gatilhos_detectados = detectar_gatilhos(df_integrado)

    registrar_decisao(id_cliente, str(insights), resposta_final)

    # ➕ Geração de dados para gráficos
    df_valid = df_integrado.copy()
    mapeamento = inferir_mapeamento_colunas(df_integrado.columns.tolist(), ["produto"])
    col_produto = mapeamento.get("produto")

    if col_produto and col_produto in df_integrado.columns:
        df_valid = df_integrado[~df_integrado[col_produto].str.lower().str.startswith("serviço")]
        ranking_produtos = (
            df_valid.groupby(col_produto)["Total Vendas"]
            .sum()
            .sort_values(ascending=False)
            .head(5)
            .reset_index()
            .rename(columns={"Total Vendas": "vendas"})
            .to_dict(orient="records")
        )
    else:
        print("⚠️ Coluna de produto não encontrada. Ranking de produtos indisponível.")
        ranking_produtos = []

    # 🎯 Ticket médio por UF (detecta coluna via IA)
    try:
        mapeamento_ticket = inferir_mapeamento_colunas(df_integrado.columns.tolist(), ["UF", "ticket_medio"])
        col_uf = mapeamento_ticket.get("UF")
        col_ticket = mapeamento_ticket.get("ticket_medio")

        if col_uf and col_ticket and col_uf in df_integrado.columns and col_ticket in df_integrado.columns:
            ticket_uf = (
                df_integrado.groupby(col_uf)[col_ticket]
                .mean()
                .round(2)
                .reset_index()
                .rename(columns={col_ticket: "ticket_medio"})
                .to_dict(orient="records")
            )
        else:
            print("⚠️ Não foi possível gerar ticket médio por UF.")
            ticket_uf = []
    except Exception as e:
        print(f"⚠️ Erro ao gerar ticket_uf: {e}")
        ticket_uf = []

    # 📈 Vendas por mês (linha temporal)
    try:
        df_integrado["DATA FATURAMENTO"] = pd.to_datetime(df_integrado["DATA FATURAMENTO"], errors="coerce")
        df_integrado["mes"] = df_integrado["DATA FATURAMENTO"].dt.strftime("%b/%y")
        vendas_linha = (
            df_integrado.groupby("mes")["Total Vendas"]
            .sum()
            .reset_index()
            .rename(columns={"Total Vendas": "vendas"})
            .to_dict(orient="records")
        )
    except Exception as e:
        print(f"⚠️ Erro ao gerar vendas_linha: {e}")
        vendas_linha = []

    # 🔮 Previsão de vendas
    try:
        df_integrado["ano"] = df_integrado["DATA FATURAMENTO"].dt.year
        df_integrado["m_num"] = df_integrado["DATA FATURAMENTO"].dt.month
        agrupado = df_integrado.groupby(["ano", "m_num"])["Total Vendas"].sum().reset_index()

        if len(agrupado) >= 2:
            agrupado = agrupado.sort_values(["ano", "m_num"])
            agrupado["idx"] = range(len(agrupado))
            modelo = LinearRegression()
            modelo.fit(agrupado[["idx"]], agrupado["Total Vendas"])
            proximo_idx = agrupado["idx"].max() + 1
            previsao_valor = modelo.predict([[proximo_idx]])[0]
            previsao_vendas = {
                "mes_previsto": datetime.now().strftime("%B"),
                "vendas_estimadas": round(previsao_valor, 2)
            }
        else:
            previsao_vendas = {"erro": "Dados insuficientes para previsão."}
    except Exception as e:
        print(f"⚠️ Erro ao gerar previsao_vendas: {e}")
        previsao_vendas = {}

    # 💾 Salva no cache
    cache[id_cliente] = {
        "df_integrado": df_integrado,
        "insights": insights,
        "table_preview": table_preview,
        "contexto_cliente": contexto_cliente,
        "data_analise": momento_analise,
        "ranking_produtos": ranking_produtos,
        "ticket_uf": ticket_uf,
        "vendas_mes": vendas_linha,
        "previsao_vendas": previsao_vendas
    }

    # 💾 Salva no banco de forma persistente
    salvar_resultados_graficos(
        id_cliente=id_cliente,
        data_analise=momento_analise,
        ranking_produtos=ranking_produtos,
        ticket_uf=ticket_uf,
        vendas_mes=vendas_linha,
        previsao_vendas=previsao_vendas
    )

    print("✅ Análise em lote concluída.")
    return resposta_final, gatilhos_detectados


if __name__ == "__main__":
    arquivos = [
        "C:/Users/thiago/Downloads/Base Marco 2025 completo.xlsx",
        "C:/Users/thiago/Downloads/Base Abril 2025 completo.xlsx",
        "C:/Users/thiago/Downloads/Base Maio 2025 completo.xlsx",
        "C:/Users/thiago/Downloads/Base Junho 2025 parcial.xlsx"
    ]

    run_batch(arquivos, id_cliente=1)


print("\n🔎 Conteúdo final do cache:")
for k, v in cache.items():
    print(f"Cliente {k} → {list(v.keys())}")