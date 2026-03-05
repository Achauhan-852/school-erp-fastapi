from pydantic import BaseModel, EmailStr
from datetime import date, datetime
from typing import Optional

class StudentCreate(BaseModel):
    parent_id: int
    email: EmailStr
    password: str
    first_name: str
    last_name: str
    date_of_birth: date
    mobile: str
    date_of_join: date

class StudentUpdate(BaseModel):
    email: Optional[str] = None
    password: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    date_of_birth: Optional[date] = None
    date_of_join: Optional[date] = None
    mobile: Optional[str] = None
    status: Optional[bool] = None
    last_login: Optional[datetime] = None

class StudentOut(BaseModel):
    student_id: int
    parent_id: int
    email: EmailStr
    first_name: str
    last_name: str
    date_of_birth: date
    mobile: str
    date_of_join: date
    status: bool
    last_login: datetime | None

    class Config:
        from_attributes = True