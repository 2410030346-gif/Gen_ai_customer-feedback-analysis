from fastapi import FastAPI, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from . import db, crud, schemas
from .db import Base, engine
from .ai_client import analyze_feedback_texts
import csv
import io

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post('/api/feedback', response_model=schemas.FeedbackOut)
async def add_feedback(item: schemas.FeedbackCreate, db_sess: Session = Depends(db.get_db)):
    return crud.create_feedback(db_sess, item)

@app.post('/api/upload-csv')
async def upload_csv(file: UploadFile = File(...), db_sess: Session = Depends(db.get_db)):
    contents = await file.read()
    s = contents.decode('utf-8')
    reader = csv.DictReader(io.StringIO(s))
    created = []
    for row in reader:
        text = row.get('text') or row.get('feedback') or row.get('comment')
        if not text:
            continue
        obj = schemas.FeedbackCreate(customer_name=row.get('name'), email=row.get('email'), text=text, rating=(row.get('rating') and int(row.get('rating'))))
        created.append(crud.create_feedback(db_sess, obj))
    return {"created": len(created)}

@app.post('/api/analyze')
async def analyze(req: schemas.AnalysisRequest, db_sess: Session = Depends(db.get_db)):
    all_fb = crud.get_all_feedback(db_sess, limit=1000)
    texts = [f.text for f in all_fb]
    top_n = req.top_n or 3
    analysis = analyze_feedback_texts(texts, top_n=top_n)
    saved = crud.save_analysis(db_sess, req.snapshot_name or 'snapshot', analysis)
    return {"id": saved.id, "result": analysis}

@app.get('/api/latest-analysis')
async def latest_analysis(db_sess: Session = Depends(db.get_db)):
    v = crud.get_latest_analysis(db_sess)
    if not v:
        raise HTTPException(404, "no analysis found")
    import json
    return {"id": v.id, "snapshot_name": v.snapshot_name, "result_json": json.loads(v.result_json), "created_at": v.created_at}

@app.get('/api/feedback')
async def list_feedback(db_sess: Session = Depends(db.get_db)):
    return crud.get_all_feedback(db_sess)
