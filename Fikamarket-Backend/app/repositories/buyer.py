from app.database import get_connection
from datetime import datetime

def add_buyer(location_id, company_name, first_name, last_name, email, phone_number, password):
    with get_connection() as connection:
        cursor = connection.cursor()
        date_str = str(datetime.now())
        cursor.execute(
            "INSERT INTO buyer (location_id, company_name, first_name, last_name, email, phone_number, password, registration_date) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (location_id, company_name, first_name, last_name, email, phone_number, password, date_str)
        )
        return cursor.lastrowid

def get_buyers():
    with get_connection() as connection:
        return connection.execute("SELECT * FROM buyer").fetchall()

def add_cart(buyer_id, cart_status):
    with get_connection() as connection:
        cursor = connection.cursor()
        date_str = str(datetime.now())
        cursor.execute(
            "INSERT INTO cart (buyer_id, created_at, updated_at, cart_status) VALUES (?, ?, ?, ?)",
            (buyer_id, date_str, date_str, cart_status)
        )
        return cursor.lastrowid
