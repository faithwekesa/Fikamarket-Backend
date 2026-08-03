from datetime import datetime
from pydantic import BaseModel, ConfigDict

class ReceiptBase(BaseModel):
    receipt_number: str
    sale_id: int
    delivery_method: str

class ReceiptCreate(ReceiptBase):
    pass

class ReceiptUpdate(BaseModel):
    receipt_number: str | None = None
    sale_id: int | None = None
    delivery_method: str | None = None

class ReceiptRead(ReceiptBase):
    model_config = ConfigDict(from_attributes=True)

    receipt_id: int
    issued_at: datetime
