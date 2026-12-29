import sqlite3
from datetime import date
from ocr import read_image
from deadline import find_deadline
from roasts import get_reminder


class JobTracker:
    def __init__(self, db_file="jobs.db"):
        self.connection = sqlite3.connect(db_file, check_same_thread=False)
        self.connection.execute("""
            CREATE TABLE IF NOT EXISTS jobs (
                id INTEGER PRIMARY KEY,
                company TEXT NOT NULL,
                role TEXT NOT NULL,
                link TEXT,
                deadline TEXT,
                status TEXT DEFAULT 'saved',
                remind_every INTEGER DEFAULT 3
            )
        """)
        self.connection.commit()

    def add(self, company, role, link, deadline):
        self.connection.execute(
            "INSERT INTO jobs (company, role, link, deadline) VALUES (?, ?, ?, ?)",
            (company, role, link, deadline),
        )
        self.connection.commit()

    def get_all(self):
        cursor = self.connection.execute(
            "SELECT id, company, link, deadline, status, remind_every FROM jobs"
        )
        names = [column[0] for column in cursor.description]
        return [dict(zip(names, row)) for row in cursor]

    def show(self):
        rows = self.connection.execute(
            "SELECT id, company, role, link, deadline, status, remind_every FROM jobs"
        )
        for row in rows:
            print(row[0], row[1], row[2], row[3], row[4], row[5], f"every {row[6]} day(s)")

    def mark_applied(self, job_id):
        self.connection.execute(
            "UPDATE jobs SET status = 'applied' WHERE id = ?",
            (job_id,),
        )
        self.connection.commit()
    def set_timer(self, job_id, days):
        self.connection.execute(
            "UPDATE jobs SET remind_every = ? WHERE id = ?",
            (days, job_id),
        )
        self.connection.commit()

    def remind(self):
        rows = self.connection.execute(
            "SELECT company, deadline FROM jobs WHERE status = 'saved'"
        )
        for company, deadline in rows:
            if not deadline:
                print(f"{company}: still pending 👀")
                continue
            try:
                days_left = (date.fromisoformat(deadline) - date.today()).days
                print(get_reminder(company, days_left))
            except ValueError:
                print(f"{company}: date samajh nahi aayi 🤨")


def read_post():
    print("Paste the post. Then type END on a new line.")
    lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        lines.append(line)
    return "\n".join(lines)

def save_post(tracker, text):
    deadline = find_deadline(text)
    if deadline:
        answer = input(f"Deadline {deadline}. Correct? (y/n): ")
        if answer.lower() != "y":
            deadline = None
    if deadline is None:
        deadline = input("Deadline YYYY-MM-DD (Enter to skip): ")
    title = input("Short title: ")
    link = input("Link (Enter to skip): ")
    tracker.add(title, "post", link, deadline)
    print("Saved ✨")

if __name__ == "__main__":
    tracker = JobTracker()

    while True:
        print("\n1. Add  2. Show  3. Applied  4. Roast me  5. Quit  6. Paste  7. Timer  8. Screenshot")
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
        elif choice == "6":
            save_post(tracker, read_post())
        elif choice == "7":
            job_id = input("Job id: ")
            days = input("Remind every how many days? ")
            if days.isdecimal() and int(days) > 0:
                tracker.set_timer(job_id, int(days))
                print("Timer updated ⏰")
            else:
                print("Enter a number, 1 or more")
        elif choice == "8":
            path = input("Picture ka naam (e.g. test.png): ").strip().strip('"')
            try:
                text = read_image(path)
                print(text)
                save_post(tracker, text)
            except OSError as error:
                print(f"Picture nahi khuli: {error}")
        else:
            print("Please choose 1 to 8")