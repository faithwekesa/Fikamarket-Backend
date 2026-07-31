from fastapi import FastAPI
from app.models.farmer import create_table as create_farmer_table
from app.models.buyer import create_table as create_buyer_table
from app.models.location import create_table as create_location_table
from app.models.listing import create_table as create_listing_table
from app.routers import farmer, buyer, location, listing, collection_point, orders, payment, notification

app = FastAPI(title="Fikamarket Relational System")

create_farmer_table()
create_buyer_table()
create_location_table()
create_listing_table()

app.include_router(farmer.router)
app.include_router(buyer.router)
app.include_router(location.router)
app.include_router(listing.router)
app.include_router(collection_point.router)
app.include_router(orders.router)
app.include_router(payment.router)
app.include_router(notification.router)
