from datetime import datetime, UTC

from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Numeric

from database import engine, Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, name="user_id")
    first_name = Column(String)
    last_name = Column(String)
    patronymic = Column(String)
    phone_number = Column(String)
    email = Column(String, unique=True)


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, name="order_id")
    user_id = Column(Integer, ForeignKey('users.user_id'))
    computer_id = Column(Integer, ForeignKey('computers.computer_id'))
    status = Column(String, default='сформирован')
    order_date = Column(DateTime, default=datetime.now(UTC))
    pickup_point = Column(String)
    total_price = Column(Numeric(10, 2))


class Computer(Base):
    __tablename__ = "computers"

    id = Column(Integer, primary_key=True, name="computer_id")
    article = Column(String)
    cpu = Column(String)
    ram = Column(String)
    gpu = Column(String)
    storage = Column(String)
    price = Column(Numeric(10, 2))


if __name__ == "__main__":
    Base.metadata.create_all(engine)
