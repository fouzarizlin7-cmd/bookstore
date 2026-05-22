from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Book(Base):
    __tablename__ = "Book"

    book_id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100))
    genre = Column(String(50))
    price = Column(Float)
    stock = Column(Integer)