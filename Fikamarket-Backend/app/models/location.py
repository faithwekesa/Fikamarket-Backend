from sqlalchemy import Column, Integer, Float, String, ForeignKey
from database import Base, engine

class LocationModel(Base):
    __tablename__ = "location"

    location_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    location_iq_json_output = Column(String, nullable=False)

class CollectionPointModel(Base):
    __tablename__ = "collection_point"

    collection_point_id = Column(Integer, primary_key=True, index=True)
    location_id = Column(Integer, ForeignKey("location.location_id", ondelete="CASCADE"), unique=True, nullable=False)
    farmer_id = Column(Integer, ForeignKey("farmer.farmer_id", ondelete="CASCADE"), unique=True, nullable=False)
    collection_point_name = Column(String, nullable=False)
    created_at = Column(String, nullable=False)

def create_table():
    Base.metadata.create_all(bind=engine, tables=[LocationModel.__table__, CollectionPointModel.__table__])
