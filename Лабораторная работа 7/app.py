from fastapi import FastAPI

from routers import users
from routers import orders
from routers import computers
from models import Base
from database import engine

app = FastAPI()

app.include_router(users.router)
app.include_router(orders.router)
app.include_router(computers.router)

Base.metadata.create_all(bind=engine)
