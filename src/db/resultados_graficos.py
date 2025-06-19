import sqlite3
import json
from src.config.settings import settings

def salvar_resultados_graficos(id_cliente: int, data_analise: str, ranking_produtos: list, ticket_uf: list, vendas_mes: list, previsao_vendas: dict):
    try:
        conn = sqlite3.connect(settings.db_path)
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO resultados_graficos (id_cliente, data_analise, ranking_produtos, ticket_uf, vendas_mes, previsao_vendas)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            id_cliente,
            data_analise,
            json.dumps(ranking_produtos),
            json.dumps(ticket_uf),
            json.dumps(vendas_mes),
            json.dumps(previsao_vendas)
        ))

        conn.commit()
        conn.close()
        print("✅ Resultados dos gráficos salvos com sucesso.")
    except Exception as e:
        print(f"❌ Erro ao salvar resultados gráficos: {e}")


def buscar_resultados_graficos(id_cliente: int):
    try:
        conn = sqlite3.connect(settings.db_path)
        cursor = conn.cursor()

        cursor.execute("""
            SELECT ranking_produtos, ticket_uf, vendas_mes, previsao_vendas, data_analise
            FROM resultados_graficos
            WHERE cliente_id = ?
            ORDER BY atualizado_em DESC
            LIMIT 1
        """, (id_cliente,))

        row = cursor.fetchone()
        conn.close()

        if row:
            return {
                "ranking_produtos": json.loads(row[0]),
                "ticket_uf": json.loads(row[1]),
                "vendas_mes": json.loads(row[2]),
                "previsao_vendas": json.loads(row[3]),
                "data_analise": row[4]
            }
        return None
    except Exception as e:
        print(f"⚠️ Erro ao buscar resultados gráficos: {e}")
        return None
