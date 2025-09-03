from fastapi import FastAPI
from . import models, database
from .routes import users, expenses

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI()

app.include_router(users.router)
app.include_router(expenses.router)

@app.get("/")
def root():
    return {"message": "Expense Tracker API Running"}


@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI is working!"}

 
@app.get("/")
def root():
    return {"message": "FastAPI is running!"}
