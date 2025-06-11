"""
Módulo de regressão linear do NexusMind – Motor de Inteligência Dinâmica
"""

import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_squared_error

def perform_regression(df: pd.DataFrame, target_column: str) -> dict:
    """
    Executa regressão linear para prever a coluna alvo.

    :param df: DataFrame de entrada.
    :param target_column: Nome da coluna que será o target.
    :return: Dicionário com métricas e coeficientes.
    """
    numeric_df = df.select_dtypes(include=["number"])

    if target_column not in numeric_df.columns:
        raise ValueError(f"❌ A coluna alvo '{target_column}' não está disponível ou não é numérica.")

    # Features e target
    X = numeric_df.drop(columns=[target_column])
    y = numeric_df[target_column]

    if X.empty:
        raise ValueError("❌ Nenhuma coluna numérica disponível para usar como feature.")

    # Treino e teste (80% / 20%)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Modelo de regressão linear
    model = LinearRegression()
    model.fit(X_train, y_train)

    # Predição e métricas
    y_pred = model.predict(X_test)
    r2 = r2_score(y_test, y_pred)
    mse = mean_squared_error(y_test, y_pred)

    print("✅ Regressão concluída.")
    return {
        "r2_score": r2,
        "mse": mse,
        "coefficients": dict(zip(X.columns, model.coef_)),
        "intercept": model.intercept_
    }
