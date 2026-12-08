from fastapi import FastAPI, HTTPException
from app.core.schemas import ResearchRequest
from app.orchestrator import run_research
 
app = FastAPI(
    title="Multi-Agent Research System",
    description="Collaborative AI research and report generation",
    version="1.0.0"
)
 
 
@app.get("/")
def root():
    return {
        "message": "Multi-Agent Research System is running",
        "status": "healthy"
    }
 
 
@app.get("/health")
def health():
    return {"status": "healthy"}
 
 
@app.post("/research")
def research(request: ResearchRequest):
    try:
        return run_research(request.query)
    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail=str(exc)
        ) from exc
