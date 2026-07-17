from pydantic import BaseModel
from typing import Optional

class Farmer(BaseModel):
    farmer_id: Optional[int] = None
    location_id: int
    first_name: str
    last_name: str
    national_id: int
    phone_number: str
    registration_date: Optional[str] = None

class Notification(BaseModel):
    notification_id: Optional[int] = None
    farmer_id: Optional[int] = None
    buyer_id: Optional[int] = None
    trigger_event: str
    message: str
    date_sent: Optional[str] = None
    status: str
