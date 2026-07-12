from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from models import Product
from schemas import ProductCreate, ProductUpdate


def get_all_products(db: Session):
    return db.query(Product).all()


def get_product_by_id(product_id: int, db: Session):
    product = db.query(Product).filter(Product.id == product_id).first()

    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )

    return product


def create_product(data: ProductCreate, db: Session):
    product = Product(
        name=data.name,
        price=data.price
    )

    db.add(product)
    db.commit()
    db.refresh(product)

    return product


def update_product(
    product_id: int,
    data: ProductUpdate,
    db: Session
):
    product = get_product_by_id(product_id, db)

    product.name = data.name
    product.price = data.price

    db.commit()
    db.refresh(product)

    return product


def delete_product(product_id: int, db: Session):
    product = get_product_by_id(product_id, db)

    db.delete(product)
    db.commit()

    return {
        "message": "Delete successfully"
    }