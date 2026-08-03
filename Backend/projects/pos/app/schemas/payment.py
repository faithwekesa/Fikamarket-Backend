from decimal import Decimal
from datetime import datetime
from pydantic import BaseModel, ConfigDict

class PaymentBase(BaseModel):
    sale_id: int
    payment_method: str
    amount_paid: Decimal
    transaction_ref: str

class PaymentCreate(PaymentBase):
    pass

class PaymentUpdate(BaseModel):
    sale_id: int | None = None
    payment_method: str | None = None
    amount_paid: Decimal | None = None
    transaction_ref: str | None = None

class PaymentRead(PaymentBase):
    model_config = ConfigDict(from_attributes=True)

    payment_id: int
    payment_date: datetime
