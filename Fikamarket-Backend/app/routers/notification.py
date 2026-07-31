from fastapi import APIRouter, HTTPException, status
from typing import List
from app.schemas.notification import NotificationCreate, NotificationResponse
from app.repositories import notification as repo

router = APIRouter(prefix="/notifications", tags=["Notifications Operations"])

@router.post("/", response_model=NotificationResponse, status_code=status.HTTP_201_CREATED)
def create_notification(notification: NotificationCreate):
    new_id = repo.add_notification(notification)
    return repo.get_notification_by_id(new_id)

@router.get("/", response_model=List[NotificationResponse])
def read_all_notifications():
    return repo.get_notifications()

@router.get("/{notification_id}", response_model=NotificationResponse)
def read_notification(notification_id: int):
    result = repo.get_notification_by_id(notification_id)
    if not result:
        raise HTTPException(status_code=404, detail="Notification not found")
    return result

@router.put("/{notification_id}/status", response_model=NotificationResponse)
def update_notification_status(notification_id: int, status: str):
    if not repo.get_notification_by_id(notification_id):
        raise HTTPException(status_code=404, detail="Notification not found")
    return repo.edit_notification_status(notification_id, status)

@router.delete("/{notification_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_notification(notification_id: int):
    if not repo.get_notification_by_id(notification_id):
        raise HTTPException(status_code=404, detail="Notification not found")
    repo.remove_notification(notification_id)
