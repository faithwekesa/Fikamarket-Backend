from pydantic import BaseModel

class OrderCreate(BaseModel):
    buyer_id: int
    collection_point_id: int
    listing_id: int
    total_amount: float
    order_status: str
    date_of_collection: str

class OrderUpdate(BaseModel):
    order_status: str
    date_of_collection: str

class OrderResponse(OrderCreate):
    order_id: int
    order_at: str
