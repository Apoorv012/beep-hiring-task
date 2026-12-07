"""FastAPI backend for the job feed."""
import json
from pathlib import Path

from fastapi import FastAPI

from jobfeed.feed import search as search_jobs

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "jobs.json"

with open(DATA_PATH) as f:
    JOBS = json.load(f)

app = FastAPI(title="Job Feed")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/search")
def search(city: str | None = None, role_contains: str | None = None, fresher_only: bool = True):
    results = search_jobs(JOBS, city=city, role_contains=role_contains, fresher_only=fresher_only)
    return {"count": len(results), "jobs": results}
