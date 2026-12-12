# Functions for connecting to Renpho and returning health data
# Also DB initialization/connection

from renpho import RenphoClient
import os
import sqlite3
import pandas as pd

# Database stuff
DB_FILE = "data/health_dashboard.db"

def init_weight_db():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS weight_logs (
            date TEXT PRIMARY KEY,
            weight REAL,
            bodyfat REAL,
            muscle REAL
        )
    ''')
    conn.commit()
    conn.close()

def load_weight_data():
    """Reads the SQLite database"""
    conn = sqlite3.connect(DB_FILE)
    df = pd.read_sql_query("SELECT * FROM weight_logs ORDER BY date ASC", conn)
    conn.close()
    return df

# Renpho connection
def sync_renpho_to_db():
    init_weight_db()
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    cursor.execute("SELECT date FROM weight_logs")
    existing_dates = {row[0] for row in cursor.fetchall()}

    # connect to renpho health api
    renpho_email = os.getenv("RENPHO_EMAIL")
    renpho_pass = os.getenv("RENPHO_PASSWORD")
    client_renpho = RenphoClient(renpho_email, renpho_pass)
    client_renpho.login()
    measurements = client_renpho.get_all_measurements()

    new_entries = 0

    for entry in reversed(measurements):
        date_str = entry["localCreatedAt"].split()[0]
        weight = entry["weight"] * 2.20462
        bodyfat = entry.get("bodyfat", 0)
        muscle = entry.get("muscle", 0)

        if date_str not in existing_dates:
            cursor.execute(
                "INSERT INTO weight_logs (date, weight, bodyfat, muscle) VALUES (?, ?, ?, ?)",
                (date_str, weight, bodyfat, muscle)
            )
            existing_dates.add(date_str)
            new_entries += 1

    conn.commit()
    conn.close()

    return new_entries