from pydantic import BaseModel


class UserBase(BaseModel):
    name: str


class UserCreate(UserBase):
    pass


class AuthenticatedUserCreate(UserBase):
    aboutme: str


class User(UserBase):
    id: int


class AuthenticatedUser(User):
    aboutme: str
