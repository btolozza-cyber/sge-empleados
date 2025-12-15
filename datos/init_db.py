import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "sge.db"
SCHEMA_PATH = Path(__file__).parent / "schema.sql"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
        conn.executescript(f.read())
    conn.commit()
    conn.close()
    print("DB creada correctamente.")

if __name__ == "__main__":
    init_db()