from pydantic import BaseModel
from datetime import date
from typing import Optional
from datetime import datetime

class TeacherCreate(BaseModel):
    email: str
    password: str
    first_name: str
    last_name: str
    date_of_birth: date
    mobile: str

class TeacherUpdate(BaseModel):
    email: Optional[str] = None
    password: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    date_of_birth: Optional[date] = None
    mobile: Optional[str] = None
    status: Optional[bool] = None
    last_login: Optional[datetime] = None