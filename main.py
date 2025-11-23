from fastapi import FastAPI
from routes.products import router as products_router
from routes.carts import router as carts_router
from routes.orders import router as orders_router


app = FastAPI(title="Ecommerce Demo API - QA Assignment")


app.include_router(products_router)
app.include_router(carts_router)
app.include_router(orders_router)


@app.get("/")
def root():
    return {"message": "Ecommerce QA API. Visit /docs for interactive UI"}