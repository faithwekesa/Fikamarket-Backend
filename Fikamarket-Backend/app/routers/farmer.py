from fastapi import APIRouter, HTTPException, status
from typing import List
from app.schemas.farmer import FarmerCreate, FarmerUpdate, FarmerResponse
from app.repositories import farmer as repo

router = APIRouter(prefix="/farmers", tags=["Farmers Operations"])

@router.post("/", response_model=FarmerResponse, status_code=status.HTTP_201_CREATED)
def create_farmer(farmer: FarmerCreate):
    new_id = repo.add_farmer(farmer)
    return repo.get_farmer_by_id(new_id)

@router.get("/", response_model=List[FarmerResponse])
def read_all_farmers():
    return repo.get_farmers()

@router.get("/{farmer_id}", response_model=FarmerResponse)
def read_farmer(farmer_id: int):
    result = repo.get_farmer_by_id(farmer_id)
    if not result:
        raise HTTPException(status_code=404, detail="Farmer not found")
    return result

@router.put("/{farmer_id}", response_model=FarmerResponse)
def update_farmer(farmer_id: int, farmer: FarmerUpdate):
    if not repo.get_farmer_by_id(farmer_id):
        raise HTTPException(status_code=404, detail="Farmer not found")
    return repo.edit_farmer(farmer_id, farmer)

@router.delete("/{farmer_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_farmer(farmer_id: int):
    if not repo.get_farmer_by_id(farmer_id):
        raise HTTPException(status_code=404, detail="Farmer not found")
    repo.remove_farmer(farmer_id)
