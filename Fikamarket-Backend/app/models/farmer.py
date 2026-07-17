from app.database import get_connection

def create_farmer_tables():
    with get_connection() as connection:
        connection.execute('''
            CREATE TABLE IF NOT EXISTS farmer (
                farmer_id INTEGER PRIMARY KEY AUTOINCREMENT,
                location_id INTEGER NOT NULL,
                first_name TEXT NOT NULL,
                last_name TEXT NOT NULL,
                national_id INTEGER NOT NULL UNIQUE,
                phone_number TEXT NOT NULL UNIQUE,
                registration_date TEXT NOT NULL,
                FOREIGN KEY (location_id) REFERENCES location (location_id)
            )
        ''')
        connection.execute('''
            CREATE TABLE IF NOT EXISTS notification (
                notification_id INTEGER PRIMARY KEY AUTOINCREMENT,
                farmer_id INTEGER,
                buyer_id INTEGER,
                trigger_event TEXT NOT NULL,
                message TEXT NOT NULL,
                date_sent TEXT NOT NULL,
                status TEXT NOT NULL
            )
        ''')
