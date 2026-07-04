import sqlite3
import pandas as pd

from config import DB_PATH


def initialize_database():
    """
    Cria o banco de dados e suas tabelas.
    """

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS concursos (

        concurso INTEGER PRIMARY KEY,

        data_sorteio TEXT,

        d1 INTEGER,
        d2 INTEGER,
        d3 INTEGER,
        d4 INTEGER,
        d5 INTEGER,
        d6 INTEGER,
        d7 INTEGER,
        d8 INTEGER,
        d9 INTEGER,
        d10 INTEGER,
        d11 INTEGER,
        d12 INTEGER,
        d13 INTEGER,
        d14 INTEGER,
        d15 INTEGER

    )
    """)

    conn.commit()
    conn.close()


def save_concursos(df: pd.DataFrame):
    """
    Salva os concursos no banco.
    """

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    for _, row in df.iterrows():

        cursor.execute("""
            INSERT OR REPLACE INTO concursos
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        """, (

            int(row["Concurso"]),
            str(row["Data Sorteio"]),

            int(row["Bola1"]),
            int(row["Bola2"]),
            int(row["Bola3"]),
            int(row["Bola4"]),
            int(row["Bola5"]),
            int(row["Bola6"]),
            int(row["Bola7"]),
            int(row["Bola8"]),
            int(row["Bola9"]),
            int(row["Bola10"]),
            int(row["Bola11"]),
            int(row["Bola12"]),
            int(row["Bola13"]),
            int(row["Bola14"]),
            int(row["Bola15"]),

        ))

    conn.commit()
    conn.close()


def count_concursos():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM concursos")

    total = cursor.fetchone()[0]

    conn.close()

    return total