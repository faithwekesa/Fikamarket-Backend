from pydantic import BaseModel
from typing import Optional

class Location(BaseModel):
    location_id: Optional[int] = None
    province: str
    district: str
    village: str
    latitude: float
    longitude: float
    location_type: str

class CollectionPoint(BaseModel):
    collection_point_id: Optional[int] = None
    location_id: int
    name: str
