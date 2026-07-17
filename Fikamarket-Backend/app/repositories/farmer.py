from app.database import get_connection
from datetime import datetime

def add_farmer(location_id, first_name, last_name, national_id, phone_number):
    with get_connection() as connection:
        cursor = connection.cursor()
        date_str = str(datetime.now())
        cursor.execute(
            "INSERT INTO farmer (location_id, first_name, last_name, national_id, phone_number, registration_date) VALUES (?, ?, ?, ?, ?, ?)",
            (location_id, first_name, last_name, national_id, phone_number, date_str)
        )
        return cursor.lastrowid

def get_farmers():
    with get_connection() as connection:
        return connection.execute("SELECT * FROM farmer").fetchall()

def update_farmer(farmer_id, first_name, last_name, phone_number):
    with get_connection() as connection:
        connection.execute(
            "UPDATE farmer SET first_name = ?, last_name = ?, phone_number = ? WHERE farmer_id = ?",
            (first_name, last_name, phone_number, farmer_id)
        )

def delete_farmer(farmer_id):
    with get_connection() as connection:
        connection.execute("DELETE FROM farmer WHERE farmer_id = ?", (farmer_id,))

def add_notification(farmer_id, buyer_id, trigger_event, message, status):
    with get_connection() as connection:
        cursor = connection.cursor()
        date_str = str(datetime.now())
        cursor.execute(
            "INSERT INTO notification (farmer_id, buyer_id, trigger_event, message, date_sent, status) VALUES (?, ?, ?, ?, ?, ?)",
            (farmer_id, buyer_id, trigger_event, message, date_str, status)
        )
        return cursor.lastrowid
