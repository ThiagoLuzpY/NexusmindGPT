"""
Executa análise em lote de múltiplas planilhas para um mesmo cliente 💼
Permite o cruzamento e raciocínio entre datasets via orquestração.
"""

import os
from pathlib import Path
from dotenv import load_dotenv
import sys

# Adiciona a pasta src ao sys.path
sys.path.append(str(Path(__file__).resolve().parent))

from orchestration.multi_planilha_engine import cruzar_dataframes
from agents.agent_loop import ciclo_agent_nexus
from db.cliente_context import buscar_contexto_cliente
from db.log_decisoes import registrar_decisao  # ✅ Logging de decisões
from core.insights import generate_insights_summary
from etl.extractor import extract_data
from etl.transformer import clean_data
from memory.cache import cache  # ✅ Importa o cache global

# 🔐 Carrega variáveis de ambiente
load_dotenv()

from datetime import datetime
momento_analise = datetime.now().strftime("%d/%m/%Y %H:%M")

def run_batch(file_paths: list[str], id_cliente: int = 1, pergunta_usuario: str = ""):
    print("📂 Iniciando análise em lote...")

    # Validação inicial
    if not file_paths:
        print("⚠️ Nenhum arquivo fornecido.")
        return

    # 🔍 Busca o contexto do cliente
    contexto_cliente = buscar_contexto_cliente(id_cliente)

    # 🧠 Etapa 1 – Carregar e limpar os dados
    dfs = []
    for file_path in file_paths:
        path_obj = Path(file_path)
        print(f"📥 Processando: {path_obj.name}")
        df = extract_data(path_obj)
        df_cleaned = clean_data(df)
        dfs.append(df_cleaned)

    # 🔁 Etapa 2 – Cruzamento e integração entre arquivos
    df_integrado = cruzar_dataframes(dfs)
    print(f"🔗 Dados integrados: {df_integrado.shape[0]} linhas x {df_integrado.shape[1]} colunas")

    # 📊 Etapa 3 – Geração de insights
    insights = generate_insights_summary(df_integrado)

    # 📋 Etapa 4 – Geração de preview da tabela para o prompt
    table_preview = df_integrado.head(10).to_markdown(index=False)

    # 🧠 Etapa 5 – Ciclo de raciocínio inteligente com IA generativa
    resposta_final = ciclo_agent_nexus(
        insights,
        df_integrado,
        table_preview,
        contexto_cliente,
        id_cliente,
        pergunta_usuario
    )

    # 🗃️ Etapa 6 – Registro automático na base de decisões
    registrar_decisao(id_cliente, str(insights), resposta_final)

    # 💾 Etapa 7 – Salva os dados no cache para perguntas futuras
    cache[id_cliente] = {
        "df_integrado": df_integrado,
        "insights": insights,
        "table_preview": table_preview,
        "contexto_cliente": contexto_cliente,
        "data_analise": momento_analise
    }

    print("✅ Análise em lote concluída.")
    return resposta_final


if __name__ == "__main__":
    # 🔍 Lista de arquivos para análise em lote (exemplo local)
    arquivos = [
        "C:/Users/thiago/Downloads/Base Marco 2025 completo.xlsx",
        "C:/Users/thiago/Downloads/Base Abril 2025 completo.xlsx",
        "C:/Users/thiago/Downloads/Base Maio 2025 completo.xlsx",
        "C:/Users/thiago/Downloads/Base Junho 2025 parcial.xlsx"
    ]

    run_batch(arquivos, id_cliente=1)
