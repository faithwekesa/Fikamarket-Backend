from decimal import Decimal
from datetime import datetime
from pydantic import BaseModel, ConfigDict

class ProductBase(BaseModel):
    sku: str
    name: str
    description: str | None = None
    cost_price: Decimal
    retail_price: Decimal
    stock_quantity: Decimal = Decimal("0.00")
    low_stock_alert: int
    category_id: int
    supplier_id: int | None = None

class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseModel):
    sku: str | None = None
    name: str | None = None
    description: str | None = None
    cost_price: Decimal | None = None
    retail_price: Decimal | None = None
    stock_quantity: Decimal | None = None
    low_stock_alert: int | None = None
    category_id: int | None = None
    supplier_id: int | None = None

class ProductRead(ProductBase):
    model_config = ConfigDict(from_attributes=True)

    product_id: int
    created_at: datetime
