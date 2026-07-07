from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.app.routers import resume, jobdesc, match

app = FastAPI(title="AI Job Copilot API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(resume.router)
app.include_router(jobdesc.router)
app.include_router(match.router)

@app.get("/health")
def health_check():
    return {"status": "ok", "message": "AI Job Copilot backend is running"}