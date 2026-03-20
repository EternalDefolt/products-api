from fastapi import FastAPI, HTTPException, status
from models import ProductCreate
from database import products_db, next_id

app = FastAPI(title="Products API")


@app.get("/")
def root():
    return {"message": "Products API is running"}


# создание продукта
@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate):
    global next_id

    new_product = {
        "id": next_id,
        "name": product.name,
        "price": product.price,
        "in_stock": product.in_stock,
    }
    products_db[next_id] = new_product
    next_id += 1
    return new_product


# список всех продуктов
@app.get("/products")
def get_products():
    return list(products_db.values())


# получение продукта по id
@app.get("/products/{product_id}")
def get_product(product_id: int):
    if product_id not in products_db:
        raise HTTPException(status_code=404, detail="Продукт не найден")
    return products_db[product_id]


# полная замена продукта
@app.put("/products/{product_id}")
def update_product(product_id: int, product: ProductCreate):
    if product_id not in products_db:
        raise HTTPException(status_code=404, detail="Продукт не найден")

    updated = {
        "id": product_id,
        "name": product.name,
        "price": product.price,
        "in_stock": product.in_stock,
    }
    products_db[product_id] = updated
    return updated


# удаление продукта
@app.delete("/products/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: int):
    if product_id not in products_db:
        raise HTTPException(status_code=404, detail="Продукт не найден")
    del products_db[product_id]
