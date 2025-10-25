from fastapi import APIRouter, HTTPException
import data
from models import *

router = APIRouter()


@router.get('/api/users')
def get_users():
    return data.users


@router.put('/api/users')
def edit_person(changed_user: User | AuthenticatedUser):
    for i, user in enumerate(data.users):
        if user.id == changed_user.id:
            data.users[i] = changed_user
            return {"message": 'Пользователь изменен.'}
    raise HTTPException(status_code=404, detail='Пользователь не найден.')


@router.post('/api/users')
def create_user(new_user: UserCreate | AuthenticatedUserCreate):
    if isinstance(new_user, AuthenticatedUserCreate):
        user = AuthenticatedUser(id=data.next_id, name=new_user.name, aboutme=new_user.aboutme)
    else:
        user = User(id=data.next_id, name=new_user.name)
    data.users.append(user)
    data.next_id += 1
    return {"message": 'Пользователь создан.'}


@router.get('/api/users/{id}')
def get_user(id: int):
    for user in data.users:
        if user.id == id:
            return user
    raise HTTPException(status_code=404, detail='Пользователь не найден.')


@router.delete('/api/users/{id}')
def delete_person(id: int):
    for user in data.users:
        if user.id == id:
            data.users.remove(user)
            return {"message": "Пользователь удалён."}
    raise HTTPException(status_code=404, detail='Пользователь не найден.')
