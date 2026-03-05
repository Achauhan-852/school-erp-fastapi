from pydantic import BaseModel
from typing import Optional


class ClassroomStudentCreate(BaseModel):
    classroom_id: int
    student_id: int


class ClassroomStudentUpdate(BaseModel):
    classroom_id: Optional[int] = None
    student_id: Optional[int] = None