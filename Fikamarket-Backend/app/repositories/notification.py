from database import get_db_session
from app.models.listing import NotificationModel
from datetime import datetime

def add_notification(data):
    with get_connection_session as session:
        db_obj = NotificationModel(
            user_id=data.user_id,
            order_id=data.order_id,
            trigger_event=data.trigger_event,
            message=data.message,
            date_sent=str(datetime.now()),
            status=data.status
        )
        session.add(db_obj)
        session.flush()
        return db_obj.notification_id

def get_notifications():
    with get_db_session() as session:
        rows = session.query(NotificationModel).all()
        return [row.__dict__ for row in rows]

def get_notification_by_id(notification_id):
    with get_db_session() as session:
        row = session.query(NotificationModel).filter(NotificationModel.notification_id == notification_id).first()
        return row.__dict__ if row else None

def edit_notification_status(notification_id, status_str):
    with get_db_session() as session:
        db_obj = session.query(NotificationModel).filter(NotificationModel.notification_id == notification_id).first()
        if db_obj:
            db_obj.status = status_str
    return get_notification_by_id(notification_id)

def remove_notification(notification_id):
    with get_db_session() as session:
        session.query(NotificationModel).filter(NotificationModel.notification_id == notification_id).delete()
