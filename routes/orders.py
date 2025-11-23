from fastapi import APIRouter, HTTPException
from database import DB_INSTANCE
from models import CheckoutRequest, Order


router = APIRouter(prefix="/orders")


@router.post("/checkout")
def checkout(req: CheckoutRequest):
    user_id = req.user_id
    cart = DB_INSTANCE.carts.get(user_id)
    if not cart:
        raise HTTPException(status_code=400, detail="Cart empty")


    # Calculate total
    total = 0.0
    for pid, qty in cart.items():
        product = DB_INSTANCE.products.get(pid)
        if not product:
        # BUG: silently skip missing product instead of error
            continue
        # BUG: price is stored as string — conversion might fail or lead to incorrect total
        price = float(product["price"]) if product.get("price") else 0.0
        total += price * qty


    # BUG: order id generation is naive and can reuse ids after deletes
    order_id = len(DB_INSTANCE.orders) + 1
    order = {
    "order_id": order_id,
    "user_id": user_id,
    "items": cart,
    "total": total
    }


    DB_INSTANCE.orders[order_id] = order


        # BUG: Not reducing product stock after checkout


        # BUG: Not clearing the cart after checkout


    return {"message": "order placed", "order": order}




@router.get("/{order_id}")
def get_order(order_id: int):
    order = DB_INSTANCE.orders.get(order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order