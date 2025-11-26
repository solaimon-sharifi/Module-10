from typing import Optional

from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app import models
from app.schemas import UserCreate
from app.security import hash_password


def get_user_by_email(db: Session, email: str) -> Optional[models.User]:
    return db.query(models.User).filter(models.User.email == email).first()


def create_user(db: Session, user_in: UserCreate) -> models.User:
    user = models.User(
        username=user_in.username,
        email=user_in.email,
        password_hash=hash_password(user_in.password),
    )
    db.add(user)
    try:
        db.commit()
        db.refresh(user)
        return user
    except IntegrityError:
        db.rollback()
        # Determine whether username or email caused the conflict
        existing_by_username = (
            db.query(models.User).filter(models.User.username == user_in.username).first()
        )
        existing_by_email = (
            db.query(models.User).filter(models.User.email == user_in.email).first()
        )
        if existing_by_username:
            raise ValueError("username already exists")
        if existing_by_email:
            raise ValueError("email already exists")
        raise ValueError("user already exists")
