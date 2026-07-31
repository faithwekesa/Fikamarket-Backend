from sqlalchemy import Column, Integer, String
from database import Base, engine

class FarmerModel(Base):
    __tablename__ = "farmer"

    farmer_id = Column(Integer, primary_key=True, index=True)
    farmer_type = Column(String, nullable=False)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    national_id = Column(String, unique=True, nullable=False)
    phone_number = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)
    registration_date = Column(String, nullable=False)

def create_table():
    Base.metadata.create_all(bind=engine, tables=[FarmerModel.__table__])
