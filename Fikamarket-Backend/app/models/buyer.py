from app.database import get_connection

def create_buyer_tables():
    with get_connection() as connection:
        connection.execute('''
            CREATE TABLE IF NOT EXISTS buyer (
                buyer_id INTEGER PRIMARY KEY AUTOINCREMENT,
                location_id INTEGER NOT NULL,
                company_name TEXT,
                first_name TEXT NOT NULL,
                last_name TEXT NOT NULL,
                email TEXT NOT NULL,
                phone_number TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL,
                registration_date TEXT NOT NULL,
                FOREIGN KEY (location_id) REFERENCES location (location_id)
            )
        ''')
        connection.execute('''
            CREATE TABLE IF NOT EXISTS cart (
                cart_id INTEGER PRIMARY KEY AUTOINCREMENT,
                buyer_id INTEGER NOT NULL,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL,
                cart_status TEXT NOT NULL,
                FOREIGN KEY (buyer_id) REFERENCES buyer (buyer_id)
            )
        ''')
