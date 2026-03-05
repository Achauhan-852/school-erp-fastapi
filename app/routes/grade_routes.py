from fastapi import APIRouter
from app.db.config import SessionDep
from app.schemas.grade import GradeCreate, GradeUpdate
from app.account.services import *

router = APIRouter(prefix="/grades", tags=["Grades"])


@router.post("/")
async def create(data: GradeCreate, db: SessionDep):
    return await create_grade(db, data)


@router.get("/")
async def get_all(db: SessionDep):
    return await get_all_grades(db)


@router.get("/{grade_id}")
async def get_by_id(grade_id: int, db: SessionDep):
    return await get_grade_by_id(db, grade_id)


@router.put("/{grade_id}")
async def update(grade_id: int, data: GradeUpdate, db: SessionDep):
    return await update_grade(db, grade_id, data)


@router.delete("/{grade_id}")
async def delete(grade_id: int, db: SessionDep):
    return await delete_grade(db, grade_id)