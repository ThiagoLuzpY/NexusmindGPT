"""
Ciclo de raciocínio iterativo do agente NexusMind 🤖

Etapas: observar → pensar → agir → refletir → prever → alertar,
com base em contexto, memória e dados.
"""

from memory.memory_manager import buscar_resumos_anteriores
from ai.generative_api import generate_summary, inferir_mapeamento_colunas
from memory.respostas_anteriores import salvar_resposta
from triggers.trigger_engine import detectar_gatilhos
from simulation.simulator import simular_impacto_ticket, simular_perda_clientes
import time
import numpy as np


def formatar_resultado(d: dict) -> dict:
    return {k: float(v) if isinstance(v, (np.float64, np.float32)) else v for k, v in d.items()}


def ciclo_agent_nexus(insights: dict, df, contexto_cliente: dict, id_cliente: int):
    """
    Executa um ciclo de pensamento com base em histórico, dados atuais e objetivo do cliente.
    """

    print("🧠 Iniciando ciclo do agente inteligente...")

    # 1️⃣ Observar histórico
    historico = buscar_resumos_anteriores(id_cliente, limite=3)
    contexto_cliente["historico_resumos"] = historico

    # 2️⃣ Pensar: gerar resposta baseada no contexto
    table_preview = df.sample(min(len(df), 5), random_state=42).to_string(index=False)
    print("🤔 Analisando histórico + dados recentes...")
    resposta_gerada = generate_summary(insights, table_preview, contexto_cliente)

    # 3️⃣ Agir: mostrar resposta
    print("💬 Resposta gerada nesta iteração:")
    print("-" * 40)
    print(resposta_gerada)
    print("-" * 40)

    # 4️⃣ Refletir: salvar para uso futuro
    salvar_resposta(id_cliente, resposta_gerada)

    # 5️⃣ Detectar gatilhos acionáveis
    gatilhos = detectar_gatilhos(df)
    if gatilhos:
        print("🎯 Gatilhos detectados:")
        for g in gatilhos:
            print(f"{g['mensagem']} → {g['acao_sugerida']}")
    else:
        print("✅ Nenhum gatilho crítico identificado.")

    # 6️⃣ Simulações estratégicas com detecção dinâmica
    print("\n🔮 Simulações estratégicas:")

    mapeamento = inferir_mapeamento_colunas(
        df.columns.tolist(),
        ["ticket_medio", "quantidade", "cliente_id", "valor_total"]
    )

    # 🧮 Simular aumento de ticket médio
    if mapeamento.get("ticket_medio") and mapeamento.get("quantidade"):
        sim_ticket = simular_impacto_ticket(df)
        print("📈 E se o ticket médio aumentasse?")
        print(formatar_resultado(sim_ticket) if isinstance(sim_ticket, dict) else sim_ticket)
    else:
        print("⚠️ Simulação de ticket não executada – colunas não identificadas.")

    # 👥 Simular perda de clientes
    if mapeamento.get("cliente_id") and mapeamento.get("valor_total"):
        sim_perda = simular_perda_clientes(df)
        print("📉 E se perdêssemos 10% dos clientes?")
        print(formatar_resultado(sim_perda) if isinstance(sim_perda, dict) else sim_perda)
    else:
        print("⚠️ Simulação de perda de clientes não executada – colunas não identificadas.")

    return resposta_gerada
