from pydantic import BaseModel
from typing import Optional


class ExamResultCreate(BaseModel):
    exam_id: int
    student_id: int
    course_id: int
    marks: str


class ExamResultUpdate(BaseModel):
    exam_id: Optional[int] = None
    student_id: Optional[int] = None
    course_id: Optional[int] = None
    marks: Optional[str] = None