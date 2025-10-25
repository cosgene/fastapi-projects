from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import SessionLocal
from models import *
from schema import *

router = APIRouter()


def get_db():
    with SessionLocal() as db:
        return db


@router.get("/orders/{order_id}")
def get_order(order_id: int, db: Session = Depends(get_db)):
    return db.get(Order, id)


@router.post("/orders")
def create_order(order: OrderAdd, db: Session = Depends(get_db)):
    user = db.get(User, order.user_id)
    computer = db.get(Computer, order.computer_id)
    if not user or not computer:
        raise HTTPException(status_code=404, detail="Компьютер или пользователь не найден.")
    new_order = Order(
        user_id=order.user_id,
        computer_id=order.computer_id,
        pickup_point=order.pickup_point,
        total_price=computer.price
    )
    db.add(new_order)
    db.commit()
    db.refresh(new_order)
    return new_order


@router.put("/orders/{id}")
def change_order_status(id: int, order_status: OrderChange, db: Session = Depends(get_db)):
    order = db.get(Order, id)
    if not order:
        raise HTTPException(status_code=404, detail="Заказ не найден.")

    order.status = order_status.status
    db.commit()
    db.refresh(order)
    return order
