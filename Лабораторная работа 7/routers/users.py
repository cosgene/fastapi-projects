from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import SessionLocal
from models import *
from schema import *

router = APIRouter()


def get_db():
    with SessionLocal() as db:
        return db


@router.get("/users")
def get_users(db: Session = Depends(get_db)):
    return db.query(User).all()


@router.post("/users")
def add_user(user: UserAdd, db: Session = Depends(get_db)):
    data = user.model_dump()
    new_user = User(**data)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
