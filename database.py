import sqlite3
from datetime import date

from roasts import get_reminder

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
                deadline TEXT,
                status TEXT DEFAULT 'saved'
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
            "SELECT id, company, role, link, deadline, status FROM jobs"
        )
        for row in rows:
            print(row[0], row[1], row[2], row[3], row[4], row[5])

    def mark_applied(self, job_id):
        self.connection.execute(
            "UPDATE jobs SET status = 'applied' WHERE id = ?",
            (job_id,),
        )
        self.connection.commit()

    def remind(self):
        rows = self.connection.execute(
            "SELECT company, deadline FROM jobs WHERE status = 'saved'"
        )
        for company, deadline in rows:
            try:
                days_left = (date.fromisoformat(deadline) - date.today()).days
                print(get_reminder(company, days_left))
            except ValueError:
                print(f"{company}: date samajh nahi aayi 🤨")

tracker = JobTracker()

while True:
    print("\n1. Add  2. Show  3. Applied  4. Roast me  5. Quit")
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
        job_id = input("Job id: ")
        tracker.mark_applied(job_id)
        print("Slay, applied 💅")
    elif choice == "4":
        tracker.remind()
    elif choice == "5":
        break
    else:
        print("Please choose 1 to 5")