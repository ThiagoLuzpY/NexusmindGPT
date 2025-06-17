"""
Gerenciador de memória do NexusMind 🧠
Busca e resume interações anteriores por cliente para contexto inteligente.
"""

import sqlite3
from src.config.settings import settings

DB_PATH = settings.db_path


def buscar_resumos_anteriores(id_cliente: int, limite: int = 3) -> list[str]:
    """
    Recupera os últimos resumos salvos para o cliente, ordenados por data decrescente.
    """
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        cursor.execute("""
            SELECT resumo FROM respostas_anteriores
            WHERE id_cliente = ?
            ORDER BY data_criacao DESC
            LIMIT ?
        """, (id_cliente, limite))

        resultados = [row[0] for row in cursor.fetchall()]
        conn.close()
        return resultados

    except Exception as e:
        print(f"⚠️ Erro ao buscar resumos anteriores: {e}")
        return []


def resumir_historico(resumos: list[str]) -> str:
    """
    Condensa múltiplos resumos em uma string única para usar no prompt.
    """
    if not resumos:
        return "Nenhum histórico disponível ainda para este cliente."

    return "\n---\n".join(resumos)
