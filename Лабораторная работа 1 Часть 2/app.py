from fastapi import FastAPI
from pydantic import BaseModel


class Comments(BaseModel):
    username: str
    text: str


app = FastAPI()
comment_list = []


@app.post('/comments')
def push_comment(comment: Comments):
    comment_list.append(comment.model_dump())
    return {"message": "Успешно!"}


@app.get('/comments/all')
def get_comments():
    return comment_list
