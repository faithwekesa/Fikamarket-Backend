from pydantic import BaseModel
from typing import Optional

class Buyer(BaseModel):
    buyer_id: Optional[int] = None
    location_id: int
    company_name: Optional[str] = None
    first_name: str
    last_name: str
    email: str
    phone_number: str
    password: str
    registration_date: Optional[str] = None

class Cart(BaseModel):
    cart_id: Optional[int] = None
    buyer_id: int
    created_at: Optional[str] = None
    updated_at: Optional[str] = None
    cart_status: str
