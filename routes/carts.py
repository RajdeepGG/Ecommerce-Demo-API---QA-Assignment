from fastapi import APIRouter, HTTPException
from database import DB_INSTANCE
from models import AddToCart


router = APIRouter(prefix="/carts")


@router.post("/add")
def add_to_cart(payload: AddToCart, user_id: int = 1):
    # BUG: user_id is hardcoded default (no auth) and optional param; tests must pass user_id query param
    product = DB_INSTANCE.products.get(payload.product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    # BUG: does not validate stock (allow adding more than available)
    cart = DB_INSTANCE.carts.get(user_id, {})
    cart[payload.product_id] = cart.get(payload.product_id, 0) + payload.quantity
    DB_INSTANCE.carts[user_id] = cart
    return {"message": "added", "cart": cart}




@router.get("/{user_id}")
def get_cart(user_id: int):
# BUG: returns reference to internal dict (mutable)
    return DB_INSTANCE.carts.get(user_id, {})