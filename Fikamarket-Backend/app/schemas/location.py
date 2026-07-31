from pydantic import BaseModel
from typing import Dict, Any

class LocationCreate(BaseModel):
    user_id: int
    latitude: float
    longitude: float
    location_iq_json_output: Dict[str, Any]

class LocationResponse(BaseModel):
    location_id: int
    user_id: int
    latitude: float
    longitude: float
    location_iq_json_output: Dict[str, Any]
