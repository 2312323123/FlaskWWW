"""
Database initialization script
Creates tables and populates with sample data for demo purposes
"""

from Reservations import app, db
from Reservations.models import User, Building, Room, Reservation
from datetime import datetime, timedelta
import json

def init_database():
    """Initialize database with sample data"""
    
    with app.app_context():
        # Drop all tables and recreate (for fresh start)
        print("Creating database tables...")
        db.drop_all()
        db.create_all()
        
        # Create sample users
        print("Creating sample users...")
        user1 = User(username='demo_user', email='demo@example.com')
        user1.set_password('demo123')
        
        user2 = User(username='john_doe', email='john@example.com')
        user2.set_password('password123')
        
        db.session.add(user1)
        db.session.add(user2)
        
        # Create sample buildings
        print("Creating sample buildings...")
        building1 = Building(
            name='Building 1',
            address='Main Campus',
            latitude=50.05439045165468,
            longitude=19.93637152232552
        )
        
        building2 = Building(
            name='Katedra Wawelska / Building 2',
            address='Wawel Cathedral Area',
            latitude=50.054686658718666,
            longitude=19.935633914868227
        )
        
        db.session.add(building1)
        db.session.add(building2)
        db.session.commit()  # Commit to get building IDs
        
        # Create sample rooms for Building 1
        print("Creating sample rooms...")
        
        # Room 1 coordinates from the original code
        room1_coords = [
            {"x": 157, "y": 112}, {"x": 164, "y": 112}, {"x": 166, "y": 128},
            {"x": 216, "y": 122}, {"x": 214, "y": 101}, {"x": 192, "y": 101},
            {"x": 193, "y": 92}, {"x": 182, "y": 92}, {"x": 182, "y": 100},
            {"x": 164, "y": 103}, {"x": 156, "y": 104}
        ]
        
        room1 = Room(
            name='Room 1',
            building_id=building1.id,
            floor_number=1,
            capacity=10,
            description='Conference room with projector',
            coordinates=json.dumps(room1_coords)
        )
        
        # Room 2 coordinates
        room2_coords = [
            {"x": 169, "y": 135}, {"x": 158, "y": 138}, {"x": 159, "y": 147},
            {"x": 169, "y": 148}, {"x": 169, "y": 166}, {"x": 158, "y": 168},
            {"x": 160, "y": 176}, {"x": 169, "y": 177}, {"x": 171, "y": 181},
            {"x": 220, "y": 177}, {"x": 220, "y": 168}, {"x": 224, "y": 165},
            {"x": 224, "y": 147}, {"x": 218, "y": 142}, {"x": 217, "y": 129}
        ]
        
        room2 = Room(
            name='Room 1_2',
            building_id=building1.id,
            floor_number=1,
            capacity=15,
            description='Large meeting room',
            coordinates=json.dumps(room2_coords)
        )
        
        # Room 3 for Building 1, Floor 2
        room3 = Room(
            name='Room 2',
            building_id=building1.id,
            floor_number=2,
            capacity=8,
            description='Small study room',
            coordinates=json.dumps(room2_coords)  # Reusing coords for demo
        )
        
        # Room 4 for Building 2
        room4_coords = [
            {"x": 226, "y": 317}, {"x": 226, "y": 341}, {"x": 235, "y": 343},
            {"x": 235, "y": 370}, {"x": 223, "y": 373}, {"x": 270, "y": 483},
            {"x": 334, "y": 621}, {"x": 341, "y": 616}, {"x": 346, "y": 625},
            {"x": 538, "y": 585}, {"x": 522, "y": 223}, {"x": 420, "y": 213},
            {"x": 420, "y": 220}, {"x": 398, "y": 218}, {"x": 397, "y": 211},
            {"x": 248, "y": 201}, {"x": 249, "y": 297}
        ]
        
        room4 = Room(
            name='Room 3',
            building_id=building2.id,
            floor_number=1,
            capacity=20,
            description='Large lecture hall',
            coordinates=json.dumps(room4_coords)
        )
        
        db.session.add(room1)
        db.session.add(room2)
        db.session.add(room3)
        db.session.add(room4)
        db.session.commit()  # Commit to get room IDs
        
        # Create sample reservations
        print("Creating sample reservations...")
        now = datetime.utcnow()
        
        reservation1 = Reservation(
            user_id=user1.id,
            room_id=room1.id,
            start_time=now + timedelta(days=1, hours=10),
            end_time=now + timedelta(days=1, hours=12),
            purpose='Team meeting',
            status='active'
        )
        
        reservation2 = Reservation(
            user_id=user2.id,
            room_id=room2.id,
            start_time=now + timedelta(days=2, hours=14),
            end_time=now + timedelta(days=2, hours=16),
            purpose='Project presentation',
            status='active'
        )
        
        reservation3 = Reservation(
            user_id=user1.id,
            room_id=room4.id,
            start_time=now + timedelta(days=3, hours=9),
            end_time=now + timedelta(days=3, hours=11),
            purpose='Workshop',
            status='active'
        )
        
        db.session.add(reservation1)
        db.session.add(reservation2)
        db.session.add(reservation3)
        
        # Commit all changes
        db.session.commit()
        
        print("\n✅ Database initialized successfully!")
        print(f"Created {User.query.count()} users")
        print(f"Created {Building.query.count()} buildings")
        print(f"Created {Room.query.count()} rooms")
        print(f"Created {Reservation.query.count()} reservations")
        print("\nDemo credentials:")
        print("  Username: demo_user")
        print("  Password: demo123")

if __name__ == '__main__':
    init_database()
