import sqlite3

conn = sqlite3.connect("data/health_dashboard.db")
cursor = conn.cursor()

cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
""")

print(cursor.fetchall())

cursor.execute("SELECT * FROM muscle_groups")
print(cursor.fetchall())

conn.close()