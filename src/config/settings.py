"""
Carrega variáveis de ambiente do .env para o NexusMind 🧠
"""

from pydantic_settings import BaseSettings  # ✅ correto para Pydantic 2+
# pathlib importado anteriormente não está sendo usado — removido

class Settings(BaseSettings):
    # 🔐 Chaves e credenciais
    openai_api_key: str

    # 🗂️ Paths e diretórios
    db_path: str = "./data/data_lake.db"
    reports_dir: str = "./reports"

    # ⚙️ Configurações adicionais
    dashboard_port: int = 8501

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

# 📦 Instância global de configurações
settings = Settings()
