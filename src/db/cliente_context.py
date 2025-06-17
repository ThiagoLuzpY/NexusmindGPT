# src/db/cliente_context.py
"""
Módulo de acesso ao contexto personalizado de clientes para IA do NexusMind 🧠
"""

import sqlite3
from src.config.settings import settings


def buscar_contexto_cliente(id_cliente: int) -> dict:
    """
    Retorna um dicionário com os dados do cliente para compor o contexto do prompt da IA.

    :param id_cliente: ID do cliente na base
    :return: dict com nome_empresa, setor, objetivo, etc.
    """
    try:
        conn = sqlite3.connect(settings.db_path)
        cursor = conn.cursor()

        cursor.execute("""
            SELECT nome_empresa, setor, objetivo_negocio, perfil_dados,
                   historico_estrategico, preferencia_output, idioma_preferido
            FROM clientes
            WHERE id_cliente = ? AND ativo = 1
        """, (id_cliente,))

        row = cursor.fetchone()
        conn.close()

        if row:
            return {
                "nome_empresa": row[0],
                "setor": row[1],
                "objetivo_negocio": row[2],
                "perfil_dados": row[3],
                "historico_estrategico": row[4],
                "preferencia_output": row[5],
                "idioma_preferido": row[6],
            }
        else:
            return {
                "nome_empresa": "Empresa Genérica",
                "setor": "tecnologia",
                "objetivo_negocio": "obter insights estratégicos",
                "perfil_dados": "planilhas de vendas",
                "historico_estrategico": "sem histórico informado",
                "preferencia_output": "relatório executivo",
                "idioma_preferido": "pt-br",
            }

    except Exception as e:
        print(f"❌ Erro ao buscar contexto do cliente: {e}")
        return {}
