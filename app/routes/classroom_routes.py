from fastapi import APIRouter
from app.schemas.classroom import ClassroomCreate, ClassroomUpdate
from app.account.services import *
from app.db.config import SessionDep

router = APIRouter(prefix="/classrooms",tags=["Classrooms"])


@router.post("/")
async def create_classroom_route(data: ClassroomCreate, db: SessionDep):
    return await create_classroom(db, data)


@router.get("/")
async def get_all_classrooms_route(db: SessionDep):
    return await get_all_classrooms(db)


@router.get("/{classroom_id}")
async def get_classroom_route(classroom_id: int, db: SessionDep):
    return await get_classroom_by_id(db, classroom_id)


@router.put("/{classroom_id}")
async def update_classroom_route(classroom_id: int, data: ClassroomUpdate, db: SessionDep):
    return await update_classroom(db, classroom_id, data)


@router.delete("/{classroom_id}")
async def delete_classroom_route(classroom_id: int, db: SessionDep):
    return await delete_classroom(db, classroom_id)