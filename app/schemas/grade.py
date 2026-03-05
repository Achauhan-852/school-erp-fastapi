from pydantic import BaseModel
from typing import Optional

class GradeCreate(BaseModel):
    name: str
    description: Optional[str] = None


class GradeUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None