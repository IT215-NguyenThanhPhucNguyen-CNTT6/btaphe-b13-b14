from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from model.order import OrderModel
from model.order_item import OrderItemModel
from model.product import ProductModel
from schema.order import OrderCreate
from schema.respone import response


router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)

@router.post("/")
def create_order(
    order_data: OrderCreate,
    db: Session = Depends(get_db)
):
    try:

        new_order = OrderModel(
            order_code="TEMP",
            customer_name=order_data.customer_name,
            total_amount=0,
            status="PENDING"
        )

        db.add(new_order)
        db.flush()
        new_order.order_code = f"ORD{new_order.id:04d}"
        total_amount = 0


        for item in order_data.items:

            product = db.query(ProductModel).filter(
                ProductModel.id == item.product_id
            ).first()

            if not product:
                raise HTTPException(
                    status_code=404,
                    detail=f"Product {item.product_id} not found"
                )

            if product.stock_quantity < item.quantity:

                raise HTTPException(
                    status_code=400,
                    detail=(
                        f"Out of Stock: "
                        f"{product.name}"
                    )
                )

            unit_price = product.price

            subtotal = unit_price * item.quantity

            total_amount += subtotal
            product.stock_quantity -= item.quantity

            order_item = OrderItemModel(
                order_id=new_order.id,
                product_id=product.id,
                quantity=item.quantity,
                unit_price=unit_price
            )

            db.add(order_item)

        new_order.total_amount = total_amount

        db.commit()
        db.refresh(new_order)
        return response(
            201,
            "Tạo đơn hàng thành công",
            {
                "id": new_order.id,
                "order_code": new_order.order_code,
                "customer_name": new_order.customer_name,
                "total_amount": new_order.total_amount,
                "status": new_order.status
            }
        )

    except HTTPException:
        db.rollback()
        raise

    except Exception as e:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

@router.get("/{id}")
def get_order(
    id: int,
    db: Session = Depends(get_db)
):
    order = db.query(OrderModel).filter(
        OrderModel.id == id
    ).first()

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    items = []

    for item in order.items:

        subtotal = (
            item.quantity *
            item.unit_price
        )

        items.append({
            "product_id": item.product_id,
            "product_name": item.product.name,
            "quantity": item.quantity,
            "unit_price": item.unit_price,
            "subtotal": subtotal
        })

    data = {
        "id": order.id,
        "order_code": order.order_code,
        "customer_name": order.customer_name,
        "total_amount": order.total_amount,
        "status": order.status,
        "created_at": order.created_at,
        "items": items
    }

    return response(
        200,
        "Lấy chi tiết đơn hàng thành công",
        data
    )