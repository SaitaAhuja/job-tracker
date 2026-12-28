import sqlite3


class JobTracker:
    def __init__(self, db_file="jobs.db"):
        self.connection = sqlite3.connect(db_file)
        self.connection.execute("""
            CREATE TABLE IF NOT EXISTS jobs (
                id INTEGER PRIMARY KEY,
                company TEXT NOT NULL,
                role TEXT NOT NULL
            )
        """)
        self.connection.commit()


tracker = JobTracker()
print("Database ready")