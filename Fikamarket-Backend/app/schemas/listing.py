from pydantic import BaseModel

class ListingCreate(BaseModel):
    farmer_id: int
    collection_point_id: int
    produce_name: str
    quantity: float
    unit_of_measurement: str
    unit_price: float
    status: str

class ListingUpdate(BaseModel):
    produce_name: str
    quantity: float
    unit_of_measurement: str
    unit_price: float
    status: str

class ListingResponse(BaseModel):
    listing_id: int
    farmer_id: int
    collection_point_id: int
    produce_name: str
    quantity: float
    unit_of_measurement: str
    unit_price: float
    date_listed: str
    status: str
