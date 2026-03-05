from pydantic import BaseModel
from datetime import date
from typing import Optional


class ExamCreate(BaseModel):
    exam_type_id: int
    name: str
    start_date: date


class ExamUpdate(BaseModel):
    exam_type_id: Optional[int] = None
    name: Optional[str] = None
    start_date: Optional[date] = None