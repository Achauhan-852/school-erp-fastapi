from fastapi import APIRouter
from app.db.config import SessionDep
from app.schemas.classroom_student import ClassroomStudentCreate, ClassroomStudentUpdate
from app.account.services import *

router = APIRouter(prefix="/classroom-students", tags=["ClassroomStudents"])


@router.post("/")
async def create(data: ClassroomStudentCreate, db: SessionDep):
    return await create_classroom_student(db, data)


@router.get("/")
async def get_all(db: SessionDep):
    return await get_all_classroom_students(db)


@router.get("/{classroom_student_id}")
async def get_by_id(classroom_student_id: int, db: SessionDep):
    return await get_classroom_student_by_id(db, classroom_student_id)


@router.put("/{classroom_student_id}")
async def update(classroom_student_id: int, data: ClassroomStudentUpdate, db: SessionDep):
    return await update_classroom_student(db, classroom_student_id, data)


@router.delete("/{classroom_student_id}")
async def delete(classroom_student_id: int, db: SessionDep):
    return await delete_classroom_student(db, classroom_student_id)