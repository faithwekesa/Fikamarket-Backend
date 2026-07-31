from database import get_db_session
from app.models.farmer import FarmerModel
from datetime import datetime

def add_farmer(data):
    with get_db_session() as session:
        db_obj = FarmerModel(
            farmer_type=data.farmer_type, first_name=data.first_name,
            last_name=data.last_name, national_id=data.national_id,
            phone_number=data.phone_number, password_hash=data.password_hash,
            registration_date=str(datetime.now())
        )
        session.add(db_obj)
        session.flush()
        return db_obj.farmer_id

def get_farmers():
    with get_db_session() as session:
        rows = session.query(FarmerModel).all()
        return [row.__dict__ for row in rows]

def get_farmer_by_id(farmer_id):
    with get_db_session() as session:
        row = session.query(FarmerModel).filter(FarmerModel.farmer_id == farmer_id).first()
        return row.__dict__ if row else None

def edit_farmer(farmer_id, data):
    with get_db_session() as session:
        db_obj = session.query(FarmerModel).filter(FarmerModel.farmer_id == farmer_id).first()
        if db_obj:
            db_obj.farmer_type = data.farmer_type
            db_obj.first_name = data.first_name
            db_obj.last_name = data.last_name
            db_obj.phone_number = data.phone_number
    return get_farmer_by_id(farmer_id)

def remove_farmer(farmer_id):
    with get_db_session() as session:
        session.query(FarmerModel).filter(FarmerModel.farmer_id == farmer_id).delete()
