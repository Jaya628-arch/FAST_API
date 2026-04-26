# -*- coding: utf-8 -*-
"""
Created on Sat Feb 21 10:01:15 2026

@author: JAYASAKTHI
"""
#C:\Users\JAYASAKTHI\Desktop\11-01-2026\FASTAPI\jaya\Scripts\activate.bat
#pip install sqlalchemy psycopg
#uvicorn FASTAPI:obj --reload
#python -m venv jaya
from fastapi import FastAPI,Depends
from models import Product2
from database import s1,engine
import database_models
from sqlalchemy.orm import Session
obj=FastAPI()
database_models.Base.metadata.create_all(bind=engine)
ji=Product2(id=1,name="laptop",description="mac laptop",price=90000.0,quantity=6)
print("ji",ji)
print(type(ji))



products=[Product2(id=1,name="laptop",description="mac laptop",price=90000.0,quantity=6),
          Product2(id=2,name="laptop",description="hp laptop",price=60000.0,quantity=4),
          Product2(id=3,name="mobile",description="samsung",price=30000.0,quantity=3)]


print("products",products)
print("products type",type(products))
for i in products:
    print("i",i)
    print("type",type(i))

"""

def get_db():
    
    db=s1()
    try:
        yield db
    finally:
        db.close()
    
          
          
def init__db():
    db=s1()
    count=db.query(database_models.Product1).count
    if count==0:
        for product in products:
            db.add(database_models.Product1(**product.model_dump()))
            print(database_models.Product1(**product.model_dump()))
            db.commit()
init__db()
    

@obj.get("/")
def greet():
    return "hello"

@obj.get("/products")
def get_products(db:Session = Depends(get_db)):
   # db=s1()
   # db.query()
   
   db_product=db.query(database_models.Product1).all()
   return db_product
    #return products
#my logic

@obj.get("/products/{id}")
def get_product_by_id(id:int):
    length_prod=len(products)
    if id<=(length_prod-1):
        return products[id-1]
    else:
        return "invalid id number"

    
#telusko logic   
@obj.get("/products/{id}/new")
def get_product_by_id1(id:int):
    for i in products:
        if i.id==id:
            return i
    return "product not found"

"""

@obj.get("/products/")
def get_all_products():
    return products


@obj.get("/products/{product_id}")
def get_product_by_id(product_id: int):
    for product in products:
        if product.id == product_id:
            return product
    return {"error": "Product not found"}

@obj.post("/products/")
def create_product(product: Product2):
    products.append(product)
    return {"message": "Product created successfully", "product": product}
    

@obj.post("/products")
def create_product(product7:Product2):
    products.append(product7)
    return product7,"product added successfully"


@obj.put("/products")
def update_product(id:int,product5:Product2):
    for i in range(len(products)):
        if products[i].id==id:
            products[i]=product5
            return "product added successfully"
    return "product not found"


@obj.delete("/products")
def delete_product(id:int):
    
    for i in range(len(products)):
        if products[i].id==id:
            products.pop(i)
            return "product deleted successfully",i
    return "product not found"


















    
        