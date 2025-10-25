from fastapi import APIRouter, HTTPException, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from database import SessionLocal
from models import *
from schema import *

router = APIRouter()


def get_db():
    with SessionLocal() as db:
        return db


@router.get('/api/users')
def get_users(db: Session = Depends(get_db)):
    return db.query(User).all()


@router.put('/api/users')
def edit_person(user_data: UserEdit, db: Session = Depends(get_db)):
    current_user = db.get(User, user_data.id)
    if not current_user:
        raise HTTPException(status_code=404, detail="Пользователь не найден.")

    data = dict(user_data)
    data.pop('id')

    db.query(User).filter(User.id == user_data.id).update(data)
    db.commit()
    return JSONResponse(content={"message": "Успешно!"}, status_code=200)


@router.post('/api/users')
def create_user(user_data: UserGet, db: Session = Depends(get_db)):
    user = User(name=user_data.name)
    db.add(user)
    db.commit()
    return JSONResponse(content={"message": "Успешно!"}, status_code=200)


@router.get('/api/users/{id}')
def get_user(id: int, db: Session = Depends(get_db)):
    user = db.get(User, id)
    if not user:
        raise HTTPException(status_code=404, detail="Пользователь не найден.")
    return user


@router.delete('/api/users/{id}')
def delete_person(id: int, db: Session = Depends(get_db)):
    user_to_delete = db.query(User).get(id)
    if not user_to_delete:
        raise HTTPException(status_code=404, detail="Пользователь не найден.")
    db.delete(user_to_delete)
    db.commit()
    return JSONResponse(content={"message": "Успешно!"}, status_code=200)


@router.post('/api/messages')
def create_message(message_data: MessageGet, db: Session = Depends(get_db)):
    new_message = Message(user_id=message_data.user_id, text=message_data.text)
    db.add(new_message)
    db.commit()
    return JSONResponse(content={"message": "Успешно!"}, status_code=200)
