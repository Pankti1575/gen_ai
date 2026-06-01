from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

products = []


class Product(BaseModel):
    id: int
    name: str
    price: float


@app.post("/products/")
def create_product(product: Product):
    products.append(product.dict())

    return {
        "msg": "Product added successfully",
        "data": products
    }


@app.get("/products/")
def get_products():
    return {
        "msg": "Products retrieved successfully",
        "data": products
    }