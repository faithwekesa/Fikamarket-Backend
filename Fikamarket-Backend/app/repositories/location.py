from app.database import get_connection

def add_location(province, district, village, latitude, longitude, location_type):
    with get_connection() as connection:
        cursor = connection.cursor()
        cursor.execute(
            "INSERT INTO location (province, district, village, latitude, longitude, location_type) VALUES (?, ?, ?, ?, ?, ?)",
            (province, district, village, latitude, longitude, location_type)
        )
        return cursor.lastrowid

def get_locations():
    with get_connection() as connection:
        return connection.execute("SELECT * FROM location").fetchall()

def add_collection_point(location_id, name):
    with get_connection() as connection:
        cursor = connection.cursor()
        cursor.execute("INSERT INTO collection_point (location_id, name) VALUES (?, ?)", (location_id, name))
        return cursor.lastrowid
