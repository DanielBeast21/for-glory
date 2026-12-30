import sqlite3
from pathlib import Path
from contextlib import contextmanager, closing
from collections.abc import Generator

BASE_DIR = Path(__file__).resolve().parent.parent
DB_FILE = BASE_DIR / "data" / "health_dashboard.db"
DB_FILE.parent.mkdir(parents=True, exist_ok=True)

@contextmanager
def get_connection() -> Generator[sqlite3.Connection, None, None]:
    with closing(sqlite3.connect(DB_FILE)) as conn:
        conn.execute("PRAGMA foreign_keys = ON")
    
        with conn:
            yield conn