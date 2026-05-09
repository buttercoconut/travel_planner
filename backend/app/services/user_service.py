# services/user_service.py
from typing import List
from ..models.user import User, UserCreate

# In-memory store for demo purposes
_users: List[User] = []
_next_id = 1

async def create_user(user_in: UserCreate) -> User:
    global _next_id
    user = User(id=_next_id, email=user_in.email, full_name=user_in.full_name)
    _next_id += 1
    _users.append(user)
    return user

async def get_user(user_id: int) -> User:
    for user in _users:
        if user.id == user_id:
            return user
    raise ValueError("User not found")

async def list_users() -> List[User]:
    return _users
