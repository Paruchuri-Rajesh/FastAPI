from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://postgres:Rajesh%409908@localhost:5432/bookstore"

engine = create_engine(DATABASE_URL)

session= sessionmaker(autocommit=False, autoflush=False, bind=engine)

 