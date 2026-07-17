from pydantic import BaseModel
from typing import Optional

class ProduceListing(BaseModel):
    listing_id: Optional[int] = None
    farmer_id: int
    produce_name: int
    quantity: float
    unit_price: float
    date_listed: Optional[str] = None
    status: str

class CartItem(BaseModel):
    cart_item_id: Optional[int] = None
    cart_id: int
    listing_id: int
    quantity: int
    added_price: float
    date_added: Optional[str] = None

class Payment(BaseModel):
    payment_id: Optional[int] = None
    buyer_id: int
    amount_paid: float
    payment_method: str
    payment_status: str
    transaction_reference: str
    payment_date: Optional[str] = None

class Order(BaseModel):
    order_id: Optional[int] = None
    buyer_id: int
    payment_id: int
    collection_point_id: int
    total_amount: float
    order_status: str
    order_at: Optional[str] = None

class OrderItem(BaseModel):
    order_item_id: Optional[int] = None
    order_id: int
    listing_id: int
    final_quantity: float
    final_price_paid: float
