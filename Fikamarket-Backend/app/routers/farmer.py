from fastapi import APIRouter, status
from typing import List
from app.schemas.farmer import Farmer, Notification
from app.repositories import farmer as repo

router = APIRouter(prefix="/farmers", tags=["farmers"])

@router.post("/")
def register_farmer(farmer: Farmer):
    generated_id = repo.add_farmer(
        farmer.location_id, farmer.first_name, farmer.last_name, 
        farmer.national_id, farmer.phone_number
    )
    farmer.farmer_id = generated_id
    return {"message": "Farmer registered successfully", "farmer": farmer}

@router.get("/")
def list_farmers():
    courses = repo.get_farmers()
    return [Farmer(**dict(row)) for row in courses]

@router.put("/{farmer_id}")
def edit_farmer(farmer_id: int, farmer: Farmer):
    repo.update_farmer(farmer_id, farmer.first_name, farmer.last_name, farmer.phone_number)
    return {"message": "Farmer successfully updated", "farmer": farmer}

@router.delete("/{farmer_id}")
def remove_farmer(farmer_id: int):
    repo.delete_farmer(farmer_id)
    return {"message": "Farmer deleted successfully"}

@router.post("/notifications")
def trigger_notification(n: Notification):
    generated_id = repo.add_notification(n.farmer_id, n.buyer_id, n.trigger_event, n.message, n.status)
    n.notification_id = generated_id
    return {"message": "Notification sent successfully", "notification": n}
