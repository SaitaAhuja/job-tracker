from datetime import date
from fastapi.responses import FileResponse
from fastapi import FastAPI
from pydantic import BaseModel
from roasts import get_reminder
from database import JobTracker
from fastapi import HTTPException, UploadFile
import re

from deadline import find_deadline
from ocr import read_image

app = FastAPI()
tracker = JobTracker()


class NewPost(BaseModel):
    title: str
    link: str = ""
    deadline: date | None = None

@app.get("/")
def home():
    return FileResponse("static/index.html")

@app.get("/jobs")
def list_jobs():
    jobs = tracker.get_all()
    for job in jobs:
        job["note"] = ""
        if job["status"] != "saved":
            continue
        if job["deadline"]:
            try:
                days_left = (date.fromisoformat(job["deadline"]) - date.today()).days
                job["note"] = get_reminder(job["company"], days_left)
            except ValueError:
                job["note"] = "Date samajh nahi aayi 🤨"
        else:
            job["note"] = "Abhi tak pending hai 👀"
    return jobs


@app.post("/jobs")
def add_job(post: NewPost):
    deadline = None
    if post.deadline:
        deadline = post.deadline.isoformat()
    tracker.add(post.title, "post", post.link, deadline)
    return {"message": "Saved ✨"}

@app.patch("/jobs/{job_id}")
def apply_job(job_id: int):
    tracker.mark_applied(job_id)
    return {"message": "Slay 💅"}
def guess_title(text):
    for line in text.splitlines():
        line = re.sub(r"\[.*?\]", "", line).strip(" .|-")
        if sum(letter.isalpha() for letter in line) >= 5:
            return line[:60]
    return ""
class PostText(BaseModel):
    text: str


@app.post("/read-text")
def read_text(post: PostText):
     return {"title": guess_title(post.text), "deadline": find_deadline(post.text)}


@app.post("/read-image")
def read_picture(file: UploadFile):
    try:
        text = read_image(file.file)
    except OSError:
        raise HTTPException(400, "Picture nahi khuli")
    return {"title": guess_title(text), "deadline": find_deadline(text)}