from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from app_targets.models import Target
from . import models, schemas

router = APIRouter(prefix="/findings", tags=["Findings (APP 2)"])

@router.post("/", response_model=schemas.FindingResponse, status_code=201)
def create_finding(finding: schemas.FindingCreate, db: Session = Depends(get_db)):
    target_exists = db.query(Target).filter(Target.id == finding.target_id).first()
    if not target_exists:
        raise HTTPException(status_code=404, detail="Target ID not found in APP 1")

    db_finding = models.Finding(**finding.model_dump())
    db.add(db_finding)
    db.commit()
    db.refresh(db_finding)
    return db_finding

@router.get("/", response_model=list[schemas.FindingResponse])
def read_findings(db: Session = Depends(get_db)):
    return db.query(models.Finding).all()

@router.patch("/{finding_id}")
def update_severity(finding_id: int, new_severity: str, db: Session = Depends(get_db)):
    db_finding = db.query(models.Finding).filter(models.Finding.id == finding_id).first()
    if not db_finding:
        raise HTTPException(status_code=404, detail="Finding not found")
    db_finding.severity = new_severity
    db.commit()
    db.refresh(db_finding)
    return db_finding