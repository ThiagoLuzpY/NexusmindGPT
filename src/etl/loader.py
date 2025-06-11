import pandas as pd
from sqlalchemy import create_engine
from config.settings import settings

def persist_to_db(df: pd.DataFrame, table_name: str = "data_lake"):
    """
    Persiste qualquer DataFrame em uma tabela genérica no SQLite.

    :param df: DataFrame a ser salvo.
    :param table_name: Nome da tabela destino.
    """
    engine = create_engine(f"sqlite:///{settings.db_path}")
    try:
        df.to_sql(table_name, engine, if_exists="append", index=False)
        print("✅ Dados persistidos com sucesso!")
    except Exception as e:
        print(f"🔥 Erro ao persistir no banco: {e}")
        raise
    finally:
        engine.dispose()
