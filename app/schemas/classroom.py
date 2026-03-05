from pydantic import BaseModel
from typing import Optional

class ClassroomCreate(BaseModel):
    year: int
    grade_id: int
    section: str
    teacher_id: int
    status: bool
    remarks: Optional[str] = None


class ClassroomUpdate(BaseModel):
    year: Optional[int] = None
    grade_id: Optional[int] = None
    section: Optional[str] = None
    teacher_id: Optional[int] = None
    status: Optional[bool] = None
    remarks: Optional[str] = None


class ClassroomOut(BaseModel):
    classroom_id: int
    year: int
    grade_id: int
    section: str
    teacher_id: int
    status: bool
    remarks: Optional[str]

    class Config:
        from_attributes = True