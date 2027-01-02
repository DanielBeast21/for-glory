from database.users import init_users_db
from database.weight import init_weight_db
from database.exercises import init_exercise_db, seed_exercises

def init_database() -> None:
    init_users_db()
    init_weight_db()
    init_exercise_db()
    seed_exercises()