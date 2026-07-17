from fastapi import APIRouter, status
from typing import List
from app.schemas.listing import ProduceListing, CartItem, Payment, Order, OrderItem
from app.repositories import listing as repo

router = APIRouter(prefix="/listings", tags=["listings"])

@router.post("/")
def post_produce(listing: ProduceListing):
    generated_id = repo.add_listing(
        listing.farmer_id, listing.produce_name, 
        listing.quantity, listing.unit_price, listing.status
    )
    listing.listing_id = generated_id
    return {"message": "Produce listed successfully", "listing": listing}

@router.get("/")
def fetch_feed_listings():
    courses = repo.get_listings()
    return [ProduceListing(**dict(row)) for row in courses]

@router.put("/{listing_id}")
def edit_listing(listing_id: int, listing: ProduceListing):
    repo.update_listing(listing_id, listing.quantity, listing.unit_price, listing.status)
    return {"message": "Listing successfully updated", "listing": listing}

@router.delete("/{listing_id}")
def remove_listing(listing_id: int):
    repo.delete_listing(listing_id)
    return {"message": "Listing deleted successfully"}

@router.post("/cart-items")
def stage_cart_item(item: CartItem):
    generated_id = repo.add_cart_item(item.cart_id, item.listing_id, item.quantity, item.added_price)
    item.cart_item_id = generated_id
    return {"message": "Item added to cart successfully", "cart_item": item}

@router.post("/payments")
def execute_payment(p: Payment):
    generated_id = repo.add_payment(p.buyer_id, p.amount_paid, p.payment_method, p.payment_status, p.transaction_reference)
    p.payment_id = generated_id
    return {"message": "Payment processed successfully", "payment": p}

@router.post("/orders")
def process_order(o: Order):
    generated_id = repo.add_order(o.buyer_id, o.payment_id, o.collection_point_id, o.total_amount, o.order_status)
    o.order_id = generated_id
    return {"message": "Order placed successfully", "order": o}

@router.get("/orders")
def fetch_orders():
    courses = repo.get_orders()
    return [Order(**dict(row)) for row in courses]

@router.post("/order-items")
def attach_order_item(order_item: OrderItem):
    generated_id = repo.add_order_item(order_item.order_id, order_item.listing_id, order_item.final_quantity, order_item.final_price_paid)
    order_item.order_item_id = generated_id
    return {"message": "Order item attached successfully", "order_item": order_item}
