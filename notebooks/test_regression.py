import sys
from pathlib import Path
import pandas as pd
import chardet

# Ajusta o path
sys.path.append(str(Path(__file__).resolve().parent.parent / "src"))

from ml.regression import perform_regression

file_path = "C:/Users/thiago/Documents/CUSTOMERS.csv"

# Detecta encoding
with open(file_path, 'rb') as f:
    raw_data = f.read(10000)
result = chardet.detect(raw_data)
encoding = result['encoding'] or 'utf-8'

print(f"🔎 Encoding detectado: {encoding}")

# Usa engine Python e sep=None para auto-detectar delimitador
df = pd.read_csv(file_path, encoding=encoding, sep=None, engine="python")

# Preenche NaNs para evitar erro no scikit-learn
df = df.fillna(0)

print(f"✅ Arquivo carregado: {file_path}")
print(f"📊 Colunas disponíveis: {df.columns.tolist()}")

numeric_df = df.select_dtypes(include=["number"])

if numeric_df.shape[1] < 2:
    print("⚠️ Não há colunas numéricas suficientes para regressão.")
else:
    target_column = numeric_df.columns[0]
    print(f"🔍 Coluna escolhida como target dinâmico: {target_column}")

    results = perform_regression(df, target_column=target_column)
    print("📈 Resultados da regressão (dinâmico):")
    print(results)
