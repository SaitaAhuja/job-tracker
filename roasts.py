import random


def get_reminder(company, days_left):
    if days_left < 0:
        lines = [
            f"{company} ki deadline gayi. Moment of silence 🕯️",
            f"{company} moved on. Tum bhi kar lo 💔",
        ]
    elif days_left <= 1:
        lines = [
            f"BESTIE. {company}. ABHI. Netflix kahin nahi ja raha 😤",
            f"{company} closes in {days_left} day. Panic mode: ON 🚨",
        ]
    elif days_left <= 3:
        lines = [
            f"{days_left} din bache. 'Kal karungi' wala kal aa gaya 👀",
            f"{company} wait kar rahi hai. Red flag mat bano 🚩",
        ]
    else:
        lines = [
            f"{days_left} din hain. Phir bhi aaj kar lo, main character 💅",
            f"{company} saved hai. Saved ≠ applied, bestie 🙃",
        ]
    return random.choice(lines)


print(get_reminder("Google", 1))