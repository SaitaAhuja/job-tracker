from fastapi import FastAPI

from database import JobTracker

app = FastAPI()
tracker = JobTracker()


@app.get("/jobs")
def list_jobs():
    return tracker.get_all()