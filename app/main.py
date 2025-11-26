import os
from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app.schemas import UserCreate, UserRead
from app.crud import create_user
from app import models  # ensure models are imported so metadata is aware


app = FastAPI(title="User Service")


@app.on_event("startup")
def on_startup() -> None:
    # Create tables on startup
    Base.metadata.create_all(bind=engine)


@app.post("/users/", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def create_user_route(user_in: UserCreate, db: Session = Depends(get_db)):
    try:
        user = create_user(db, user_in)
        return user
    except ValueError as e:
        message = str(e)
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=message)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/", include_in_schema=False)
def root() -> dict:
    return {
        "status": "running",
        "docs": "/docs",
        "health": "/health",
    }
