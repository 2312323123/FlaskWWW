from flask import render_template, url_for, request, redirect, flash, session
from Reservations import app, db
from Reservations.models import User, Building, Room, Reservation
from Reservations.forms import RegistrationForm
from datetime import datetime
from dateutil.relativedelta import relativedelta
from PIL import Image
import json
import os


@app.route('/')
def hello():
    """Homepage with welcome message"""
    return render_template('index.html', utc_dt=datetime.utcnow())


@app.route('/list/')
def building_list():
    """List all buildings"""
    buildings = Building.query.all()
    return render_template('list.html', buildings=buildings)


@app.route('/login/', methods=['GET', 'POST'])
def login():
    """User login page"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            session['user_id'] = user.id
            session['username'] = user.username
            flash('Login successful!', 'success')
            return redirect(url_for('hello'))
        else:
            flash('Invalid username or password', 'danger')
    
    return render_template('login.html')


@app.route('/logout/')
def logout():
    """User logout"""
    session.pop('user_id', None)
    session.pop('username', None)
    flash('You have been logged out', 'info')
    return redirect(url_for('hello'))


@app.route('/reservations/')
def reservations():
    """View user's reservations"""
    user_id = session.get('user_id')
    
    if not user_id:
        flash('Please login to view your reservations', 'warning')
        return redirect(url_for('login'))
    
    user_reservations = Reservation.query.filter_by(user_id=user_id).order_by(Reservation.start_time.desc()).all()
    
    return render_template('reservations.html', reservations=user_reservations)


@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration page"""
    form = RegistrationForm()
    
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        
        # Check if user already exists
        existing_user = User.query.filter_by(username=username).first()
        if existing_user:
            flash('Username already exists', 'danger')
            return render_template('register.html', form=form)
        
        existing_email = User.query.filter_by(email=email).first()
        if existing_email:
            flash('Email already registered', 'danger')
            return render_template('register.html', form=form)
        
        # Create new user
        new_user = User(username=username, email=email)
        new_user.set_password(password)
        
        db.session.add(new_user)
        db.session.commit()
        
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html', form=form)


@app.route('/rooms/')
def rooms_empty():
    """Redirect to building list if no room specified"""
    return redirect(url_for('mapa'))


@app.route('/rooms/<int:building_id>/<floor_number>', methods=["GET", "POST"])
def rooms(building_id, floor_number):
    """Display rooms for a specific building and floor"""
    
    # Get building from database
    building = Building.query.get_or_404(building_id)
    
    # Get rooms for this building and floor
    rooms_list = Room.query.filter_by(
        building_id=building_id,
        floor_number=floor_number
    ).all()
    
    # Handle date/time selection and room selection
    chosen_room_id = None
    chosen_room = None
    selected_date = None
    selected_start_time = None
    selected_end_time = None
    isTimeSet = False
    
    # Check session for previously selected time
    if 'selected_date' in session and 'selected_start_time' in session and 'selected_end_time' in session:
        try:
            selected_date = datetime.strptime(session['selected_date'], '%Y-%m-%d').date()
            selected_start_time = datetime.strptime(session['selected_start_time'], '%H:%M').time()
            selected_end_time = datetime.strptime(session['selected_end_time'], '%H:%M').time()
            isTimeSet = True
        except:
            pass
    
    if request.method == 'POST':
        # Check if it's a date/time selection
        date_str = request.form.get('date')
        hour_start = request.form.get('hour_start')
        hour_end = request.form.get('hour_end')
        
        if date_str and hour_start and hour_end:
            try:
                selected_date = datetime.strptime(date_str, '%Y-%m-%d').date()
                selected_start_time = datetime.strptime(hour_start, '%H:%M').time()
                selected_end_time = datetime.strptime(hour_end, '%H:%M').time()
                
                # Validate that end time is after start time
                if selected_end_time <= selected_start_time:
                    flash('End time must be after start time', 'danger')
                else:
                    isTimeSet = True
                    # Store in session
                    session['selected_date'] = date_str
                    session['selected_start_time'] = hour_start
                    session['selected_end_time'] = hour_end
                    flash('Time slot selected successfully', 'success')
            except ValueError as e:
                app.logger.error(f"Error parsing date/time: {e}")
                flash('Invalid date or time format', 'danger')
            except Exception as e:
                app.logger.error(f"Unexpected error parsing date/time: {e}")
                flash('Error processing date and time', 'danger')
        
        # Check if it's a room selection
        try:
            chosen_room_id = request.form.get('room_id')
            if chosen_room_id:
                chosen_room = Room.query.get(int(chosen_room_id))
                
                # Check if room is free for the selected time
                if chosen_room and selected_date and selected_start_time and selected_end_time:
                    start_datetime = datetime.combine(selected_date, selected_start_time)
                    end_datetime = datetime.combine(selected_date, selected_end_time)
                    
                    conflicts = Reservation.query.filter(
                        Reservation.room_id == chosen_room.id,
                        Reservation.start_time < end_datetime,
                        Reservation.end_time > start_datetime,
                        Reservation.status == 'active'
                    ).first()
                    
                    chosen_room.isFree = conflicts is None
                else:
                    chosen_room.isFree = None  # Unknown availability
        except Exception as e:
            app.logger.error(f"Error selecting room: {e}")
            chosen_room_id = None
            chosen_room = None
    
    # Try to load floor plan image
    # Use absolute path based on app root directory
    static_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'static')
    
    try:
        filename = f"{building_id}_{floor_number}.png"
        im = Image.open(os.path.join(static_dir, filename))
    except:
        try:
            filename = f"{building_id}_{floor_number}.jpg"
            im = Image.open(os.path.join(static_dir, filename))
        except:
            flash(f'Floor plan image not found for building {building_id}, floor {floor_number}', 'warning')
            filename = None
            im = None
    
    width, height = im.size if im else (800, 600)
    
    # Date range for booking
    date = datetime.today()
    date_after_month = datetime.today() + relativedelta(months=1)
    
    # Convert rooms to format expected by template
    rooms_data = []
    for room in rooms_list:
        room_data = {
            'id': room.id,
            'name': room.name,
            'capacity': room.capacity,
            'description': room.description,
            'coordinates': json.loads(room.coordinates) if room.coordinates else []
        }
        rooms_data.append(room_data)
    
    # Get all unique floor numbers for this building
    floors_query = db.session.query(Room.floor_number).filter_by(
        building_id=building_id
    ).distinct().order_by(Room.floor_number).all()
    
    # Create mock_building structure with floors for template
    class MockRoom:
        def __init__(self, room, is_free=True):
            self.id = room.id
            self.name = room.name
            self.capacity = room.capacity
            self.description = room.description
            self.XYs = [{'x': coord['x'], 'y': coord['y']} for coord in (json.loads(room.coordinates) if room.coordinates else [])]
            self.isFree = is_free
    
    class MockFloor:
        def __init__(self, number, building_id, image_width, image_height, selected_date=None, start_time=None, end_time=None):
            self.number = number
            self.image_size_x = image_width
            self.image_size_y = image_height
            # Get rooms for this floor
            floor_rooms = Room.query.filter_by(
                building_id=building_id,
                floor_number=number
            ).all()
            
            # Check availability if date/time is set
            room_list = []
            for room in floor_rooms:
                is_free = True
                if selected_date and start_time and end_time:
                    # Combine date and time
                    start_datetime = datetime.combine(selected_date, start_time)
                    end_datetime = datetime.combine(selected_date, end_time)
                    
                    # Check for conflicts
                    conflicts = Reservation.query.filter(
                        Reservation.room_id == room.id,
                        Reservation.start_time < end_datetime,
                        Reservation.end_time > start_datetime
                    ).first()
                    
                    is_free = conflicts is None
                
                room_list.append(MockRoom(room, is_free))
            
            self.rooms = room_list
    
    class MockBuilding:
        def __init__(self, building, floors, image_width, image_height, selected_date=None, start_time=None, end_time=None):
            self.id = building.id
            self.name = building.name
            self.floors = [MockFloor(f[0], building.id, image_width, image_height, selected_date, start_time, end_time) for f in floors]
    
    mock_building = MockBuilding(building, floors_query, width, height, selected_date, selected_start_time, selected_end_time)
    
    # Get reservations for chosen room if selected
    room_reservations = []
    if chosen_room_id:
        room_reservations = Reservation.query.filter_by(
            room_id=chosen_room_id
        ).order_by(Reservation.start_time).all()
    
    return render_template('rooms.html',
                           building=building,
                           mock_building=mock_building,
                           rooms=rooms_data,
                           id=building_id,
                           selected_floor_number=floor_number,
                           date=date.strftime("%Y-%m-%d"),
                           date_after_month=date_after_month.strftime("%Y-%m-%d"),
                           filename=filename,
                           image_width=width,
                           image_height=height,
                           chosen_room_id=chosen_room_id,
                           chosen_room=chosen_room,
                           isTimeSet=isTimeSet,
                           selected_date=selected_date.strftime("%Y-%m-%d") if selected_date else None,
                           selected_start_time=selected_start_time.strftime("%I:%M %p") if selected_start_time else None,
                           selected_end_time=selected_end_time.strftime("%I:%M %p") if selected_end_time else None,
                           selected_start_time_24h=selected_start_time.strftime("%H:%M") if selected_start_time else None,
                           selected_end_time_24h=selected_end_time.strftime("%H:%M") if selected_end_time else None,
                           room_reservations=room_reservations)


@app.route('/mapa/', methods=["GET", "POST"])
def mapa():
    """Display map with building locations"""
    
    # Handle date/time selection
    selected_date = None
    selected_start_time = None
    selected_end_time = None
    isTimeSet = False
    
    if request.method == 'POST':
        date_str = request.form.get('date')
        hour_start = request.form.get('hour_start')
        hour_end = request.form.get('hour_end')
        
        if date_str and hour_start and hour_end:
            try:
                selected_date = datetime.strptime(date_str, '%Y-%m-%d').date()
                selected_start_time = datetime.strptime(hour_start, '%H:%M').time()
                selected_end_time = datetime.strptime(hour_end, '%H:%M').time()
                
                if selected_end_time <= selected_start_time:
                    flash('End time must be after start time', 'danger')
                else:
                    isTimeSet = True
                    # Store in session for persistence across navigation
                    session['selected_date'] = date_str
                    session['selected_start_time'] = hour_start
                    session['selected_end_time'] = hour_end
            except ValueError as e:
                app.logger.error(f"Error parsing date/time: {e}")
                flash('Invalid date or time format', 'danger')
    
    # Get all buildings from database
    buildings = Building.query.all()
    
    # Filter buildings by availability if time is set
    buildings_with_availability = []
    if isTimeSet and selected_date and selected_start_time and selected_end_time:
        start_datetime = datetime.combine(selected_date, selected_start_time)
        end_datetime = datetime.combine(selected_date, selected_end_time)
        
        for building in buildings:
            # Check if building has any available rooms for the selected time
            available_rooms = db.session.query(Room).filter(
                Room.building_id == building.id,
                ~Room.id.in_(
                    db.session.query(Reservation.room_id).filter(
                        Reservation.start_time < end_datetime,
                        Reservation.end_time > start_datetime,
                        Reservation.status == 'active'
                    )
                )
            ).count()
            
            if available_rooms > 0:
                buildings_with_availability.append(building)
    else:
        buildings_with_availability = buildings
    
    # Generate markers for Leaflet map
    markers = ''
    for idx, building in enumerate(buildings_with_availability):
        if building.latitude and building.longitude:
            marker_id = f'building{idx}'
            
            # Build URL with time parameters if set
            room_url = url_for('rooms', building_id=building.id, floor_number=1)
            
            # Create marker with popup
            markers += f"""
                var {marker_id} = L.marker([{building.latitude}, {building.longitude}]);
                {marker_id}.addTo(map).bindPopup('{building.name}<br><a href="{room_url}">View Rooms</a>');
            """
    
    # Date range for booking
    date = datetime.today()
    date_after_month = datetime.today() + relativedelta(months=1)
    
    return render_template('mapa.html',
                           markers=markers,
                           buildings=buildings_with_availability,
                           lat=request.form.get('lat'),
                           lon=request.form.get('lon'),
                           date=date.strftime("%Y-%m-%d"),
                           date_after_month=date_after_month.strftime("%Y-%m-%d"),
                           isTimeSet=isTimeSet,
                           selected_date=selected_date.strftime("%Y-%m-%d") if selected_date else None,
                           selected_start_time=selected_start_time.strftime("%I:%M %p") if selected_start_time else None,
                           selected_end_time=selected_end_time.strftime("%I:%M %p") if selected_end_time else None,
                           selected_start_time_24h=selected_start_time.strftime("%H:%M") if selected_start_time else None,
                           selected_end_time_24h=selected_end_time.strftime("%H:%M") if selected_end_time else None)


@app.route('/make_reservation/<int:room_id>', methods=['GET', 'POST'])
def make_reservation(room_id):
    """Create a new reservation"""
    
    # Check if user is logged in
    user_id = session.get('user_id')
    if not user_id:
        flash('Please login to make a reservation', 'warning')
        return redirect(url_for('login'))
    
    room = Room.query.get_or_404(room_id)
    
    if request.method == 'POST':
        start_time_str = request.form.get('start_time')
        end_time_str = request.form.get('end_time')
        purpose = request.form.get('purpose', '')
        
        if not start_time_str or not end_time_str:
            flash('Please provide both start and end times', 'danger')
            return redirect(url_for('rooms', building_id=room.building_id, floor_number=room.floor_number))
        
        try:
            # Parse datetime strings in format "YYYY-MM-DDTHH:MM AM/PM"
            # Split by 'T' to separate date and time
            start_parts = start_time_str.split('T')
            end_parts = end_time_str.split('T')
            
            if len(start_parts) == 2 and len(end_parts) == 2:
                date_str = start_parts[0]
                start_time_only = start_parts[1]
                end_time_only = end_parts[1]
                
                # Parse date
                date_obj = datetime.strptime(date_str, '%Y-%m-%d').date()
                
                # Parse times (format: "HH:MM AM/PM")
                start_time_parsed = datetime.strptime(start_time_only, '%I:%M %p').time()
                end_time_parsed = datetime.strptime(end_time_only, '%I:%M %p').time()
                
                # Combine date and time
                start_time = datetime.combine(date_obj, start_time_parsed)
                end_time = datetime.combine(date_obj, end_time_parsed)
            else:
                # Fallback to ISO format
                start_time = datetime.fromisoformat(start_time_str)
                end_time = datetime.fromisoformat(end_time_str)
            
            # Validate times
            if start_time >= end_time:
                flash('Godzina zakończenia musi być późniejsza niż godzina rozpoczęcia', 'danger')
                return redirect(url_for('rooms', building_id=room.building_id, floor_number=room.floor_number))
            
            if start_time < datetime.now():
                flash('Nie można rezerwować w przeszłości', 'danger')
                return redirect(url_for('rooms', building_id=room.building_id, floor_number=room.floor_number))
            
            # Check for conflicts
            conflicts = Reservation.query.filter(
                Reservation.room_id == room_id,
                Reservation.start_time < end_time,
                Reservation.end_time > start_time
            ).first()
            
            if conflicts:
                flash('Ten przedział czasowy jest już zarezerwowany', 'danger')
                return redirect(url_for('rooms', building_id=room.building_id, floor_number=room.floor_number))
            
            # Create reservation
            reservation = Reservation(
                user_id=user_id,
                room_id=room_id,
                start_time=start_time,
                end_time=end_time,
                purpose=purpose
            )
            
            db.session.add(reservation)
            db.session.commit()
            
            # Clear session time data after successful reservation
            session.pop('selected_date', None)
            session.pop('selected_start_time', None)
            session.pop('selected_end_time', None)
            
            # Store reservation details in session for success page
            session['last_reservation'] = {
                'room_name': room.name,
                'building_name': room.building.name,
                'start_time': start_time.strftime('%Y-%m-%d %I:%M %p'),
                'end_time': end_time.strftime('%I:%M %p'),
                'purpose': purpose
            }
            
            flash('Reservation created successfully!', 'success')
            return redirect(url_for('reservation_success'))
            
        except Exception as e:
            app.logger.error(f"Error creating reservation: {e}")
            flash(f'Błąd podczas tworzenia rezerwacji: {str(e)}', 'danger')
            return redirect(url_for('rooms', building_id=room.building_id, floor_number=room.floor_number))
    
    return render_template('make_reservation.html', room=room)


@app.route('/reservation_success')
def reservation_success():
    """Display reservation success page"""
    
    # Check if user is logged in
    user_id = session.get('user_id')
    if not user_id:
        flash('Please login', 'warning')
        return redirect(url_for('login'))
    
    # Get reservation details from session
    reservation_details = session.pop('last_reservation', None)
    
    if not reservation_details:
        flash('No reservation details found', 'warning')
        return redirect(url_for('mapa'))
    
    return render_template('reservation_success.html', reservation=reservation_details)


@app.route('/cancel_reservation/<int:reservation_id>', methods=['POST'])
def cancel_reservation(reservation_id):
    """Cancel a reservation"""
    
    user_id = session.get('user_id')
    if not user_id:
        flash('Please login', 'warning')
        return redirect(url_for('login'))
    
    reservation = Reservation.query.get_or_404(reservation_id)
    
    # Check if user owns this reservation
    if reservation.user_id != user_id:
        flash('You can only cancel your own reservations', 'danger')
        return redirect(url_for('reservations'))
    
    reservation.status = 'cancelled'
    db.session.commit()
    
    flash('Reservation cancelled', 'info')
    return redirect(url_for('reservations'))


@app.route('/room_reservations/<int:room_id>')
def room_reservations(room_id):
    """View all reservations for a specific room"""
    room = Room.query.get_or_404(room_id)
    
    # Get active reservations for this room
    reservations_list = Reservation.query.filter_by(
        room_id=room_id,
        status='active'
    ).order_by(Reservation.start_time).all()
    
    return render_template('room_reservations.html',
                           room=room,
                           reservations=reservations_list)


# Error handlers
@app.errorhandler(404)
def not_found_error(error):
    """Handle 404 errors"""
    return render_template('404.html'), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    db.session.rollback()
    return render_template('500.html'), 500
