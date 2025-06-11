import sys
from pathlib import Path

# Adiciona o caminho da pasta src ao sys.path
sys.path.append(str(Path(__file__).resolve().parent.parent / "src"))

from etl.etl_pipeline import run_etl_pipeline

# 🔍 Arquivo de teste (CSV, XLSX, ou JSON)
file_path = "C:/Users/thiago/Downloads/Base Rio - Maio de 2025.xlsx"  # ou qualquer outro

if __name__ == "__main__":
    run_etl_pipeline(file_path)
