from pydantic import BaseModel
from typing import Optional

class BuyerCreate(BaseModel):
    buyer_type: str
    first_name: str
    last_name: str
    company_name: Optional[str] = None
    contact_person_name: str
    phone_number: str
    password_hash: str

class BuyerUpdate(BaseModel):
    buyer_type: str
    first_name: str
    last_name: str
    company_name: Optional[str] = None
    contact_person_name: str
    phone_number: str

class BuyerResponse(BaseModel):
    buyer_id: int
    buyer_type: str
    first_name: str
    last_name: str
    company_name: Optional[str] = None
    contact_person_name: str
    phone_number: str
    created_at: str
