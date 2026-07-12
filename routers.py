from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from database import get_db
from schemas import (
    ProductCreate,
    ProductUpdate,
    ProductResponse
)
from services import (
    get_all_products,
    get_product_by_id,
    create_product,
    update_product,
    delete_product
)

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


@router.get(
    "",
    response_model=list[ProductResponse]
)
def get_products(db: Session = Depends(get_db)):
    return get_all_products(db)


@router.get(
    "/{product_id}",
    response_model=ProductResponse
)
def get_product(
    product_id: int,
    db: Session = Depends(get_db)
):
    return get_product_by_id(product_id, db)


@router.post(
    "",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED
)
def add_product(
    data: ProductCreate,
    db: Session = Depends(get_db)
):
    return create_product(data, db)


@router.put(
    "/{product_id}",
    response_model=ProductResponse
)
def edit_product(
    product_id: int,
    data: ProductUpdate,
    db: Session = Depends(get_db)
):
    return update_product(product_id, data, db)


@router.delete(
    "/{product_id}",
    status_code=status.HTTP_200_OK
)
def remove_product(
    product_id: int,
    db: Session = Depends(get_db)
):
    return delete_product(product_id, db)