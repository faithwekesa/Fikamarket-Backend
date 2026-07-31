from database import get_db_session
from app.models.location import CollectionPointModel
from datetime import datetime

def add_collection_point(data):
    with get_db_session() as session:
        db_obj = CollectionPointModel(
            location_id=data.location_id,
            farmer_id=data.farmer_id,
            collection_point_name=data.collection_point_name,
            created_at=str(datetime.now())
        )
        session.add(db_obj)
        session.flush()
        return db_obj.collection_point_id

def get_collection_points():
    with get_db_session() as session:
        rows = session.query(CollectionPointModel).all()
        return [row.__dict__ for row in rows]

def get_collection_point_by_id(cp_id):
    with get_db_session() as session:
        row = session.query(CollectionPointModel).filter(CollectionPointModel.collection_point_id == cp_id).first()
        return row.__dict__ if row else None

def remove_collection_point(cp_id):
    with get_db_session() as session:
        session.query(CollectionPointModel).filter(CollectionPointModel.collection_point_id == cp_id).delete()
