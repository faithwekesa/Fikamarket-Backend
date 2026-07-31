from pydantic import BaseModel

class CollectionPointCreate(BaseModel):
    location_id: int
    farmer_id: int
    collection_point_name: str

class CollectionPointResponse(CollectionPointCreate):
    collection_point_id: int
    created_at: str
