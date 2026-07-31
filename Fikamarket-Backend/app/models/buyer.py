from sqlalchemy import Column, Integer, String
from database import Base, engine

class BuyerModel(Base):
    __tablename__ = "buyer"

    buyer_id = Column(Integer, primary_key=True, index=True)
    buyer_type = Column(String, nullable=False)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    company_name = Column(String, nullable=True)
    contact_person_name = Column(String, nullable=False)
    phone_number = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)
    created_at = Column(String, nullable=False)

def create_table():
    Base.metadata.create_all(bind=engine, tables=[BuyerModel.__table__])
