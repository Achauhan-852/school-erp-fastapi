from fastapi import APIRouter
from app.db.config import SessionDep
from app.schemas.course import CourseCreate, CourseUpdate
from app.account.services import *

router = APIRouter(prefix="/courses", tags=["Courses"])


@router.post("/")
async def create(data: CourseCreate, db: SessionDep):
    return await create_course(db, data)


@router.get("/")
async def get_all(db: SessionDep):
    return await get_all_courses(db)


@router.get("/{course_id}")
async def get_by_id(course_id: int, db: SessionDep):
    return await get_course_by_id(db, course_id)


@router.put("/{course_id}")
async def update(course_id: int, data: CourseUpdate, db: SessionDep):
    return await update_course(db, course_id, data)


@router.delete("/{course_id}")
async def delete(course_id: int, db: SessionDep):
    return await delete_course(db, course_id)