from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.repositories.receipt import receipt_repository
from app.repositories.sale import sale_repository
from app.schemas.receipt import ReceiptCreate, ReceiptUpdate


def get_receipt(db: Session, receipt_id: int):
    receipt = receipt_repository.get(db, receipt_id)
    if not receipt:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Receipt not found")
    return receipt


def list_receipts(db: Session):
    return receipt_repository.get_all(db)


def create_receipt(db: Session, data: ReceiptCreate):
    if not sale_repository.get(db, data.sale_id):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Referenced Sale does not exist")
    return receipt_repository.create(db, data.model_dump())


def update_receipt(db: Session, receipt_id: int, data: ReceiptUpdate):
    receipt = get_receipt(db, receipt_id)
    update_dict = data.model_dump(exclude_unset=True)
    
    if "sale_id" in update_dict and not sale_repository.get(db, update_dict["sale_id"]):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Referenced Sale does not exist")
        
    return receipt_repository.update(db, receipt, update_dict)


def delete_receipt(db: Session, receipt_id: int):
    receipt = get_receipt(db, receipt_id)
    receipt_repository.delete(db, receipt)
