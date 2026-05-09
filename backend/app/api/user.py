# api/user.py
from fastapi import APIRouter, Depends, HTTPException
from ..services.user_service import create_user, get_user, list_users
from ..models.user import UserCreate, User

router = APIRouter()

@router.post("/", response_model=User)
async def register_user(user_in: UserCreate):
    return await create_user(user_in)

@router.get("/{user_id}", response_model=User)
async def read_user(user_id: int):
    try:
        return await get_user(user_id)
    except ValueError:
        raise HTTPException(status_code=404, detail="User not found")

@router.get("/", response_model=list[User])
async def read_users():
    return await list_users()
