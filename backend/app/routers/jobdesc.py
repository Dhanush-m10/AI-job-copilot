from fastapi import APIRouter
from pydantic import BaseModel
from backend.app.services.jd_analyzer import extract_skills

router = APIRouter(prefix="/jobdesc", tags=["jobdesc"])

class JobDescriptionInput(BaseModel):
    text: str

@router.post("/analyze")
def analyze_jd(payload: JobDescriptionInput):
    skills = extract_skills(payload.text)
    return {
        "skills_found": skills,
        "skill_count": len(skills)
    }