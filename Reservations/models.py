from Reservations import db
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash


class User(db.Model):
    """User model for authentication"""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationship with reservations
    reservations = db.relationship('Reservation', backref='user', lazy=True)
    
    def set_password(self, password):
        """Hash and set password"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Check if password matches hash"""
        return check_password_hash(self.password_hash, password)
    
    def __repr__(self):
        return f'<User {self.username}>'


class Building(db.Model):
    """Building model"""
    __tablename__ = 'buildings'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    address = db.Column(db.String(200))
    latitude = db.Column(db.Float)
    longitude = db.Column(db.Float)
    
    # Relationship with rooms
    rooms = db.relationship('Room', backref='building', lazy=True)
    
    def __repr__(self):
        return f'<Building {self.name}>'


class Room(db.Model):
    """Room model"""
    __tablename__ = 'rooms'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    building_id = db.Column(db.Integer, db.ForeignKey('buildings.id'), nullable=False)
    floor_number = db.Column(db.Integer, nullable=False)
    capacity = db.Column(db.Integer, default=1)
    description = db.Column(db.Text)
    
    # Coordinates for floor plan (stored as JSON string)
    coordinates = db.Column(db.Text)  # Store as JSON: [{"x": 157, "y": 112}, ...]
    
    # Relationship with reservations
    reservations = db.relationship('Reservation', backref='room', lazy=True)
    
    def __repr__(self):
        return f'<Room {self.name} in Building {self.building_id}>'


class Reservation(db.Model):
    """Reservation model"""
    __tablename__ = 'reservations'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    room_id = db.Column(db.Integer, db.ForeignKey('rooms.id'), nullable=False)
    
    start_time = db.Column(db.DateTime, nullable=False)
    end_time = db.Column(db.DateTime, nullable=False)
    
    purpose = db.Column(db.String(200))
    status = db.Column(db.String(20), default='active')  # active, cancelled, completed
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Reservation {self.id}: Room {self.room_id} by User {self.user_id}>'
    
    def is_active(self):
        """Check if reservation is currently active"""
        now = datetime.utcnow()
        return self.start_time <= now <= self.end_time and self.status == 'active'
