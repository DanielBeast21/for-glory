from database.connection import get_connection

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
                CHECK (default_max_reps IS NULL OR default_max_reps > 0)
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