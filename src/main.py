# src/main.py
"""
Entry point principal do NexusMind – Motor de Inteligência Dinâmica
"""

import os
from dotenv import load_dotenv

# Carrega variáveis de ambiente (.env)
load_dotenv()

def main():
    print("🚀 NexusMind iniciado!")
    openai_key = os.getenv("OPENAI_API_KEY")
    if not openai_key:
        print("⚠️ AVISO: OPENAI_API_KEY não configurada!")
    else:
        print("🔑 OPENAI_API_KEY carregada!")
    print("✅ Setup inicial completo. Pronto para processar dados!")

if __name__ == "__main__":
    main()
