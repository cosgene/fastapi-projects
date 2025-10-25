from pydantic import BaseModel

from enums import OrderStatus


class ComputerAdd(BaseModel):
    article: str
    cpu: str
    ram: str
    gpu: str
    storage: str
    price: float


class UserAdd(BaseModel):
    first_name: str
    last_name: str
    patronymic: str
    phone_number: str
    email: str


class OrderAdd(BaseModel):
    user_id: int
    computer_id: int
    pickup_point: str


class OrderChange(BaseModel):
    status: OrderStatus
