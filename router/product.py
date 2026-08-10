from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from model.product import ProductModel
from model.category import CategoryModel
from schema.product import ProductCreate, ProductUpdate
from schema.respone import response


router = APIRouter(
    prefix="/products",
    tags=["Products"]
)

@router.get("/")
def get_products(
    category_id: int = None,
    search: str = None,
    db: Session = Depends(get_db)
):
    query = db.query(ProductModel)

    if category_id is not None:
        query = query.filter(
            ProductModel.category_id == category_id
        )

    if search:
        query = query.filter(
            ProductModel.name.ilike(f"%{search}%")
        )

    products = query.all()

    data = []

    for product in products:
        data.append({
            "id": product.id,
            "product_code": product.product_code,
            "name": product.name,
            "price": product.price,
            "stock_quantity": product.stock_quantity,
            "category": {
                "id": product.category.id,
                "name": product.category.name
            }
        })

    return response(
        200,
        "Lấy danh sách sản phẩm thành công",
        data
    )

@router.post("/")
def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db)
):
    category = db.query(CategoryModel).filter(
        CategoryModel.id == product.category_id
    ).first()

    if not category:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    existing_product = db.query(ProductModel).filter(
        ProductModel.product_code == product.product_code
    ).first()

    if existing_product:
        raise HTTPException(
            status_code=400,
            detail="Product code already exists"
        )

    new_product = ProductModel(
        product_code=product.product_code,
        name=product.name,
        price=product.price,
        stock_quantity=product.stock_quantity,
        category_id=product.category_id
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return response(
        201,
        "Thêm sản phẩm thành công",
        {
            "id": new_product.id,
            "product_code": new_product.product_code,
            "name": new_product.name,
            "price": new_product.price,
            "stock_quantity": new_product.stock_quantity,
            "category_id": new_product.category_id
        }
    )

@router.put("/{id}")
def update_product(
    id: int,
    product: ProductUpdate,
    db: Session = Depends(get_db)
):
    existing_product = db.query(ProductModel).filter(
        ProductModel.id == id
    ).first()

    if not existing_product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    if product.price is not None:
        existing_product.price = product.price

    if product.stock_quantity is not None:
        existing_product.stock_quantity = product.stock_quantity

    db.commit()
    db.refresh(existing_product)

    return response(
        200,
        "Cập nhật sản phẩm thành công",
        {
            "id": existing_product.id,
            "product_code": existing_product.product_code,
            "name": existing_product.name,
            "price": existing_product.price,
            "stock_quantity": existing_product.stock_quantity,
            "category_id": existing_product.category_id
        }
    )