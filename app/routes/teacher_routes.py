from fastapi import APIRouter
from app.schemas.teacher import TeacherCreate, TeacherUpdate
from app.db.config import SessionDep
from app.account.services import *

router = APIRouter(prefix="/teachers", tags=["Teachers"])


@router.post("/")
async def create(data: TeacherCreate, db: SessionDep):
    return await create_teacher(db, data)


@router.get("/")
async def get_all(db: SessionDep):
    return await get_all_teachers(db)


@router.get("/{teacher_id}")
async def get_one(teacher_id: int, db: SessionDep):
    return await get_teacher_by_id(db, teacher_id)


@router.put("/{teacher_id}")
async def update(teacher_id: int, data: TeacherUpdate, db: SessionDep):
    return await update_teacher(db, teacher_id, data)


@router.delete("/{teacher_id}")
async def delete_teacher_route(teacher_id: int, db: SessionDep):
    teacher = await delete_teacher(db, teacher_id)
    if not teacher:
        return {"message": "Teacher not found"}
    return {"message": "Teacher deleted successfully"}