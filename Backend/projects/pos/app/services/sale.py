from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.repositories.sale import sale_repository
from app.repositories.customer import customer_repository
from app.repositories.user import user_repository
from app.schemas.sale import SaleCreate, SaleUpdate


def get_sale(db: Session, sale_id: int):
    sale = sale_repository.get(db, sale_id)
    if not sale:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Sale not found")
    return sale


def list_sales(db: Session):
    return sale_repository.get_all(db)


def create_sale(db: Session, data: SaleCreate):
    if not customer_repository.get(db, data.customer_id):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Referenced Customer does not exist")
    if not user_repository.get(db, data.user_id):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Referenced User does not exist")
    return sale_repository.create(db, data.model_dump())


def update_sale(db: Session, sale_id: int, data: SaleUpdate):
    sale = get_sale(db, sale_id)
    update_dict = data.model_dump(exclude_unset=True)
    
    if "customer_id" in update_dict and not customer_repository.get(db, update_dict["customer_id"]):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Referenced Customer does not exist")
    if "user_id" in update_dict and not user_repository.get(db, update_dict["user_id"]):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Referenced User does not exist")
        
    return sale_repository.update(db, sale, update_dict)


def delete_sale(db: Session, sale_id: int):
    sale = get_sale(db, sale_id)
    sale_repository.delete(db, sale)
