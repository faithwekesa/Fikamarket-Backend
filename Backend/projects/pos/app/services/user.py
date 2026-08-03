from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.repositories.user import user_repository
from app.schemas.user import UserCreate, UserUpdate


def get_user(db: Session, user_id: int):
    user = user_repository.get(db, user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user


def list_users(db: Session):
    return user_repository.get_all(db)


def create_user(db: Session, data: UserCreate):
    user_dict = data.model_dump()
    user_dict["encrypted_password"] = f"hash_{user_dict.pop('password')}"
    return user_repository.create(db, user_dict)


def update_user(db: Session, user_id: int, data: UserUpdate):
    user = get_user(db, user_id)
    update_dict = data.model_dump(exclude_unset=True)
    if "password" in update_dict:
        update_dict["encrypted_password"] = f"hash_{update_dict.pop('password')}"
    return user_repository.update(db, user, update_dict)


def delete_user(db: Session, user_id: int):
    user = get_user(db, user_id)
    user_repository.delete(db, user)
