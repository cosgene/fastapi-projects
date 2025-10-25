from pydantic import BaseModel


class TodoAdd(BaseModel):
    title: str
    description: str


class TodoEdit(BaseModel):
    title: str
    description: str
    is_completed: bool


class TodoResponse(BaseModel):
    id: int
    title: str
    description: str
    is_completed: bool

    class Config:
        orm_mode = True
