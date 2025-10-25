from sqlalchemy import Column, Integer, String, ForeignKey

from database import Base, engine


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, name="user_id")
    name = Column(String)


class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, name="message_id")
    user_id = Column(Integer, ForeignKey("users.user_id"))
    text = Column(String)


if __name__ == '__main__':
    Base.metadata.create_all(engine)
