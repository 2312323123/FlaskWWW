# Local Setup Guide - Test Your Flask App

Follow these steps to run the Flask app on your local machine (macOS).

## Step 1: Install Dependencies

Open Terminal and navigate to your project directory:

```bash
cd ~/Documents/trash/FlaskWWW
```

Install all required packages:

```bash
pip install -r requirements.txt
```

**Expected output:** You should see packages being installed (Flask, Flask-SQLAlchemy, etc.)

## Step 2: Set Up Environment Variables

Create your `.env` file:

```bash
cp .env.example .env
```

Generate a SECRET_KEY and add it to `.env`:

```bash
# Generate a secret key
python3 -c "import secrets; print(secrets.token_hex(32))"
```

Copy the output, then edit `.env`:

```bash
nano .env
```

Your `.env` should look like this:
```
FLASK_ENV=development
SECRET_KEY=paste-your-generated-key-here
```

Save and exit (Ctrl+X, then Y, then Enter)

## Step 3: Initialize Database

Create the SQLite database with sample data:

```bash
python3 init_db.py
```

**Expected output:**
```
Creating database tables...
Creating sample users...
Creating sample buildings...
Creating sample rooms...
Creating sample reservations...

✅ Database initialized successfully!
Created 2 users
Created 2 buildings
Created 4 rooms
Created 3 reservations

Demo credentials:
  Username: demo_user
  Password: demo123
```

**What this does:**
- Creates `reservations.db` file in your project directory
- Populates it with sample users, buildings, rooms, and reservations

## Step 4: Test Database Connection (Optional)

Verify the database was created correctly:

```bash
python3 connection-with-DB.py
```

**Expected output:**
```
=== Users ===
ID: 1, Username: demo_user, Email: demo@example.com
ID: 2, Username: john_doe, Email: john@example.com

=== Buildings ===
ID: 1, Name: Building 1
ID: 2, Name: Katedra Wawelska / Building 2

=== Rooms ===
ID: 1, Name: Room 1, Building: 1, Floor: 1
ID: 2, Name: Room 1_2, Building: 1, Floor: 1
ID: 3, Name: Room 2, Building: 1, Floor: 2
ID: 4, Name: Room 3, Building: 2, Floor: 1

=== Reservations ===
ID: 1, Room: 1, User: 1, Start: 2026-03-21 10:00:00, End: 2026-03-21 12:00:00
ID: 2, Room: 2, User: 2, Start: 2026-03-22 14:00:00, End: 2026-03-22 16:00:00
ID: 3, Room: 4, User: 1, Start: 2026-03-23 09:00:00, End: 2026-03-23 11:00:00
```

## Step 5: Run the Flask App

Start the development server:

```bash
python3 run.py
```

**Expected output:**
```
 * Serving Flask app 'Reservations'
 * Debug mode: on
WARNING: This is a development server. Do not use it in a production deployment.
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
 * Restarting with stat
 * Debugger is active!
```

## Step 6: Access the App

Open your web browser and go to:

**http://localhost:5000** or **http://127.0.0.1:5000**

### Available Pages:

1. **Home Page**: http://localhost:5000/
2. **Building List**: http://localhost:5000/list/
3. **Map View**: http://localhost:5000/mapa/
4. **Rooms (Building 1, Floor 1)**: http://localhost:5000/rooms/1/1
5. **Rooms (Building 2, Floor 1)**: http://localhost:5000/rooms/2/1
6. **Login**: http://localhost:5000/login/
7. **Register**: http://localhost:5000/register
8. **Reservations**: http://localhost:5000/reservations/

### Test Login:
- **Username**: demo_user
- **Password**: demo123

## Step 7: Stop the Server

When you're done testing, press **Ctrl+C** in the Terminal to stop the server.

## Troubleshooting

### Problem: "ModuleNotFoundError: No module named 'flask'"

**Solution:** Install dependencies again:
```bash
pip install -r requirements.txt
```

### Problem: "No such file or directory: 'reservations.db'"

**Solution:** Run the database initialization:
```bash
python3 init_db.py
```

### Problem: "SECRET_KEY environment variable must be set"

**Solution:** Make sure you created `.env` file with SECRET_KEY:
```bash
cp .env.example .env
python3 -c "import secrets; print(secrets.token_hex(32))"
# Copy the output and add to .env
```

### Problem: Port 5000 already in use

**Solution:** Either:
1. Stop the other process using port 5000
2. Or run on a different port:
```bash
flask run --port 5001
```

### Problem: "ImportError: cannot import name 'db'"

**Solution:** This means there's a circular import. Make sure you're running from the project root directory:
```bash
cd ~/Documents/trash/FlaskWWW
python3 run.py
```

## Quick Reset

If you want to start fresh with a clean database:

```bash
# Remove old database
rm reservations.db

# Recreate with fresh data
python3 init_db.py

# Run the app
python3 run.py
```

## File Locations

After setup, you should have:
- ✅ `.env` - Your environment variables (SECRET_KEY)
- ✅ `reservations.db` - SQLite database file (auto-created)
- ✅ All Python packages installed

## Next Steps

Once you've confirmed it works locally:
1. Push your code to GitHub
2. Follow [`QUICK_START.md`](QUICK_START.md:1) to deploy to PythonAnywhere
3. Or deploy to Render.com/Railway.app for free PostgreSQL

---

**Need help?** Check:
- [`README.md`](README.md:1) - Project overview
- [`QUICK_START.md`](QUICK_START.md:1) - PythonAnywhere deployment
- [`SQLITE_MIGRATION.md`](SQLITE_MIGRATION.md:1) - Database details