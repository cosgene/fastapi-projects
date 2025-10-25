from sqlalchemy import Column, Integer, String, Boolean

from database import Base, engine


class Todo(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, name="todo_id")
    title = Column(String)
    description = Column(String)
    is_completed = Column(Boolean, name="completed")


if __name__ == '__main__':
    Base.metadata.create_all(engine)
