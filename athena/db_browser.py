import sqlite3
import pandas as pd


DB_PATH = "data/company.db"


def get_tables():
    conn = sqlite3.connect(DB_PATH)

    tables = pd.read_sql_query(
        """
        SELECT name
        FROM sqlite_master
        WHERE type='table'
        """,
        conn
    )

    conn.close()

    return tables["name"].tolist()


def get_columns(table_name):
    conn = sqlite3.connect(DB_PATH)

    columns = pd.read_sql_query(
        f"PRAGMA table_info({table_name})",
        conn
    )

    conn.close()

    return columns


def preview_table(table_name):
    conn = sqlite3.connect(DB_PATH)

    data = pd.read_sql_query(
        f"SELECT * FROM {table_name} LIMIT 20",
        conn
    )

    conn.close()

    return data