from database.connection import get_connection
from pathlib import Path
import json

def init_exercise_db():
    with get_connection() as conn:
        cursor = conn.cursor()

        # Muscle Groups table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS muscle_groups (
                muscle_group_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL UNIQUE
            )
        ''')

        # Exercises table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS exercises (
                exercise_id INTEGER PRIMARY KEY,
                exercise_key TEXT UNIQUE,
                owner_user_id INTEGER,
                name TEXT NOT NULL,
                description TEXT,
                equipment TEXT,
                default_min_reps INTEGER,
                default_max_reps INTEGER,
                is_archived INTEGER NOT NULL DEFAULT 0
                    CHECK (is_archived IN (0, 1)),

                FOREIGN KEY (owner_user_id)
                    REFERENCES users(user_id),

                CHECK (
                    default_min_reps IS NULL
                    OR default_max_reps IS NULL
                    OR default_min_reps <= default_max_reps
                ),

                CHECK (default_min_reps IS NULL OR default_min_reps > 0),
                CHECK (default_max_reps IS NULL OR default_max_reps > 0),

                CHECK (
                    (owner_user_id IS NULL AND exercise_key IS NOT NULL) OR (owner_user_id IS NOT NULL AND exercise_key IS NULL)
                    ) 
            )
        ''')

        # Excercise-Muscle Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS exercise_muscles (
                exercise_id INTEGER NOT NULL,
                muscle_group_id INTEGER NOT NULL,
                muscle_role TEXT NOT NULL
                    CHECK (muscle_role IN ('primary', 'secondary')),

                PRIMARY KEY (exercise_id, muscle_group_id),

                FOREIGN KEY (exercise_id)
                    REFERENCES exercises(exercise_id),

                FOREIGN KEY (muscle_group_id)
                    REFERENCES muscle_groups(muscle_group_id)
            )
        ''')

        conn.execute('''
            INSERT OR IGNORE INTO muscle_groups (name)
            VALUES 
                ('Chest'),
                ('Shoulders'),
                ('Back'),
                ('Biceps'),
                ('Triceps'),
                ('Forearms'),
                ('Quads'),
                ('Hamstrings'),
                ('Glutes'),
                ('Calves'),
                ('Abs')
        ''')

def load_exercise_seeds() -> list[dict]:
    filepath = Path(__file__).resolve().parent.parent / "seeds" / "exercises.json"
    with filepath.open("r", encoding="utf-8") as file:
        return json.load(file)

def seed_exercises() -> None:
    content = load_exercise_seeds()
    with get_connection() as conn:
        cursor = conn.cursor()

        for exercise in content:
            cursor.execute('''
                INSERT INTO exercises (exercise_key, name, description, equipment, default_min_reps, default_max_reps)
                VALUES (:exercise_key, :name, :description, :equipment, :default_min_reps, :default_max_reps)
                ON CONFLICT(exercise_key) DO UPDATE SET
                    name = excluded.name,
                    description = excluded.description,
                    equipment = excluded.equipment,
                    default_min_reps = excluded.default_min_reps,
                    default_max_reps = excluded.default_max_reps
                ''', exercise)