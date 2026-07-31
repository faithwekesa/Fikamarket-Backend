from fastapi import APIRouter, HTTPException, status
from typing import List
from app.schemas.payment import PaymentCreate, PaymentResponse
from app.repositories import payment as repo

router = APIRouter(prefix="/payments", tags=["Payments Operations"])

@router.post("/", response_model=PaymentResponse, status_code=status.HTTP_201_CREATED)
def create_payment(payment: PaymentCreate):
    new_id = repo.add_payment(payment)
    return repo.get_payment_by_id(new_id)

@router.get("/", response_model=List[PaymentResponse])
def read_all_payments():
    return repo.get_payments()

@router.get("/{payment_id}", response_model=PaymentResponse)
def read_payment(payment_id: int):
    result = repo.get_payment_by_id(payment_id)
    if not result:
        raise HTTPException(status_code=404, detail="Payment not found")
    return result

@router.delete("/{payment_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_payment(payment_id: int):
    if not repo.get_payment_by_id(payment_id):
        raise HTTPException(status_code=404, detail="Payment not found")
    repo.remove_payment(payment_id)
