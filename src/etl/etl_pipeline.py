"""
Pipeline ETL dinâmico do NexusMind 🧠
Responsável por orquestrar extração, transformação, carregamento,
insights e geração de relatórios inteligentes com IA.
"""

from pathlib import Path

from etl.extractor import extract_data
from etl.transformer import clean_data
from etl.loader import persist_to_db

from core.insights import generate_insights_summary
from core.report_generator import (
    export_to_excel,
    export_to_pdf,
    generate_text_summary
)

from ai.generative_api import generate_summary
from db.cliente_context import buscar_contexto_cliente  # 🔗 Integração com contexto
from agents.agent_loop import ciclo_agent_nexus          # 🧠 Integra agente IA

def run_etl_pipeline(file_path: str, id_cliente: int = 1):
    """
    Executa o pipeline ETL completo:
    1️⃣ Extração
    2️⃣ Transformação
    3️⃣ Persistência no banco
    4️⃣ Geração de insights
    5️⃣ Exportação de relatórios
    6️⃣ Sumário inteligente via IA generativa com contexto do cliente
    """
    file_path = Path(file_path)
    print(f"➡️ Iniciando extração de {file_path.name}...")

    # 1️⃣ Extração
    df = extract_data(file_path)
    print(f"✅ Dados extraídos: {df.shape[0]} linhas e {df.shape[1]} colunas.")

    # 2️⃣ Transformação
    df_cleaned = clean_data(df)
    print(f"✅ Dados transformados: {df_cleaned.shape[0]} linhas e {df_cleaned.shape[1]} colunas.")

    # 3️⃣ Carregamento no banco
    persist_to_db(df_cleaned)
    print("✅ Dados persistidos no banco com sucesso!")

    # 4️⃣ Geração de insights
    insights = generate_insights_summary(df_cleaned)
    print("🔎 Insights gerados:")
    print(insights)

    # 5️⃣ Geração de relatórios
    export_to_excel(df_cleaned, "reports/relatorio.xlsx")
    summary_text = generate_text_summary(insights)
    export_to_pdf(summary_text, "reports/relatorio.pdf")
    print("📊 Relatórios (Excel e PDF) gerados com sucesso!")

    # 6️⃣ IA generativa com raciocínio inteligente
    contexto_cliente = buscar_contexto_cliente(id_cliente)
    summary = ciclo_agent_nexus(insights, df_cleaned, contexto_cliente, id_cliente)

    print("🧠 Sumário gerado pelo agente inteligente:")
    print(summary)

    return insights
