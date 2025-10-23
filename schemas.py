from pydantic import BaseModel
from typing import Optional, Any
from datetime import datetime

class FeedbackCreate(BaseModel):
    customer_name: Optional[str]
    email: Optional[str]
    text: str
    rating: Optional[int]

class FeedbackOut(FeedbackCreate):
    id: int
    created_at: datetime
    class Config:
        orm_mode = True

class AnalysisRequest(BaseModel):
    snapshot_name: Optional[str] = "auto-snapshot"
    top_n: Optional[int] = 3

class AnalysisOut(BaseModel):
    id: int
    snapshot_name: str
    result_json: Any
    created_at: datetime
    class Config:
        orm_mode = True
