from fastapi import APIRouter, File, Form, HTTPException, UploadFile, status

from app.config.settings import get_settings
from app.services.analyzer import analyze_resume

router = APIRouter()


@router.post("/analyze")
async def analyze_resume_route(
    resume: UploadFile = File(...),
    required_skills: str = Form(""),
) -> dict:
    settings = get_settings()

    if not resume.filename:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Missing filename.")

    filename = resume.filename.lower()
    if not (filename.endswith(".pdf") or filename.endswith(".docx")):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only PDF and DOCX resumes are supported.",
        )

    content = await resume.read()
    await resume.close()

    max_bytes = settings.max_file_size_mb * 1024 * 1024
    if len(content) > max_bytes:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail=f"File exceeds {settings.max_file_size_mb} MB limit.",
        )

    return analyze_resume(resume.filename, content, required_skills)
