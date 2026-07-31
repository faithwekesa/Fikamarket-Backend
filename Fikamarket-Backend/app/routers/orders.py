from fastapi import APIRouter, HTTPException, status
from typing import List
from app.schemas.orders import OrderCreate, OrderUpdate, OrderResponse
from app.repositories import orders as repo

router = APIRouter(prefix="/orders", tags=["Orders Operations"])

@router.post("/", response_model=OrderResponse, status_code=status.HTTP_201_CREATED)
def create_order(order: OrderCreate):
    new_id = repo.add_order(order)
    return repo.get_order_by_id(new_id)

@router.get("/", response_model=List[OrderResponse])
def read_all_orders():
    return repo.get_orders()

@router.get("/{order_id}", response_model=OrderResponse)
def read_order(order_id: int):
    result = repo.get_order_by_id(order_id)
    if not result:
        raise HTTPException(status_code=404, detail="Order not found")
    return result

@router.put("/{order_id}", response_model=OrderResponse)
def update_order(order_id: int, order: OrderUpdate):
    if not repo.get_order_by_id(order_id):
        raise HTTPException(status_code=404, detail="Order not found")
    return repo.edit_order(order_id, order)

@router.delete("/{order_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_order(order_id: int):
    if not repo.get_order_by_id(order_id):
        raise HTTPException(status_code=404, detail="Order not found")
    repo.remove_order(order_id)
