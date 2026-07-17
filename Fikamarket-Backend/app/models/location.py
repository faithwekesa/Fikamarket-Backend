from app.database import get_connection

def create_location_tables():
    with get_connection() as connection:
        connection.execute('''
            CREATE TABLE IF NOT EXISTS location (
                location_id INTEGER PRIMARY KEY AUTOINCREMENT,
                province TEXT NOT NULL,
                district TEXT NOT NULL,
                village TEXT NOT NULL,
                latitude REAL NOT NULL,
                longitude REAL NOT NULL,
                location_type TEXT NOT NULL
            )
        ''')
        connection.execute('''
            CREATE TABLE IF NOT EXISTS collection_point (
                collection_point_id INTEGER PRIMARY KEY AUTOINCREMENT,
                location_id INTEGER NOT NULL,
                name TEXT NOT NULL,
                FOREIGN KEY (location_id) REFERENCES location (location_id)
            )
        ''')
