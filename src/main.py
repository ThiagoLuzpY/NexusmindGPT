"""
Entry point principal do NexusMind – Motor de Inteligência Dinâmica 🧠
"""

import os
from dotenv import load_dotenv
from src.db.init_db import inicializar_banco        # 🔧 Cria estrutura do banco
from src.memory.respostas_anteriores import criar_tabela_respostas  # 🧠 Memória da IA

# Carrega variáveis de ambiente (.env)
load_dotenv()

def main():
    print("🚀 NexusMind iniciado!")

    # Verifica e carrega chave da API
    openai_key = os.getenv("OPENAI_API_KEY")
    if not openai_key:
        print("⚠️ AVISO: OPENAI_API_KEY não configurada!")
    else:
        print("🔑 OPENAI_API_KEY carregada!")

    # 🔧 Inicializa banco de dados e tabelas estruturais
    inicializar_banco()              # clientes
    criar_tabela_respostas()        # respostas_anteriores

    print("✅ Setup inicial completo. Pronto para processar dados!")

if __name__ == "__main__":
    main()
