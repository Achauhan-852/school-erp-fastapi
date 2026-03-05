from pydantic import BaseModel
from typing import Optional


class ExamTypeCreate(BaseModel):
    name: str
    description: Optional[str] = None


class ExamTypeUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None