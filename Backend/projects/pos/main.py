from fastapi import FastAPI
from database import engine, Base

import app.model as models

from app.routers.category import router as category_router
from app.routers.supplier import router as supplier_router
from app.routers.product import router as product_router
from app.routers.customer import router as customer_router
from app.routers.user import router as user_router
from app.routers.sale import router as sale_router
from app.routers.sale_item import router as sale_item_router
from app.routers.payment import router as payment_router
from app.routers.receipt import router as receipt_router


# Initialize the FastAPI App instance
app = FastAPI(
    title="Point of Sale (POS) CRUD API",
    description="A comprehensive RESTful CRUD backend service handling complete transactional operations for products, customers, suppliers, users, checkouts, and financial ledgers.",
    version="1.0.0"
)
@app.on_event("startup")
def on_startup():
    """
    Ensures that all Postgres relational tracking tables are automatically 
    created based on data models when the API engine initializes.
    """
    Base.metadata.create_all(bind=engine)


@app.get("/", tags=["Root"])
def read_root():
    return {
        "status": "online",
        "message": "Welcome to the POS API backend. Append /docs to explore available REST API operations via Swagger UI."
    }


app.include_router(category_router)
app.include_router(supplier_router)
app.include_router(product_router)
app.include_router(customer_router)
app.include_router(user_router)
app.include_router(sale_router)
app.include_router(sale_item_router)
app.include_router(payment_router)
app.include_router(receipt_router)
