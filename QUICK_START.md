# Quick Start Guide - PythonAnywhere Deployment (SQLite)

Follow these steps in order. Don't skip ahead!

**Note:** This guide uses SQLite database which works on PythonAnywhere's free tier. SQLite is perfect for demo/portfolio projects but has limitations for production use (see notes at the end).

## Step 1: Upload Your Code First

### Option A: Using Git (Easiest)

1. **Push your code to GitHub** (if not already there):
   ```bash
   # On your local computer
   git add .
   git commit -m "Prepare for PythonAnywhere deployment"
   git push origin main
   ```

2. **On PythonAnywhere**:
   - Click **"Consoles"** tab
   - Click **"Bash"** to open a new console
   - Run these commands:
   ```bash
   git clone https://github.com/yourusername/your-repo.git FlaskWWW
   cd FlaskWWW
   ls
   ```
   - You should see your files listed

### Option B: Manual Upload (If no Git)

1. **On PythonAnywhere**:
   - Click **"Files"** tab
   - Click **"Upload a file"**
   - Upload ALL your project files maintaining the structure:
     ```
     FlaskWWW/
     ├── run.py
     ├── config.py
     ├── requirements.txt
     ├── wsgi.py
     ├── init_db.py
     ├── .env.example
     ├── Reservations/
     │   ├── __init__.py
     │   ├── routes.py
     │   ├── forms.py
     │   ├── models.py
     │   ├── static/
     │   └── templates/
     ```

## Step 2: Create Web App (AFTER uploading code)

1. Click **"Web"** tab
2. Click **"Add a new web app"**
3. Click **"Next"** (ignore the domain name for now)
4. Select **"Manual configuration"** (NOT Flask quickstart!)
5. Select **"Python 3.10"**
6. Click **"Next"** through to finish

## Step 3: Set Up Virtual Environment

1. Go back to **"Consoles"** tab
2. Open a **Bash** console
3. Run these commands ONE AT A TIME:
   ```bash
   cd ~/FlaskWWW
   mkvirtualenv --python=/usr/bin/python3.10 flask-env
   pip install -r requirements.txt
   ```
   - Wait for each command to finish before running the next
   - The `pip install` will take 1-2 minutes

## Step 4: Configure Environment Variables

1. Go to **"Consoles"** tab
2. Open a **Bash** console (or use existing one)
3. Run these commands:
   ```bash
   cd ~/FlaskWWW
   cp .env.example .env
   nano .env
   ```

4. Edit the file to look like this:
   ```
   FLASK_ENV=production
   SECRET_KEY=paste-generated-key-here
   ```

5. Generate a SECRET_KEY:
   - Press `Ctrl+X` to exit nano (say No to save)
   - Run: `python3 -c "import secrets; print(secrets.token_hex(32))"`
   - Copy the output
   - Run: `nano .env` again
   - Paste the key after `SECRET_KEY=`

6. Save and exit:
   - Press `Ctrl+X`
   - Press `Y`
   - Press `Enter`

## Step 5: Initialize Database

1. Still in the **Bash** console, run:
   ```bash
   workon flask-env
   python init_db.py
   ```
   - This creates the SQLite database and populates it with sample data
   - You should see: "✅ Database initialized successfully!"
   - Demo credentials will be displayed

## Step 6: Configure WSGI

1. Go to **"Web"** tab
2. Scroll to **"Code"** section
3. Click the **WSGI configuration file** link (blue text)
4. **DELETE EVERYTHING** in the file
5. Paste this (replace `Poster3355` with your username):
   ```python
   import sys
   import os

   # Add your project directory to the sys.path
   project_home = '/home/Poster3355/FlaskWWW'
   if project_home not in sys.path:
       sys.path.insert(0, project_home)

   # Set environment variables for production
   os.environ['FLASK_ENV'] = 'production'

   # Load environment variables from .env file
   from dotenv import load_dotenv
   load_dotenv(os.path.join(project_home, '.env'))

   # Import the Flask app
   from run import app as application
   ```
6. Click **"Save"** (top right)

## Step 7: Configure Virtual Environment Path

1. Still on **"Web"** tab
2. Scroll to **"Virtualenv"** section
3. Enter: `/home/Poster3355/.virtualenvs/flask-env`
   (Replace `Poster3355` with your username)
4. Click the checkmark ✓

## Step 8: Configure Static Files

1. Still on **"Web"** tab
2. Scroll to **"Static files"** section
3. Click **"Enter URL"** and type: `/static/`
4. Click **"Enter path"** and type: `/home/Poster3355/FlaskWWW/Reservations/static/`
   (Replace `Poster3355` with your username)
5. Click the checkmark ✓

## Step 9: Launch Your App!

1. Scroll to the top of the **"Web"** tab
2. Click the big green **"Reload Poster3355.pythonanywhere.com"** button
3. Wait 10 seconds
4. Click your app URL: **Poster3355.pythonanywhere.com**

## If Something Goes Wrong

1. Click **"Error log"** link on Web tab
2. Read the last few lines
3. Common fixes:
   - **Import errors**: Check virtualenv path is correct
   - **Database errors**: Run `python init_db.py` again
   - **500 error**: Check WSGI file has correct username
   - **Module not found**: Run `pip install -r requirements.txt` again

## Your App is Live! 🎉

Visit: **https://Poster3355.pythonanywhere.com**

**Demo Login Credentials:**
- Username: `demo_user`
- Password: `demo123`

---

## About SQLite for This Demo

**Why SQLite?**
- ✅ Works on PythonAnywhere free tier (MySQL requires paid plan)
- ✅ No separate database server needed
- ✅ Perfect for demos and portfolios
- ✅ Easy to set up and manage

**SQLite Limitations (for production):**
- ⚠️ Only one write operation at a time (concurrency issues)
- ⚠️ Not suitable for high-traffic sites
- ⚠️ Limited to single server (no distributed setup)

**For Production:** Consider upgrading to PythonAnywhere paid plan (MySQL) or deploying to platforms like Render.com or Railway.app (free PostgreSQL).

---

**Need more details?** See [`DEPLOYMENT.md`](DEPLOYMENT.md:1) for complete documentation.