import json
from database import get_db_session
from app.models.location import LocationModel

def add_location(data):
    with get_db_session() as session:
        db_obj = LocationModel(
            user_id=data.user_id, latitude=data.latitude,
            longitude=data.longitude, location_iq_json_output=json.dumps(data.location_iq_json_output)
        )
        session.add(db_obj)
        session.flush()
        return db_obj.location_id

def get_locations():
    with get_db_session() as session:
        rows = session.query(LocationModel).all()
        results = []
        for row in rows:
            d = dict(row.__dict__)
            d["location_iq_json_output"] = json.loads(d["location_iq_json_output"])
            results.append(d)
        return results

def get_location_by_id(location_id):
    with get_db_session() as session:
        row = session.query(LocationModel).filter(LocationModel.location_id == location_id).first()
        if row:
            d = dict(row.__dict__)
            d["location_iq_json_output"] = json.loads(d["location_iq_json_output"])
            return d
        return None

def remove_location(location_id):
    with get_db_session() as session:
        session.query(LocationModel).filter(LocationModel.location_id == location_id).delete()
