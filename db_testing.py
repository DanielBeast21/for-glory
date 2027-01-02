from database.connection import get_connection
from database.init_db import init_database
from database.exercises import load_exercise_seeds, seed_exercises

exercises = load_exercise_seeds()

print(type(exercises))
print(len(exercises))
print(exercises[0]["name"])
print(exercises[0]["muscles"]["secondary"])

init_database()

with get_connection() as conn:
    cursor = conn.cursor()

    cursor.execute("""
        SELECT exercise_id, exercise_key, name,
            default_min_reps, default_max_reps
        FROM exercises
    """)

    for row in cursor.fetchall():
        print(row)

    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
    """)

    print(cursor.fetchall())

    cursor.execute("SELECT * FROM muscle_groups")
    print(cursor.fetchall())

    cursor.execute("SELECT COUNT(*) FROM exercises")
    print(cursor.fetchone())

    cursor.execute("SELECT COUNT(*) FROM exercise_muscles")
    print(cursor.fetchone())

    cursor.execute("""
        SELECT sql
        FROM sqlite_master
        WHERE name = 'exercises'
        AND type = 'table'
    """)

    print(cursor.fetchone()[0])