from pydantic import BaseModel
from typing import Optional

class NotificationCreate(BaseModel):
    user_id: int
    order_id: Optional[int] = None
    trigger_event: str
    message: str
    status: str

class NotificationResponse(NotificationCreate):
    notification_id: int
    date_sent: str
