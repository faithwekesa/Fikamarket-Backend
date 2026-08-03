from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.repositories.sale_item import sale_item_repository
from app.repositories.sale import sale_repository
from app.repositories.product import product_repository
from app.schemas.sale_item import SaleItemCreate, SaleItemUpdate


def get_sale_item(db: Session, sale_item_id: int):
    item = sale_item_repository.get(db, sale_item_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Sale Item not found")
    return item


def list_sale_items(db: Session):
    return sale_item_repository.get_all(db)


def create_sale_item(db: Session, data: SaleItemCreate):
    if not sale_repository.get(db, data.sale_id):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Referenced Sale does not exist")
    if not product_repository.get(db, data.product_id):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Referenced Product does not exist")
    return sale_item_repository.create(db, data.model_dump())


def update_sale_item(db: Session, sale_item_id: int, data: SaleItemUpdate):
    item = get_sale_item(db, sale_item_id)
    update_dict = data.model_dump(exclude_unset=True)
    
    if "sale_id" in update_dict and not sale_repository.get(db, update_dict["sale_id"]):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Referenced Sale does not exist")
    if "product_id" in update_dict and not product_repository.get(db, update_dict["product_id"]):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Referenced Product does not exist")
        
    return sale_item_repository.update(db, item, update_dict)


def delete_sale_item(db: Session, sale_item_id: int):
    item = get_sale_item(db, sale_item_id)
    sale_item_repository.delete(db, item)
