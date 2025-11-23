from pydantic import BaseModel
from typing import Optional


class ProductCreate(BaseModel):
    name: str
    price: str # BUG: price should be numeric, but purposely string here
    stock: int


class Product(ProductCreate):
    id: int


class AddToCart(BaseModel):
    product_id: int
    quantity: int


class CheckoutRequest(BaseModel):
    user_id: int


class Order(BaseModel):
    order_id: int
    user_id: int
    items: dict
    total: float