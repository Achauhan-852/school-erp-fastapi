from pydantic import BaseModel
from datetime import date
from typing import Optional


class AttendanceCreate(BaseModel):
    attendance_date: date
    student_id: int
    status: bool
    remarks: Optional[str] = None


class AttendanceUpdate(BaseModel):
    attendance_date: Optional[date] = None
    student_id: Optional[int] = None
    status: Optional[bool] = None
    remarks: Optional[str] = None