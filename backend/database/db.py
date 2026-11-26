
import sqlite3
from pathlib import Path

DB_PATH = Path("data/demonslayer.db")
SCHEMA = Path(__file__).parent / "schema.sql"

def get_connection(path=DB_PATH):
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def init_db(path=DB_PATH):
    conn = get_connection(path)
    conn.executescript(SCHEMA.read_text())
    conn.commit()
    return conn
