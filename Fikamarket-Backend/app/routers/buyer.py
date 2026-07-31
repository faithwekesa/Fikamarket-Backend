from fastapi import APIRouter, HTTPException, status
from typing import List
from app.schemas.buyer import BuyerCreate, BuyerUpdate, BuyerResponse
from app.repositories import buyer as repo

router = APIRouter(prefix="/buyers", tags=["Buyers Operations"])

@router.post("/", response_model=BuyerResponse, status_code=status.HTTP_201_CREATED)
def create_buyer(buyer: BuyerCreate):
    new_id = repo.add_buyer(buyer)
    return repo.get_buyer_by_id(new_id)

@router.get("/", response_model=List[BuyerResponse])
def read_all_buyers():
    return repo.get_buyers()

@router.get("/{buyer_id}", response_model=BuyerResponse)
def read_buyer(buyer_id: int):
    result = repo.get_buyer_by_id(buyer_id)
    if not result:
        raise HTTPException(status_code=404, detail="Buyer not found")
    return result

@router.put("/{buyer_id}", response_model=BuyerResponse)
def update_buyer(buyer_id: int, buyer: BuyerUpdate):
    if not repo.get_buyer_by_id(buyer_id):
        raise HTTPException(status_code=404, detail="Buyer not found")
    return repo.edit_buyer(buyer_id, buyer)

@router.delete("/{buyer_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_buyer(buyer_id: int):
    if not repo.get_buyer_by_id(buyer_id):
        raise HTTPException(status_code=404, detail="Buyer not found")
    repo.remove_buyer(buyer_id)
