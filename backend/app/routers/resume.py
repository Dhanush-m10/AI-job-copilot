from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel

from backend.app.services.resume_parser import extract_resume_text, rewrite_bullet
from backend.app.services.llm_client import LLMQuotaError

router = APIRouter(prefix="/resume", tags=["resume"])


class BulletInput(BaseModel):
    bullet: str

@router.post("/upload")
async def upload_resume(file: UploadFile = File(...)):
    if not file.filename.lower().endswith((".pdf", ".docx")):
        raise HTTPException(status_code=400, detail="Only PDF or DOCX files are supported.")

    file_bytes = await file.read()

    try:
        text = extract_resume_text(file.filename, file_bytes)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    return {
        "filename": file.filename,
        "extracted_text": text,
        "character_count": len(text)
    }


@router.post("/rewrite-bullet")
def rewrite_bullet_endpoint(payload: BulletInput):
    try:
        rewritten = rewrite_bullet(payload.bullet)
    except LLMQuotaError as exc:
        raise HTTPException(status_code=429, detail=str(exc)) from exc

    return {
        "original": payload.bullet,
        "rewritten": rewritten
    }