from fastapi import APIRouter
from pydantic import BaseModel
from backend.app.services.jd_analyzer import extract_skills

router = APIRouter(prefix="/match", tags=["match"])

class MatchInput(BaseModel):
    resume_text: str
    jd_text: str

@router.post("/score")
def match_score(payload: MatchInput):
    resume_skills = set(extract_skills(payload.resume_text))
    jd_skills = set(extract_skills(payload.jd_text))

    matched = resume_skills & jd_skills
    missing = jd_skills - resume_skills

    match_percentage = round((len(matched) / len(jd_skills)) * 100, 1) if jd_skills else 0

    return {
        "match_percentage": match_percentage,
        "matched_skills": sorted(matched),
        "missing_skills": sorted(missing),
        "resume_skills_detected": sorted(resume_skills),
        "jd_skills_detected": sorted(jd_skills),
    }