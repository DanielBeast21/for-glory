from database.connection import get_connection
from database.init_db import init_database

init_database()

with get_connection() as conn:
    cursor = conn.cursor()

    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
    """)

    print(cursor.fetchall())

    cursor.execute("SELECT * FROM muscle_groups")
    print(cursor.fetchall())