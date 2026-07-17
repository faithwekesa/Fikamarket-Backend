from fastapi import APIRouter, status
from typing import List
from app.schemas.buyer import Buyer, Cart
from app.repositories import buyer as repo

router = APIRouter(prefix="/buyers", tags=["buyers"])

@router.post("/")
def register_buyer(buyer: Buyer):
    generated_id = repo.add_buyer(
        buyer.location_id, buyer.company_name, buyer.first_name, 
        buyer.last_name, buyer.email, buyer.phone_number, buyer.password
    )
    buyer.buyer_id = generated_id
    return {"message": "Buyer registered successfully", "buyer": buyer}

@router.get("/")
def list_buyers():
    courses = repo.get_buyers()
    return [Buyer(**dict(row)) for row in courses]

@router.post("/carts")
def open_cart(cart: Cart):
    generated_id = repo.add_cart(cart.buyer_id, cart.cart_status)
    cart.cart_id = generated_id
    return {"message": "Cart opened successfully", "cart": cart}
