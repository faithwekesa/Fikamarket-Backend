from decimal import Decimal
from datetime import datetime
from pydantic import BaseModel, ConfigDict
from app.schemas.sale_item import SaleItemRead

class SaleBase(BaseModel):
    customer_id: int
    user_id: int
    subtotal: Decimal
    tax_amount: Decimal
    discount_amount: Decimal
    total_amount: Decimal
    status: str

class SaleCreate(SaleBase):
    pass

class SaleUpdate(BaseModel):
    customer_id: int | None = None
    user_id: int | None = None
    subtotal: Decimal | None = None
    tax_amount: Decimal | None = None
    discount_amount: Decimal | None = None
    total_amount: Decimal | None = None
    status: str | None = None

class SaleRead(SaleBase):
    model_config = ConfigDict(from_attributes=True)

    sale_id: int
    sale_date: datetime
    sale_items: list[SaleItemRead] = []
