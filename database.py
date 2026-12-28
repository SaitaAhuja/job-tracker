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


    def add(self, company, role):
        self.connection.execute(
            "INSERT INTO jobs (company, role) VALUES (?, ?)",
            (company, role),
        )
        self.connection.commit()

tracker = JobTracker()
company = input("Company: ")
role = input("Role: ")
tracker.add(company, role)
print("Job saved")