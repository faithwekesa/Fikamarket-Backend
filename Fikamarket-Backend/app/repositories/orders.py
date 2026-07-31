from database import get_db_session
from app.models.listing import OrdersModel
from datetime import datetime

def add_order(data):
    with get_db_session() as session:
        db_obj = OrdersModel(
            buyer_id=data.buyer_id,
            collection_point_id=data.collection_point_id,
            listing_id=data.listing_id,
            total_amount=data.total_amount,
            order_status=data.order_status,
            order_at=str(datetime.now()),
            date_of_collection=data.date_of_collection
        )
        session.add(db_obj)
        session.flush()
        return db_obj.order_id

def get_orders():
    with get_db_session() as session:
        rows = session.query(OrdersModel).all()
        return [row.__dict__ for row in rows]

def get_order_by_id(order_id):
    with get_db_session() as session:
        row = session.query(OrdersModel).filter(OrdersModel.order_id == order_id).first()
        return row.__dict__ if row else None

def edit_order(order_id, data):
    with get_db_session() as session:
        db_obj = session.query(OrdersModel).filter(OrdersModel.order_id == order_id).first()
        if db_obj:
            db_obj.order_status = data.order_status
            db_obj.date_of_collection = data.date_of_collection
    return get_order_by_id(order_id)

def remove_order(order_id):
    with get_db_session() as session:
        session.query(OrdersModel).filter(OrdersModel.order_id == order_id).delete()
