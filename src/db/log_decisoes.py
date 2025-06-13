# src/db/log_decisoes.py
import sqlite3
from config.settings import settings

def registrar_decisao(cliente_id: int, insight_gerado: str, decisao_tomada: str):
    try:
        conn = sqlite3.connect(settings.db_path)
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO log_decisoes (cliente_id, insight_gerado, decisao_tomada)
            VALUES (?, ?, ?)
        """, (cliente_id, insight_gerado, decisao_tomada))
        conn.commit()
        conn.close()
        print("✅ Decisão registrada com sucesso.")
    except Exception as e:
        print(f"❌ Erro ao registrar decisão: {e}")
