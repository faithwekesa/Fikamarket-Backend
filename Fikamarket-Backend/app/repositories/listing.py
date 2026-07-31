from database import get_db_session
from app.models.listing import ProduceListingModel
from datetime import datetime

def add_listing(data):
    with get_db_session() as session:
        db_obj = ProduceListingModel(
            farmer_id=data.farmer_id, collection_point_id=data.collection_point_id,
            produce_name=data.produce_name, quantity=data.quantity,
            unit_of_measurement=data.unit_of_measurement, unit_price=data.unit_price,
            date_listed=str(datetime.now()), status=data.status
        )
        session.add(db_obj)
        session.flush()
        return db_obj.listing_id

def get_listings():
    with get_db_session() as session:
        rows = session.query(ProduceListingModel).all()
        return [row.__dict__ for row in rows]

def get_listing_by_id(listing_id):
    with get_db_session() as session:
        row = session.query(ProduceListingModel).filter(ProduceListingModel.listing_id == listing_id).first()
        return row.__dict__ if row else None

def edit_listing(listing_id, data):
    with get_db_session() as session:
        db_obj = session.query(ProduceListingModel).filter(ProduceListingModel.listing_id == listing_id).first()
        if db_obj:
            db_obj.produce_name = data.produce_name
            db_obj.quantity = data.quantity
            db_obj.unit_of_measurement = data.unit_of_measurement
            db_obj.unit_price = data.unit_price
            db_obj.status = data.status
    return get_listing_by_id(listing_id)

def remove_listing(listing_id):
    with get_db_session() as session:
        session.query(ProduceListingModel).filter(ProduceListingModel.listing_id == listing_id).delete()
