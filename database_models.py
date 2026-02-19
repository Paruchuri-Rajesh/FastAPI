from sqlalchemy import Column, column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base

Base=declarative_base()

class Product(Base):
    __tablename__ = "books"

    title= Column(String, primary_key=True, index=True)
    author= Column(String, index=True)