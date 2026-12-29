from datetime import date
from fastapi.responses import FileResponse
from fastapi import FastAPI
from pydantic import BaseModel

from database import JobTracker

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
    return tracker.get_all()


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