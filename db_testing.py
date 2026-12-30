from database.connection import get_connection
from database.users import init_users_db
from database.exercises import init_exercise_db

init_users_db()
init_exercise_db()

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