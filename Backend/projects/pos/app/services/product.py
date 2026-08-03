from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.repositories.product import product_repository
from app.repositories.category import category_repository
from app.repositories.supplier import supplier_repository
from app.schemas.product import ProductCreate, ProductUpdate


def get_product(db: Session, product_id: int):
    product = product_repository.get(db, product_id)
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    return product


def list_products(db: Session):
    return product_repository.get_all(db)


def create_product(db: Session, data: ProductCreate):
    if not category_repository.get(db, data.category_id):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Referenced Category does not exist")
    if data.supplier_id and not supplier_repository.get(db, data.supplier_id):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Referenced Supplier does not exist")
    return product_repository.create(db, data.model_dump())


def update_product(db: Session, product_id: int, data: ProductUpdate):
    product = get_product(db, product_id)
    update_dict = data.model_dump(exclude_unset=True)
    
    if "category_id" in update_dict and not category_repository.get(db, update_dict["category_id"]):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Referenced Category does not exist")
    if "supplier_id" in update_dict and update_dict["supplier_id"] and not supplier_repository.get(db, update_dict["supplier_id"]):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Referenced Supplier does not exist")
        
    return product_repository.update(db, product, update_dict)


def delete_product(db: Session, product_id: int):
    product = get_product(db, product_id)
    product_repository.delete(db, product)
