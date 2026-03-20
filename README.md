# Flask Room Reservation System

A web-based room reservation system built with Flask, featuring interactive floor plans and booking management.

## 🚀 Quick Start

### Local Development

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/FlaskWWW.git
   cd FlaskWWW
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env and add your SECRET_KEY
   python -c "import secrets; print(secrets.token_hex(32))"  # Generate SECRET_KEY
   ```

5. **Initialize database**
   ```bash
   python init_db.py
   ```

6. **Run the application**
   ```bash
   python run.py
   ```

7. **Access the app**
   - Open browser: http://localhost:5000
   - Demo login: `demo_user` / `demo123`

## 📦 Database

This project uses **SQLite** for easy setup and compatibility with free hosting platforms like PythonAnywhere.

- Database file: `reservations.db` (auto-created)
- ORM: Flask-SQLAlchemy
- Models: User, Building, Room, Reservation

### Database Schema

- **Users**: Authentication and user management
- **Buildings**: Building information with coordinates
- **Rooms**: Room details with floor plans (stored as JSON coordinates)
- **Reservations**: Booking records with time slots

## 🌐 Deployment

### PythonAnywhere (Free Tier)

Follow the step-by-step guide in [`QUICK_START.md`](QUICK_START.md:1)

**Key Points:**
- ✅ Works on free tier (SQLite included)
- ✅ No database server setup needed
- ✅ Perfect for demos and portfolios

### Alternative Platforms

- **Render.com**: Free tier with PostgreSQL
- **Railway.app**: Free tier with PostgreSQL/MySQL
- **Fly.io**: Free tier with PostgreSQL

See [`DEPLOYMENT.md`](DEPLOYMENT.md:1) for detailed deployment instructions.

## 📁 Project Structure

```
FlaskWWW/
├── Reservations/           # Main application package
│   ├── __init__.py        # App initialization & SQLAlchemy setup
│   ├── models.py          # Database models
│   ├── routes.py          # URL routes and views
│   ├── forms.py           # WTForms definitions
│   ├── static/            # CSS, images, JS
│   └── templates/         # HTML templates
├── config.py              # Configuration settings
├── run.py                 # Application entry point
├── wsgi.py               # WSGI configuration for deployment
├── init_db.py            # Database initialization script
├── connection-with-DB.py # Database connection test
├── requirements.txt      # Python dependencies
├── .env.example         # Environment variables template
├── QUICK_START.md       # Quick deployment guide
├── DEPLOYMENT.md        # Detailed deployment docs
└── SQLITE_MIGRATION.md  # MySQL to SQLite migration notes
```

## 🎨 Features

- **Interactive Floor Plans**: Click on rooms in building floor plans
- **Room Reservations**: Book rooms with date/time selection
- **User Authentication**: Register and login system
- **Building Management**: Multiple buildings with multiple floors
- **Map Integration**: Leaflet.js for building location display
- **Responsive Design**: Works on desktop and mobile

## 🖼️ Image Naming Convention

Floor plan images should follow this pattern:
```
<building_id>_<floor_number>.[jpg|png]
```

Examples:
- `1_1.jpg` - Building 1, Floor 1
- `2_1.png` - Building 2, Floor 1

## 🔧 Technologies

- **Backend**: Flask 2.3.3
- **Database**: SQLite with Flask-SQLAlchemy
- **Forms**: Flask-WTF, WTForms
- **Image Processing**: Pillow
- **Date Handling**: python-dateutil
- **Environment**: python-dotenv

## 📝 Migration Notes

This project was recently migrated from MySQL to SQLite for better compatibility with free hosting platforms. See [`SQLITE_MIGRATION.md`](SQLITE_MIGRATION.md:1) for details.

**SQLite Limitations:**
- ⚠️ Single write operation at a time
- ⚠️ Not suitable for high-traffic production
- ✅ Perfect for demos, portfolios, and development

## 🧪 Testing

Test database connection:
```bash
python connection-with-DB.py
```

## 📄 License

This project is for educational and demonstration purposes.

## 🤝 Contributing

This is a demo project, but suggestions and improvements are welcome!

---

**Need help?** Check out:
- [`QUICK_START.md`](QUICK_START.md:1) - Fast deployment guide
- [`DEPLOYMENT.md`](DEPLOYMENT.md:1) - Detailed documentation
- [`SQLITE_MIGRATION.md`](SQLITE_MIGRATION.md:1) - Database migration info