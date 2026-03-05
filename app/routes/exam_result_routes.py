from fastapi import APIRouter
from app.db.config import SessionDep
from app.schemas.exam_result import ExamResultCreate, ExamResultUpdate
from app.account.services import *

router = APIRouter(prefix="/exam-results", tags=["ExamResults"])


@router.post("/")
async def create(data: ExamResultCreate, db: SessionDep):
    return await create_exam_result(db, data)


@router.get("/")
async def get_all(db: SessionDep):
    return await get_all_exam_results(db)


@router.get("/{exam_result_id}")
async def get_by_id(exam_result_id: int, db: SessionDep):
    return await get_exam_result_by_id(db, exam_result_id)


@router.put("/{exam_result_id}")
async def update(exam_result_id: int, data: ExamResultUpdate, db: SessionDep):
    return await update_exam_result(db, exam_result_id, data)


@router.delete("/{exam_result_id}")
async def delete(exam_result_id: int, db: SessionDep):
    return await delete_exam_result(db, exam_result_id)