from fastapi import FastAPI

from database import engine, Base

from model.category import CategoryModel
from model.product import ProductModel
from model.order import OrderModel
from model.order_item import OrderItemModel

from router.product import router as product_router
from router.order import router as order_router
from router.category import router as category_router


app = FastAPI(
    title="E-commerce Management API",
    description="API quản lý thương mại điện tử",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

app.include_router(product_router)
app.include_router(order_router)
app.include_router(category_router)


@app.get("/")
def root():
    return {
        "message": "chạy thành công"
    }