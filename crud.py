from sqlalchemy.orm import Session
from . import models, schemas
import json

def create_feedback(db: Session, feedback: schemas.FeedbackCreate):
    db_obj = models.Feedback(**feedback.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def get_all_feedback(db: Session, limit: int = 1000):
    return db.query(models.Feedback).order_by(models.Feedback.created_at.desc()).limit(limit).all()

def save_analysis(db: Session, snapshot_name: str, result: dict):
    obj = models.AnalysisResult(snapshot_name=snapshot_name, result_json=json.dumps(result))
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def get_latest_analysis(db: Session):
    return db.query(models.AnalysisResult).order_by(models.AnalysisResult.created_at.desc()).first()
