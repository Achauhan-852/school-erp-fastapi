from fastapi import APIRouter
from app.db.config import SessionDep
from app.schemas.exam import ExamCreate, ExamUpdate
from app.account.services import *

router = APIRouter(prefix="/exams", tags=["Exams"])


@router.post("/")
async def create(data: ExamCreate, db: SessionDep):
    return await create_exam(db, data)


@router.get("/")
async def get_all(db: SessionDep):
    return await get_all_exams(db)


@router.get("/{exam_id}")
async def get_by_id(exam_id: int, db: SessionDep):
    return await get_exam_by_id(db, exam_id)


@router.put("/{exam_id}")
async def update(exam_id: int, data: ExamUpdate, db: SessionDep):
    return await update_exam(db, exam_id, data)


@router.delete("/{exam_id}")
async def delete(exam_id: int, db: SessionDep):
    return await delete_exam(db, exam_id)