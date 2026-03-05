from fastapi import APIRouter, HTTPException
from app.db.config import SessionDep
from app.schemas.parent import ParentCreate, ParentUpdate, ParentResponse
from app.account.services import *

router = APIRouter(prefix="/parents", tags=["Parents"])

@router.post("/", response_model=ParentResponse)
async def create(data: ParentCreate, db: SessionDep):
    return await create_parent(db, data)
@router.get("/{parent_id}", response_model=ParentResponse)
async def get_by_id(parent_id: int, db: SessionDep):
    parent = await get_parent_by_id(db, parent_id)
    if not parent:
        raise HTTPException(status_code=404, detail="Parent not found")
    return parent
@router.get("/", response_model=list[ParentResponse])
async def get_all(db: SessionDep):
    return await get_all_parents_list(db)
@router.put("/{parent_id}", response_model=ParentResponse)
async def update(parent_id: int, data: ParentUpdate, db: SessionDep):
    parent = await update_parent(db, parent_id, data)
    if not parent:
        raise HTTPException(status_code=404, detail="Parent not found")
    return parent
@router.delete("/{parent_id}")
async def delete(parent_id: int, db: SessionDep):
    parent = await delete_parent(db, parent_id)
    if not parent:
        raise HTTPException(status_code=404, detail="Parent not found")
    return {"message": "Parent deleted successfully"}