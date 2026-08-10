from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models.category import CategoryModel
from models.product import ProductModel
from schemas.common import response


router = APIRouter(
    prefix="/categories",
    tags=["Categories"]
)


@router.delete("/{id}")
def delete_category(
    id: int,
    db: Session = Depends(get_db)
):
    category = db.query(CategoryModel).filter(
        CategoryModel.id == id
    ).first()

    if not category:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    # Kiểm tra category còn sản phẩm
    product = db.query(ProductModel).filter(
        ProductModel.category_id == id
    ).first()

    if product:
        raise HTTPException(
            status_code=400,
            detail="Cannot delete category because it contains products"
        )

    db.delete(category)
    db.commit()

    return response(
        200,
        "Xóa danh mục thành công",
        None
    )