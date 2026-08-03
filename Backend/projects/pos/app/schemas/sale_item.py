from decimal import Decimal
from pydantic import BaseModel, ConfigDict

class SaleItemBase(BaseModel):
    product_id: int
    quantity: int
    unit_price: Decimal
    total_price: Decimal

class SaleItemCreate(SaleItemBase):
    pass

class SaleItemUpdate(BaseModel):
    product_id: int | None = None
    quantity: int | None = None
    unit_price: Decimal | None = None
    total_price: Decimal | None = None

class SaleItemRead(SaleItemBase):
    model_config = ConfigDict(from_attributes=True)

    sale_item_id: int
    sale_id: int
