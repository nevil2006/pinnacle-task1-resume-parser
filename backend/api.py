from fastapi import FastAPI, UploadFile, Form, HTTPException
from fastapi.responses import FileResponse, HTMLResponse
import shutil, os

from ai.parser import parse_resume
from ai.resume_builder import build_resume
from backend.pdf_generator import generate_pdf

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def home():
    return open("templates/index.html", encoding="utf-8").read()

@app.post("/process")
async def process(
    resume: UploadFile,
    mode: str = Form(...),
    job_description: str = Form("")
):
    os.makedirs("uploads", exist_ok=True)
    path = f"uploads/{resume.filename}"

    with open(path, "wb") as f:
        shutil.copyfileobj(resume.file, f)

    parsed = parse_resume(path)

    if mode == "parse":
        return parsed

    if not job_description.strip():
        raise HTTPException(
            status_code=400,
            detail="Job Description is required to build resume"
        )

    final_resume = build_resume(parsed, job_description)
    generate_pdf(final_resume)

    return FileResponse("final_resume.pdf", filename="final_resume.pdf")