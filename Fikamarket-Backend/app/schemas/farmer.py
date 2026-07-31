from pydantic import BaseModel

class FarmerCreate(BaseModel):
    farmer_type: str
    first_name: str
    last_name: str
    national_id: str
    phone_number: str
    password_hash: str

class FarmerUpdate(BaseModel):
    farmer_type: str
    first_name: str
    last_name: str
    phone_number: str

class FarmerResponse(BaseModel):
    farmer_id: int
    farmer_type: str
    first_name: str
    last_name: str
    national_id: str
    phone_number: str
    registration_date: str
