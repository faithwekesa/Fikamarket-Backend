from fastapi import FastAPI
from app.models.location import create_location_tables
from app.models.buyer import create_buyer_tables
from app.models.farmer import create_farmer_tables
from app.models.listing import create_listing_tables
from app.routers import location, buyer, farmer, listing

create_location_tables()
create_buyer_tables()
create_farmer_tables()
create_listing_tables()

app = FastAPI(title="Fikamarket API", version="1.0.0")

app.include_router(location.router)
app.include_router(buyer.router)
app.include_router(farmer.router)
app.include_router(listing.router)
