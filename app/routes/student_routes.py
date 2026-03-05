from fastapi import APIRouter, HTTPException
from app.db.config import SessionDep
from app.schemas.student import *
from app.account.services import *

router = APIRouter(prefix="/students", tags=["Students"])

@router.post("/", response_model=StudentOut)
async def create(data: StudentCreate, db: SessionDep):
    return await create_student(db, data)

@router.get("/{student_id}", response_model=StudentOut)
async def get_by_id(student_id: int, db: SessionDep):
    student = await get_student_by_id(db, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@router.get("/", response_model=list[StudentOut])
async def get_all(db: SessionDep):
    return await get_all_students(db)

@router.put("/{student_id}", response_model=StudentOut)
async def update(student_id: int, data: StudentUpdate, db: SessionDep):
    student = await update_student(db, student_id, data)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@router.delete("/{student_id}")
async def delete(student_id: int, db: SessionDep):
    student = await delete_student(db, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"message": "Student deleted successfully"}