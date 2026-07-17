from app.database import get_connection

def create_listing_tables():
    with get_connection() as connection:
        connection.execute('''
            CREATE TABLE IF NOT EXISTS produce_listing (
                listing_id INTEGER PRIMARY KEY AUTOINCREMENT,
                farmer_id INTEGER NOT NULL,
                produce_name INTEGER NOT NULL,
                quantity REAL NOT NULL,
                unit_price REAL NOT NULL,
                date_listed TEXT NOT NULL,
                status TEXT NOT NULL,
                FOREIGN KEY (farmer_id) REFERENCES farmer (farmer_id)
            )
        ''')
        connection.execute('''
            CREATE TABLE IF NOT EXISTS cart_item (
                cart_item_id INTEGER PRIMARY KEY AUTOINCREMENT,
                cart_id INTEGER NOT NULL,
                listing_id INTEGER NOT NULL,
                quantity INTEGER NOT NULL,
                added_price REAL NOT NULL,
                date_added TEXT NOT NULL,
                FOREIGN KEY (cart_id) REFERENCES cart (cart_id),
                FOREIGN KEY (listing_id) REFERENCES produce_listing (listing_id)
            )
        ''')
        connection.execute('''
            CREATE TABLE IF NOT EXISTS payment (
                payment_id INTEGER PRIMARY KEY AUTOINCREMENT,
                buyer_id INTEGER NOT NULL,
                amount_paid REAL NOT NULL,
                payment_method TEXT NOT NULL,
                payment_status TEXT NOT NULL,
                transaction_reference TEXT NOT NULL UNIQUE,
                payment_date TEXT NOT NULL,
                FOREIGN KEY (buyer_id) REFERENCES buyer (buyer_id)
            )
        ''')
        connection.execute('''
            CREATE TABLE IF NOT EXISTS orders (
                order_id INTEGER PRIMARY KEY AUTOINCREMENT,
                buyer_id INTEGER NOT NULL,
                payment_id INTEGER NOT NULL,
                collection_point_id INTEGER NOT NULL,
                total_amount REAL NOT NULL,
                order_status TEXT NOT NULL,
                order_at TEXT NOT NULL,
                FOREIGN KEY (buyer_id) REFERENCES buyer (buyer_id),
                FOREIGN KEY (payment_id) REFERENCES payment (payment_id),
                FOREIGN KEY (collection_point_id) REFERENCES collection_point (collection_point_id)
            )
        ''')
        connection.execute('''
            CREATE TABLE IF NOT EXISTS order_item (
                order_item_id INTEGER PRIMARY KEY AUTOINCREMENT,
                order_id INTEGER NOT NULL,
                listing_id INTEGER NOT NULL,
                final_quantity REAL NOT NULL,
                final_price_paid REAL NOT NULL,
                FOREIGN KEY (order_id) REFERENCES orders (order_id),
                FOREIGN KEY (listing_id) REFERENCES produce_listing (listing_id)
            )
        ''')
