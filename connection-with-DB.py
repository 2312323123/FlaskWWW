"""
Database connection test script for SQLite
This script demonstrates how to query the database using SQLAlchemy
"""

from Reservations import app, db
from Reservations.models import User, Building, Room, Reservation

# Use application context for database operations
with app.app_context():
    # Query all users
    print("=== Users ===")
    users = User.query.all()
    for user in users:
        print(f"ID: {user.id}, Username: {user.username}, Email: {user.email}")
    
    print("\n=== Buildings ===")
    buildings = Building.query.all()
    for building in buildings:
        print(f"ID: {building.id}, Name: {building.name}")
    
    print("\n=== Rooms ===")
    rooms = Room.query.all()
    for room in rooms:
        print(f"ID: {room.id}, Name: {room.name}, Building: {room.building_id}, Floor: {room.floor_number}")
    
    print("\n=== Reservations ===")
    reservations = Reservation.query.all()
    for reservation in reservations:
        print(f"ID: {reservation.id}, Room: {reservation.room_id}, User: {reservation.user_id}, "
              f"Start: {reservation.start_time}, End: {reservation.end_time}")
    
    if not users and not buildings and not rooms and not reservations:
        print("\nDatabase is empty. Run init_db.py to populate with sample data.")
