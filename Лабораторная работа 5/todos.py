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


@router.get('/api/todos')
def get_todos(db: Session = Depends(get_db)):
    return db.query(Todo).all()


@router.post('/api/todos', response_model=TodoResponse)
def create_todo(todo_data: TodoAdd, db: Session = Depends(get_db)):
    new_todo = Todo(title=todo_data.title, description=todo_data.description, is_completed=False)
    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)
    return new_todo


@router.get('/api/todos/{id}', response_model=TodoResponse)
def get_todo(id: int, db: Session = Depends(get_db)):
    todo = db.get(Todo, id)
    if not todo:
        raise HTTPException(404, "Не найдено.")
    return todo


@router.put('/api/todos/{id}', response_model=TodoResponse)
def edit_todo(id: int, todo_data: TodoEdit, db: Session = Depends(get_db)):
    todo = db.get(Todo, id)
    if not todo:
        raise HTTPException(404, "Не найдено.")

    data = dict(todo_data)

    db.query(Todo).filter(Todo.id == id).update(data)
    db.commit()
    db.refresh(todo)
    return todo


@router.delete('/api/todos/{id}')
def delete_todo(id: int, db: Session = Depends(get_db)):
    todo = db.get(Todo, id)
    if not todo:
        raise HTTPException(404, "Не найдено.")
    db.delete(todo)
    db.commit()
    return JSONResponse("Успешно!", 200)
