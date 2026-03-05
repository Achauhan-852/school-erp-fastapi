from fastapi import APIRouter
from app.db.config import SessionDep
from app.schemas.attendance import AttendanceCreate, AttendanceUpdate
from app.account.services import *

router = APIRouter(prefix="/attendances", tags=["Attendances"])


@router.post("/")
async def create(data: AttendanceCreate, db: SessionDep):
    return await create_attendance(db, data)


@router.get("/")
async def get_all(db: SessionDep):
    return await get_all_attendance(db)


@router.get("/{attendance_id}")
async def get_by_id(attendance_id: int, db: SessionDep):
    return await get_attendance_by_id(db, attendance_id)


@router.put("/{attendance_id}")
async def update(attendance_id: int, data: AttendanceUpdate, db: SessionDep):
    return await update_attendance(db, attendance_id, data)


@router.delete("/{attendance_id}")
async def delete(attendance_id: int, db: SessionDep):
    return await delete_attendance(db, attendance_id)