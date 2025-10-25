from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import requests

from database import SessionLocal
from models import *
from schema import *

router = APIRouter()


def get_db():
    with SessionLocal() as db:
        return db


@router.get("/computers")
def get_computers(db: Session = Depends(get_db)):
    computers = db.query(Computer).all()

    try:
        response = requests.get("https://api.exchangerate.host/live?access_key=YOUR_KEY_HERE&source=RUB&currencies=USD,EUR")
        response.raise_for_status()
        rates = response.json()['quotes']
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Ошибка при обращении к API: {e}")

    result = []
    for c in computers:
        result.append({
            "id": c.id,
            "article": c.article,
            "cpu": c.cpu,
            "gpu": c.gpu,
            "ram": c.ram,
            "storage": c.storage,
            "price_rub": c.price,
            "price_usd": round(float(c.price) * rates['RUBUSD'], 2),
            "price_eur": round(float(c.price) * rates['RUBEUR'], 2)
        })

    return {
        "exchange_rates": rates,
        "computers": result
    }


@router.post("/computers")
def add_computer(computer: ComputerAdd, db: Session = Depends(get_db)):
    data = computer.model_dump()
    new_computer = Computer(**data)
    db.add(new_computer)
    db.commit()
    db.refresh(new_computer)
    return new_computer


@router.delete("/computers/{id}")
def delete_computer(id: int, db: Session = Depends(get_db)):
    computer = db.get(Computer, id)
    if not computer:
        raise HTTPException(status_code=404, detail="Компьютер с таким id не найден.")

    db.delete(computer)
    db.commit()
    return {"message": "Компьютер был успешно удалён."}
