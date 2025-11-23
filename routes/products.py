from fastapi import APIRouter, HTTPException
from database import DB_INSTANCE
from models import ProductCreate, Product

router = APIRouter(prefix="/products")

@router.post("/", response_model=Product)
def create_product(payload: ProductCreate):
    new_id = len(DB_INSTANCE.products) + 1
    product = {
        "id": new_id,
        "name": payload.name,
        "price": payload.price,  # BUG: stored as string
        "stock": payload.stock
    }
    DB_INSTANCE.products[new_id] = product
    return product

@router.get("/")
def list_products():
    return DB_INSTANCE.products  # BUG: returns dict, no pagination

@router.delete("/{product_id}")
def delete_product(product_id: int):
    if product_id not in DB_INSTANCE.products:
        raise HTTPException(status_code=404, detail="Product not found")
    del DB_INSTANCE.products[product_id]
    return {"message": "deleted"}
