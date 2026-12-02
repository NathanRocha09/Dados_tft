"""Load: grava a tabela no banco (SQLite por padrão)."""

import logging

import pandas as pd
from sqlalchemy import create_engine

logger = logging.getLogger(__name__)

TABLE = "league_entries"


def save_to_db(df: pd.DataFrame, database_url: str, table: str = TABLE) -> int:
    """Acrescenta as linhas na tabela (cria se não existir).

    Cada execução vira um novo "snapshot" (coluna extracted_at), então o histórico é mantido.
    """
    if df.empty:
        logger.warning("Nada para gravar: tabela vazia")
        return 0

    engine = create_engine(database_url)
    with engine.begin() as conn:  # transação: grava tudo ou nada
        df.to_sql(table, conn, if_exists="append", index=False)
    logger.info("%d linhas gravadas em %s", len(df), table)
    return len(df)
