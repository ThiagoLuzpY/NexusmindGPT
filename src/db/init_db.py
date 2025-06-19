import sqlite3
from src.config.settings import settings

DB_PATH = settings.db_path

def inicializar_banco():
    conn = sqlite3.connect(settings.db_path)
    cursor = conn.cursor()

    # Criação da tabela clientes
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS clientes (
        id_cliente INTEGER PRIMARY KEY AUTOINCREMENT,
        nome_empresa TEXT NOT NULL,
        setor TEXT,
        objetivo_negocio TEXT,
        perfil_dados TEXT,
        historico_estrategico TEXT,
        preferencia_output TEXT,
        idioma_preferido TEXT DEFAULT 'pt-br',
        data_cadastro DATE DEFAULT CURRENT_DATE,
        ativo BOOLEAN DEFAULT 1
    );
    """)

    # Criação da tabela respostas_anteriores
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS respostas_anteriores (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        id_cliente INTEGER NOT NULL,
        resumo TEXT NOT NULL,
        data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """)

    # Criação da tabela log_decisoes
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS log_decisoes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        cliente_id INTEGER NOT NULL,
        insight_gerado TEXT NOT NULL,
        decisao_tomada TEXT NOT NULL,
        data_decisao DATE DEFAULT CURRENT_DATE,
        FOREIGN KEY(cliente_id) REFERENCES clientes(id_cliente)
    );
    """)

    # ✅ Criação da nova tabela resultados_graficos
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS resultados_graficos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        id_cliente INTEGER NOT NULL,
        ranking_produtos TEXT,
        ticket_uf TEXT,
        vendas_mes TEXT,
        previsao_vendas TEXT,
        data_analise TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """)

    conn.commit()
    conn.close()
    print("✅ Banco de dados inicializado com sucesso.")


if __name__ == "__main__":
    inicializar_banco()
