from pydantic import BaseModel


class UserGet(BaseModel):
    name: str


class UserEdit(UserGet):
    id: int


class MessageGet(BaseModel):
    user_id: int
    text: str
