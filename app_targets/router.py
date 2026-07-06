from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from . import models, schemas

router = APIRouter(prefix="/targets", tags=["Targets (APP 1)"])

@router.post("/", response_model=schemas.TargetResponse, status_code=201)
def create_target(target: schemas.TargetCreate, db: Session = Depends(get_db)):
    db_target = models.Target(**target.model_dump())
    db.add(db_target)
    db.commit()
    db.refresh(db_target)
    return db_target

@router.get("/", response_model=list[schemas.TargetResponse])
def read_targets(db: Session = Depends(get_db)):
    return db.query(models.Target).all()

@router.delete("/{target_id}")
def delete_target(target_id: int, db: Session = Depends(get_db)):
    db_target = db.query(models.Target).filter(models.Target.id == target_id).first()
    if not db_target:
        raise HTTPException(status_code=404, detail="Target not found")
    db.delete(db_target)
    db.commit()
    return {"message": "Target deleted successfully"}