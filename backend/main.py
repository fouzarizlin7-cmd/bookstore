from fastapi import FastAPI
from sqlalchemy import text
from database import SessionLocal

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Online Bookstore API"}

@app.get("/books")
def get_books():

    db = SessionLocal()

    result = db.execute(text("SELECT * FROM Book"))

    books = result.fetchall()

    db.close()

    return {"books": [list(book) for book in books]}