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
from db.log_decisoes import registrar_decisao


def formatar_resultado(d: dict) -> dict:
    return {k: float(v) if isinstance(v, (np.float64, np.float32)) else v for k, v in d.items()}


def ciclo_agent_nexus(insights, df, table_preview, contexto_cliente, id_cliente, pergunta_usuario=""):
    """
    Executa um ciclo de pensamento com base em histórico, dados atuais e objetivo do cliente.
    """

    print("🧠 Iniciando ciclo do agente inteligente...")

    # 1️⃣ Observar histórico
    historico = buscar_resumos_anteriores(id_cliente, limite=3)
    contexto_cliente["historico_resumos"] = historico

    # 2️⃣ Pensar: gerar resposta baseada no contexto
    print("🤔 Analisando histórico + dados recentes...")
    resposta_gerada = generate_summary(insights, table_preview, contexto_cliente, pergunta_usuario)

    # 3️⃣ Agir: mostrar resposta
    print("💬 Resposta gerada nesta iteração:")
    print("-" * 40)
    print(resposta_gerada)
    print("-" * 40)

    # 4️⃣ Refletir: salvar para uso futuro
    salvar_resposta(id_cliente, resposta_gerada)

    # 5️⃣ Detectar gatilhos acionáveis
    gatilhos = detectar_gatilhos(df)  # ✅ correto
    if gatilhos:
        print("🎯 Gatilhos detectados:")
        for g in gatilhos:
            print(f"{g['mensagem']} → {g['acao_sugerida']}")
    else:
        print("✅ Nenhum gatilho crítico identificado.")

    # 6️⃣ Simulações estratégicas com detecção dinâmica (não utilizável diretamente com preview markdown)
    print("\n🔮 Simulações estratégicas:")
    print("⚠️ Simulações desativadas no modo resumo (table_preview)")

    # 7️⃣ Registro automático na tabela de decisões
    insight_gerado = resposta_gerada
    decisao_tomada = "Cliente confirmou leitura dos insights. Aguardando ação específica."  # Customize futuramente

    registrar_decisao(id_cliente, insight_gerado, decisao_tomada)

    return resposta_gerada
