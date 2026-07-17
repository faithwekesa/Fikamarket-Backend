from app.database import get_connection
from datetime import datetime

def add_listing(farmer_id, produce_name, quantity, unit_price, status):
    with get_connection() as connection:
        cursor = connection.cursor()
        date_str = str(datetime.now())
        cursor.execute("INSERT INTO produce_listing (farmer_id, produce_name, quantity, unit_price, date_listed, status) VALUES (?, ?, ?, ?, ?, ?)", (farmer_id, produce_name, quantity, unit_price, date_str, status))
        return cursor.lastrowid

def get_listings():
    with get_connection() as connection:
        return connection.execute("SELECT * FROM produce_listing").fetchall()

def update_listing(listing_id, quantity, unit_price, status):
    with get_connection() as connection:
        connection.execute(
            "UPDATE produce_listing SET quantity = ?, unit_price = ?, status = ? WHERE listing_id = ?",
            (quantity, unit_price, status, listing_id)
        )

def delete_listing(listing_id):
    with get_connection() as connection:
        connection.execute("DELETE FROM produce_listing WHERE listing_id = ?", (listing_id,))

def add_cart_item(cart_id, listing_id, quantity, added_price):
    with get_connection() as connection:
        cursor = connection.cursor()
        date_str = str(datetime.now())
        cursor.execute("INSERT INTO cart_item (cart_id, listing_id, quantity, added_price, date_added) VALUES (?, ?, ?, ?, ?)", (cart_id, listing_id, quantity, added_price, date_str))
        return cursor.lastrowid

def add_payment(buyer_id, amount_paid, payment_method, payment_status, transaction_reference):
    with get_connection() as connection:
        cursor = connection.cursor()
        date_str = str(datetime.now())
        cursor.execute("INSERT INTO payment (buyer_id, amount_paid, payment_method, payment_status, transaction_reference, payment_date) VALUES (?, ?, ?, ?, ?, ?)", (buyer_id, amount_paid, payment_method, payment_status, transaction_reference, date_str))
        return cursor.lastrowid

def add_order(buyer_id, payment_id, collection_point_id, total_amount, order_status):
    with get_connection() as connection:
        cursor = connection.cursor()
        date_str = str(datetime.now())
        cursor.execute("INSERT INTO orders (buyer_id, payment_id, collection_point_id, total_amount, order_status, order_at) VALUES (?, ?, ?, ?, ?, ?)", (buyer_id, payment_id, collection_point_id, total_amount, order_status, date_str))
        return cursor.lastrowid

def get_orders():
    with get_connection() as connection:
        return connection.execute("SELECT * FROM orders").fetchall()

def add_order_item(order_id, listing_id, final_quantity, final_price_paid):
    with get_connection() as connection:
        cursor = connection.cursor()
        cursor.execute("INSERT INTO order_item (order_id, listing_id, final_quantity, final_price_paid) VALUES (?, ?, ?, ?)", (order_id, listing_id, final_quantity, final_price_paid))
        return cursor.lastrowid
