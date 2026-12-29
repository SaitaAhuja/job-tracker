import re
from datetime import datetime

KEYWORDS = r"(?:deadline|apply by|apply before|last date|closes on)"
DATE = r"(\d{1,2})(?:st|nd|rd|th)?\s+([A-Za-z]+),?\s+(\d{4})"


def find_deadline(text):
    match = re.search(KEYWORDS + r"\D{0,30}?" + DATE, text, re.IGNORECASE)
    if match is None:
        match = re.search(DATE, text)
    if match is None:
        return None

    day, month, year = match.groups()
    try:
        found = datetime.strptime(f"{day} {month[:3]} {year}", "%d %b %Y")
    except ValueError:
        return None
    return found.date().isoformat()


print(find_deadline("Hiring interns! Apply by 15th January 2027."))
print(find_deadline("Last date to apply: 3 Feb 2027"))
print(find_deadline("We are hiring!"))

print(find_deadline("Meetup on 20 March 2027, don't forget"))