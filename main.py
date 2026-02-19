from fastapi import FastAPI,Depends
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import session,engine
import database_models
from sqlalchemy.orm import Session 
app=FastAPI()

@app.get("/")
def greet():
    return "Welcome to My demo-Rajesh"

app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
database_models.Base.metadata.create_all(bind=engine)

products=[
    Product(title="Money mind",author="Rajesh Paruchuri"),
    Product(title="Think like a monk",author="Jay Shetty")]

def get_db():
    db=session()
    try :
        yield db
    finally:
        db.close()


@app.get("/products")
def get_all_products(db:Session =Depends(get_db)):
    return db.query(database_models.Product).all()


@app.get("/products/{book_title}")
def get_product_by_title(book_title:str, db:Session =Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.title == book_title).first()
    if db_product:
        return db_product
    return {"error": "Product not found"}


@app.post("/products")
def add_product(product:Product, db:Session =Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/products/{book_title}")
def update_product(book_title:str, updated_product:Product, db:Session =Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.title == book_title).first()
    if db_product:
        for key, value in updated_product.model_dump().items():
            setattr(db_product, key, value)
        db.commit()
        return db_product 
    return {"error": " Product not found"}

    return product

@app.delete("/products")
def delete_product(book_title:str, db:Session =Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.title == book_title).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return db_product
    return {"error": "Product not found"}


def init_db ():
    db=session() #create a new database session
    count=db.query(database_models.Product).count() #check if there are any products in the database
    if count == 0: #if there are no products, add the initial products to
        for product in products:
            db.add(database_models.Product(**product.model_dump())) #**product.model_dump() converts the Pydantic model to a dictionary
        db.commit() #commit the changes to the database



init_db()