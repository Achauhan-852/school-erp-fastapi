from fastapi import APIRouter
from app.db.config import SessionDep
from app.schemas.exam_type import ExamTypeCreate, ExamTypeUpdate
from app.account.services import *

router = APIRouter(prefix="/exam-types", tags=["ExamTypes"])


@router.post("/")
async def create(data: ExamTypeCreate, db: SessionDep):
    return await create_exam_type(db, data)


@router.get("/")
async def get_all(db: SessionDep):
    return await get_all_exam_types(db)


@router.get("/{exam_type_id}")
async def get_by_id(exam_type_id: int, db: SessionDep):
    return await get_exam_type_by_id(db, exam_type_id)


@router.put("/{exam_type_id}")
async def update(exam_type_id: int, data: ExamTypeUpdate, db: SessionDep):
    return await update_exam_type(db, exam_type_id, data)


@router.delete("/{exam_type_id}")
async def delete(exam_type_id: int, db: SessionDep):
    return await delete_exam_type(db, exam_type_id)