from fastapi import FastAPI
import todos

app = FastAPI()
app.include_router(todos.router)
