from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.repositories.payment import payment_repository
from app.repositories.sale import sale_repository
from app.schemas.payment import PaymentCreate, PaymentUpdate


def get_payment(db: Session, payment_id: int):
    payment = payment_repository.get(db, payment_id)
    if not payment:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Payment record not found")
    return payment


def list_payments(db: Session):
    return payment_repository.get_all(db)


def create_payment(db: Session, data: PaymentCreate):
    if not sale_repository.get(db, data.sale_id):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Referenced Sale does not exist")
    return payment_repository.create(db, data.model_dump())


def update_payment(db: Session, payment_id: int, data: PaymentUpdate):
    payment = get_payment(db, payment_id)
    update_dict = data.model_dump(exclude_unset=True)
    
    if "sale_id" in update_dict and not sale_repository.get(db, update_dict["sale_id"]):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Referenced Sale does not exist")
        
    return payment_repository.update(db, payment, update_dict)


def delete_payment(db: Session, payment_id: int):
    payment = get_payment(db, payment_id)
    payment_repository.delete(db, payment)
