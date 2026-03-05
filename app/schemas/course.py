from pydantic import BaseModel
from typing import Optional

class CourseCreate(BaseModel):
    name: str
    description: Optional[str] = None
    grade_id: int


class CourseUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    grade_id: Optional[int] = None