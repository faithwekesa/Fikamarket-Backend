from fastapi import APIRouter, status
from typing import List
from app.schemas.location import Location, CollectionPoint
from app.repositories import location as repo

router = APIRouter(prefix="/locations", tags=["locations"])

@router.post("/")
def register_location(location: Location):
    generated_id = repo.add_location(
        location.province, location.district, location.village, 
        location.latitude, location.longitude, location.location_type
    )
    location.location_id = generated_id
    return {"message": "Location registered successfully", "location": location}

@router.get("/")
def list_locations():
    courses = repo.get_locations()
    return [Location(**dict(row)) for row in courses]

@router.post("/collection-points")
def register_collection_point(cp: CollectionPoint):
    generated_id = repo.add_collection_point(cp.location_id, cp.name)
    cp.collection_point_id = generated_id
    return {"message": "Collection point registered successfully", "collection_point": cp}
