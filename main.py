import os, uuid, time
from pathlib import Path
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

BASE = Path(__file__).parent
app = FastAPI(title="AI Video Studio")
app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")

# Demo mode: set DEMO_MODE=false only after connecting a real video-generation provider.
DEMO_MODE = os.getenv("DEMO_MODE", "true").lower() == "true"
JOBS = {}

class GenerateRequest(BaseModel):
    mode: str
    prompt: str = ""
    image_url: str = ""
    duration: int = 5
    aspect_ratio: str = "9:16"

@app.get("/", response_class=HTMLResponse)
async def home():
    return (BASE / "static" / "index.html").read_text(encoding="utf-8")

@app.get("/api/health")
async def health():
    return {"ok": True, "service": "AI Video Studio", "demo_mode": DEMO_MODE}

@app.post("/api/generate")
async def generate(data: GenerateRequest):
    if data.mode not in ("text", "image"):
        raise HTTPException(400, "Noto‘g‘ri yaratish turi")
    if data.mode == "text" and len(data.prompt.strip()) < 4:
        raise HTTPException(400, "Video tavsifini yozing")
    if data.mode == "image" and not data.image_url.strip():
        raise HTTPException(400, "Rasm havolasini kiriting")
    if not DEMO_MODE:
        raise HTTPException(501, "AI provayder hali ulanmagan. PROVIDER integratsiyasini sozlash kerak.")
    job_id = str(uuid.uuid4())
    JOBS[job_id] = {"id": job_id, "status": "demo", "message": "Demo rejim: haqiqiy video generatsiya API ulanmagan."}
    return JOBS[job_id]

@app.get("/api/jobs/{job_id}")
async def job(job_id: str):
    if job_id not in JOBS:
        raise HTTPException(404, "Vazifa topilmadi")
    return JOBS[job_id]
