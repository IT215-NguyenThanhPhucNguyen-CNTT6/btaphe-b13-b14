from pydantic import BaseModel, Field
from typing import List
from datetime import datetime


class OrderItemCreate(BaseModel):
    product_id: int

    quantity: int = Field(
        gt=0
    )


class OrderCreate(BaseModel):
    customer_name: str = Field(
        min_length=1,
        max_length=100
    )

    items: List[OrderItemCreate] = Field(
        min_length=1
    )


class OrderItemResponse(BaseModel):
    product_id: int
    product_name: str
    quantity: int
    unit_price: float
    subtotal: float


class OrderResponse(BaseModel):
    id: int
    order_code: str
    customer_name: str
    total_amount: float
    status: str
    created_at: datetime
    items: List[OrderItemResponse]