from fastapi import APIRouter, HTTPException, status
from typing import List
from app.schemas.listing import ListingCreate, ListingUpdate, ListingResponse
from app.repositories import listing as repo

router = APIRouter(prefix="/listings", tags=["Listings Operations"])

@router.post("/", response_model=ListingResponse, status_code=status.HTTP_201_CREATED)
def create_listing(listing: ListingCreate):
    new_id = repo.add_listing(listing)
    return repo.get_listing_by_id(new_id)

@router.get("/", response_model=List[ListingResponse])
def read_all_listings():
    return repo.get_listings()

@router.get("/{listing_id}", response_model=ListingResponse)
def read_listing(listing_id: int):
    result = repo.get_listing_by_id(listing_id)
    if not result:
        raise HTTPException(status_code=404, detail="Listing not found")
    return result

@router.put("/{listing_id}", response_model=ListingResponse)
def update_listing(listing_id: int, listing: ListingUpdate):
    if not repo.get_listing_by_id(listing_id):
        raise HTTPException(status_code=404, detail="Listing not found")
    return repo.edit_listing(listing_id, listing)

@router.delete("/{listing_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_listing(listing_id: int):
    if not repo.get_listing_by_id(listing_id):
        raise HTTPException(status_code=404, detail="Listing not found")
    repo.remove_listing(listing_id)
