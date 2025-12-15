import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "sge.db"

def get_connection():
    return sqlite3.connect(DB_PATH)