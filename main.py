from fastapi import FastAPI
from database import engine, Base
from app_targets.router import router as targets_router
from app_findings.router import router as findings_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="VulnTracker API",
    description="api de tracker vulnerabilidades"
)

app.include_router(targets_router)
app.include_router(findings_router)