"""
Módulo de persistência de resumos anteriores gerados pela IA 🤖
Tabela: respostas_anteriores
"""

import sqlite3
from src.config.settings import settings
from datetime import datetime


def criar_tabela_respostas():
    conn = sqlite3.connect(settings.db_path)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS respostas_anteriores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            id_cliente INTEGER NOT NULL,
            resumo TEXT NOT NULL,
            data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """)
    conn.commit()
    conn.close()


def salvar_resposta(id_cliente: int, resumo: str):
    conn = sqlite3.connect(settings.db_path)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO respostas_anteriores (id_cliente, resumo)
        VALUES (?, ?);
    """, (id_cliente, resumo))
    conn.commit()
    conn.close()


def buscar_resumos_por_cliente(id_cliente: int, limite: int = 5) -> list[str]:
    conn = sqlite3.connect(settings.db_path)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT resumo FROM respostas_anteriores
        WHERE id_cliente = ?
        ORDER BY data_criacao DESC
        LIMIT ?;
    """, (id_cliente, limite))
    rows = cursor.fetchall()
    conn.close()
    return [row[0] for row in rows]
