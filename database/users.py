import sqlite3

DB_FILE = "data/health_dashboard.db"

def init_users_db():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    # Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            display_name TEXT NOT NULL
        )
    ''')

    conn.commit()
    conn.close()