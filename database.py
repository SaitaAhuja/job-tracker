import sqlite3


class JobTracker:
    def __init__(self, db_file="jobs.db"):
        self.connection = sqlite3.connect(db_file)
        self.connection.execute("""
            CREATE TABLE IF NOT EXISTS jobs (
                id INTEGER PRIMARY KEY,
                company TEXT NOT NULL,
                role TEXT NOT NULL,
                link TEXT,
                deadline TEXT
            )
        """)
        self.connection.commit()


    def add(self, company, role, link, deadline):
        self.connection.execute(
            "INSERT INTO jobs (company, role, link, deadline) VALUES (?, ?, ?, ?)",
            (company, role, link, deadline),
        )
        self.connection.commit()

    def show(self):
        rows = self.connection.execute(
            "SELECT id, company, role, link, deadline FROM jobs"
        )
        for row in rows:
            print(row[0], row[1], row[2], row[3], row[4])

tracker = JobTracker()

while True:
    print("\n1. Add job  2. Show jobs  3. Quit")
    choice = input("Choose: ")

    if choice == "1":
        company = input("Company: ")
        role = input("Role: ")
        link = input("Link: ")
        deadline = input("Deadline (YYYY-MM-DD): ")
        tracker.add(company, role, link, deadline)
        print("Job saved")
    elif choice == "2":
        tracker.show()
    elif choice == "3":
        break
    else:
        print("Please choose 1, 2 or 3")