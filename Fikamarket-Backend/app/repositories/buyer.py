from database import get_db_session
from app.models.buyer import BuyerModel
from datetime import datetime

def add_buyer(data):
    with get_db_session() as session:
        db_obj = BuyerModel(
            buyer_type=data.buyer_type, first_name=data.first_name,
            last_name=data.last_name, company_name=data.company_name,
            contact_person_name=data.contact_person_name, phone_number=data.phone_number,
            password_hash=data.password_hash, created_at=str(datetime.now())
        )
        session.add(db_obj)
        session.flush()
        return db_obj.buyer_id

def get_buyers():
    with get_db_session() as session:
        rows = session.query(BuyerModel).all()
        return [row.__dict__ for row in rows]

def get_buyer_by_id(buyer_id):
    with get_db_session() as session:
        row = session.query(BuyerModel).filter(BuyerModel.buyer_id == buyer_id).first()
        return row.__dict__ if row else None

def edit_buyer(buyer_id, data):
    with get_db_session() as session:
        db_obj = session.query(BuyerModel).filter(BuyerModel.buyer_id == buyer_id).first()
        if db_obj:
            db_obj.buyer_type = data.buyer_type
            db_obj.first_name = data.first_name
            db_obj.last_name = data.last_name
            db_obj.company_name = data.company_name
            db_obj.contact_person_name = data.contact_person_name
            db_obj.phone_number = data.phone_number
    return get_buyer_by_id(buyer_id)

def remove_buyer(buyer_id):
    with get_db_session() as session:
        session.query(BuyerModel).filter(BuyerModel.buyer_id == buyer_id).delete()
