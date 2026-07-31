from fastapi import APIRouter, HTTPException, status
from typing import List
from app.schemas.collection_point import CollectionPointCreate, CollectionPointResponse
from app.repositories import collection_point as repo

router = APIRouter(prefix="/collection-points", tags=["Collection Points Operations"])

@router.post("/", response_model=CollectionPointResponse, status_code=status.HTTP_201_CREATED)
def create_cp(cp: CollectionPointCreate):
    new_id = repo.add_collection_point(cp)
    return repo.get_collection_point_by_id(new_id)

@router.get("/", response_model=List[CollectionPointResponse])
def read_all_cps():
    return repo.get_collection_points()

@router.get("/{cp_id}", response_model=CollectionPointResponse)
def read_cp(cp_id: int):
    result = repo.get_collection_point_by_id(cp_id)
    if not result:
        raise HTTPException(status_code=404, detail="Collection point not found")
    return result

@router.delete("/{cp_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_cp(cp_id: int):
    if not repo.get_collection_point_by_id(cp_id):
        raise HTTPException(status_code=404, detail="Collection point not found")
    repo.remove_collection_point(cp_id)
