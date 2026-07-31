from pydantic import BaseModel

class PaymentCreate(BaseModel):
    order_id: int
    amount_paid: float
    payment_method: str
    payment_status: str
    transaction_reference: str

class PaymentResponse(PaymentCreate):
    payment_id: int
    payment_date: str
