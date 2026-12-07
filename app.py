"""Minimal FastAPI server exposing the fresher job feed and mobile-first frontend."""
from pathlib import Path
from typing import Optional
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from jobfeed.feed import load, search

STATIC_DIR = Path(__file__).resolve().parent / "static"

app = FastAPI(title="Job Feed API")
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
JOBS = load()

@app.get("/")
def serve_frontend():
    return FileResponse(STATIC_DIR / "index.html")

@app.get("/jobs")
def get_jobs(
    city: Optional[str] = None,
    q: Optional[str] = None,
    fresher_only: bool = True,
):
    return search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)
