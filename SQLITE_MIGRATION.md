# MySQL to SQLite Migration Summary

This document summarizes the changes made to convert the Flask application from MySQL to SQLite for PythonAnywhere free tier compatibility.

## Files Modified

### 1. [`requirements.txt`](requirements.txt:1)
**Changes:**
- ❌ Removed: `mysql-connector-python==8.1.0`
- ✅ Added: `Flask-SQLAlchemy==3.0.5`

**Why:** SQLite is built into Python, so we don't need a separate database driver. Flask-SQLAlchemy provides an ORM layer for easier database operations.

### 2. [`config.py`](config.py:1)
**Changes:**
- Removed MySQL-specific configuration (DB_HOST, DB_USER, DB_PASSWORD, DB_NAME)
- Added SQLAlchemy configuration with SQLite database URI
- Database file: `reservations.db` (created in project root)

**Why:** SQLite uses a file-based database instead of a server connection.

### 3. [`Reservations/__init__.py`](Reservations/__init__.py:1)
**Changes:**
- Added Flask-SQLAlchemy initialization
- Added automatic database table creation on app startup
- Imported models module

**Why:** SQLAlchemy needs to be initialized with the Flask app, and tables are created automatically.

### 4. [`Reservations/models.py`](Reservations/models.py:1)
**Changes:**
- Created complete database models using SQLAlchemy ORM:
  - `User` - User authentication
  - `Building` - Building information
  - `Room` - Room details with floor plans
  - `Reservation` - Booking records

**Why:** SQLAlchemy ORM provides a Pythonic way to interact with the database instead of raw SQL.

### 5. [`connection-with-DB.py`](connection-with-DB.py:1)
**Changes:**
- Completely rewritten to use SQLAlchemy queries
- Now demonstrates how to query all tables
- Shows proper Flask application context usage

**Why:** SQLite with SQLAlchemy uses different query syntax than raw MySQL connector.

### 6. [`init_db.py`](init_db.py:1) (NEW FILE)
**Changes:**
- Created database initialization script
- Populates database with sample data:
  - 2 users (demo_user, john_doe)
  - 2 buildings
  - 4 rooms with coordinates
  - 3 sample reservations

**Why:** Provides easy way to set up demo database with realistic data.

### 7. [`.env.example`](.env.example:1)
**Changes:**
- Removed MySQL connection variables
- Simplified to only Flask and SECRET_KEY configuration
- Added optional DATABASE_URL for custom SQLite location

**Why:** SQLite doesn't need host/user/password configuration.

### 8. [`QUICK_START.md`](QUICK_START.md:1)
**Changes:**
- Removed Step 4 (MySQL database setup)
- Added Step 5 (Initialize SQLite database with `init_db.py`)
- Updated all instructions to reflect SQLite usage
- Added section explaining SQLite benefits and limitations

**Why:** Different deployment process for SQLite vs MySQL.

## New Workflow

### Local Development:
```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Set up environment
cp .env.example .env
# Edit .env and add SECRET_KEY

# 3. Initialize database
python init_db.py

# 4. Run the app
python run.py
```

### PythonAnywhere Deployment:
```bash
# 1. Upload code (via Git or Files tab)
git clone https://github.com/yourusername/your-repo.git FlaskWWW
cd FlaskWWW

# 2. Create virtual environment
mkvirtualenv --python=/usr/bin/python3.10 flask-env
pip install -r requirements.txt

# 3. Configure environment
cp .env.example .env
nano .env  # Add SECRET_KEY

# 4. Initialize database
python init_db.py

# 5. Configure WSGI and reload app
```

## Database Schema

### Users Table
- id (Primary Key)
- username (Unique)
- email (Unique)
- password_hash
- created_at

### Buildings Table
- id (Primary Key)
- name
- address
- latitude
- longitude

### Rooms Table
- id (Primary Key)
- name
- building_id (Foreign Key)
- floor_number
- capacity
- description
- coordinates (JSON string)

### Reservations Table
- id (Primary Key)
- user_id (Foreign Key)
- room_id (Foreign Key)
- start_time
- end_time
- purpose
- status
- created_at
- updated_at

## Demo Credentials

After running `init_db.py`:
- **Username:** demo_user
- **Password:** demo123

## Testing the Migration

1. **Test database connection:**
   ```bash
   python connection-with-DB.py
   ```

2. **Test the app locally:**
   ```bash
   python run.py
   ```
   Visit: http://localhost:5000

3. **Verify database contents:**
   ```bash
   python -c "from Reservations import app, db; from Reservations.models import *; \
   with app.app_context(): print(f'Users: {User.query.count()}, Rooms: {Room.query.count()}')"
   ```

## SQLite Limitations (Important!)

✅ **Good for:**
- Demo/portfolio projects
- Development and testing
- Low-traffic applications
- Single-user scenarios

⚠️ **Not suitable for:**
- High-traffic production sites
- Multiple concurrent write operations
- Distributed/multi-server setups
- Applications requiring advanced database features

## Rollback to MySQL

If you need to switch back to MySQL:
1. Restore original versions of modified files from Git history
2. Install MySQL: `pip install mysql-connector-python`
3. Set up MySQL database and update `.env` with credentials
4. Run database migrations/initialization

## Next Steps

1. ✅ All files converted to SQLite
2. ✅ Sample data initialization script created
3. ✅ Documentation updated
4. 🔄 Test locally before deploying to PythonAnywhere
5. 🔄 Deploy to PythonAnywhere following updated QUICK_START.md

## Support

For issues or questions:
- Check [`QUICK_START.md`](QUICK_START.md:1) for deployment steps
- Check [`DEPLOYMENT.md`](DEPLOYMENT.md:1) for detailed documentation
- Review PythonAnywhere error logs if deployment fails