from fastapi import APIRouter, HTTPException, status
from typing import List
from app.schemas.location import LocationCreate, LocationResponse
from app.repositories import location as repo

router = APIRouter(prefix="/locations", tags=["Locations Operations"])

@router.post("/", response_model=LocationResponse, status_code=status.HTTP_201_CREATED)
def create_location(location: LocationCreate):
    new_id = repo.add_location(location)
    return repo.get_location_by_id(new_id)

@router.get("/", response_model=List[LocationResponse])
def read_all_locations():
    return repo.get_locations()

@router.get("/{location_id}", response_model=LocationResponse)
def read_location(location_id: int):
    result = repo.get_location_by_id(location_id)
    if not result:
        raise HTTPException(status_code=404, detail="Location not found")
    return result

@router.delete("/{location_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_location(location_id: int):
    if not repo.get_location_by_id(location_id):
        raise HTTPException(status_code=404, detail="Location not found")
    repo.remove_location(location_id)
