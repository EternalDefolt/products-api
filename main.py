from typing import Optional
from fastapi import FastAPI, HTTPException, Query, status
from models import ProductCreate, ProductResponse
from database import products_db, next_id

app = FastAPI(title="Products API")


@app.get("/")
def root():
    return {"message": "Products API is running"}


# создание продукта
@app.post("/products", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate):
    global next_id

    # проверяем что имя уникальное
    for p in products_db.values():
        if p["name"] == product.name:
            raise HTTPException(status_code=400, detail="Продукт с таким именем уже существует")

    new_product = {
        "id": next_id,
        "name": product.name,
        "price": product.price,
        "in_stock": product.in_stock,
    }
    products_db[next_id] = new_product
    next_id += 1
    return new_product


# список продуктов с фильтрами по цене
@app.get("/products", response_model=list[ProductResponse])
def get_products(
    min_price: Optional[int] = Query(None, ge=0),
    max_price: Optional[int] = Query(None, ge=0),
    in_stock: Optional[bool] = Query(None),
):
    # min_price не может быть больше max_price
    if min_price is not None and max_price is not None and min_price > max_price:
        raise HTTPException(status_code=400, detail="min_price не может быть больше max_price")

    result = list(products_db.values())

    if min_price is not None:
        result = [p for p in result if p["price"] >= min_price]
    if max_price is not None:
        result = [p for p in result if p["price"] <= max_price]
    if in_stock is not None:
        result = [p for p in result if p["in_stock"] == in_stock]

    return result


# получение продукта по id
@app.get("/products/{product_id}", response_model=ProductResponse)
def get_product(product_id: int):
    if product_id not in products_db:
        raise HTTPException(status_code=404, detail="Продукт не найден")
    return products_db[product_id]


# полная замена продукта
@app.put("/products/{product_id}", response_model=ProductResponse)
def update_product(product_id: int, product: ProductCreate):
    if product_id not in products_db:
        raise HTTPException(status_code=404, detail="Продукт не найден")

    # проверяем уникальность имени (исключая текущий продукт)
    for pid, p in products_db.items():
        if p["name"] == product.name and pid != product_id:
            raise HTTPException(status_code=400, detail="Продукт с таким именем уже существует")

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
