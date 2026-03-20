# PythonAnywhere Deployment Guide

This guide will help you deploy your Flask reservation system to PythonAnywhere.

## Prerequisites

1. Create a free account at [PythonAnywhere](https://www.pythonanywhere.com)
2. Have your code ready (this repository)

## Step 1: Upload Your Code to PythonAnywhere

### Option A: Using Git (Recommended)

1. Open a **Bash console** on PythonAnywhere
2. Clone your repository:
   ```bash
   git clone https://github.com/yourusername/your-repo.git FlaskWWW
   cd FlaskWWW
   ```

### Option B: Manual Upload

1. Go to the **Files** tab on PythonAnywhere
2. Upload all your project files to `/home/yourusername/FlaskWWW`
3. Maintain the same directory structure

## Step 2: Set Up a Virtual Environment

1. Open a **Bash console** on PythonAnywhere
2. Navigate to your project directory:
   ```bash
   cd ~/FlaskWWW
   ```

3. Create a virtual environment:
   ```bash
   mkvirtualenv --python=/usr/bin/python3.10 flask-env
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Step 3: Set Up MySQL Database

1. Go to the **Databases** tab on PythonAnywhere
2. Set a MySQL password (if you haven't already)
3. Create a new database named: `yourusername$for_project`
4. Note your database details:
   - **Host**: `yourusername.mysql.pythonanywhere-services.com`
   - **Username**: `yourusername`
   - **Database name**: `yourusername$for_project`

5. Import your database schema:
   - Click on the database name
   - Use the console to create tables or import SQL dump

## Step 4: Configure Environment Variables

1. Open a **Bash console**
2. Create a `.env` file in your project directory:
   ```bash
   cd ~/FlaskWWW
   nano .env
   ```

3. Add your configuration (replace with your actual values):
   ```
   FLASK_ENV=production
   SECRET_KEY=generate-a-random-secret-key-here
   DB_HOST=yourusername.mysql.pythonanywhere-services.com
   DB_USER=yourusername
   DB_PASSWORD=your-mysql-password
   DB_NAME=yourusername$for_project
   ```

4. Save and exit (Ctrl+X, then Y, then Enter)

5. Generate a secure SECRET_KEY:
   ```bash
   python3 -c "import secrets; print(secrets.token_hex(32))"
   ```
   Copy the output and use it as your SECRET_KEY

## Step 5: Configure WSGI File

1. Go to the **Web** tab on PythonAnywhere
2. Click **Add a new web app**
3. Choose **Manual configuration** (not Flask)
4. Select **Python 3.10**
5. Click through to create the app

6. In the **Code** section, click on the WSGI configuration file link
7. **Delete all existing content** and replace with:

   ```python
   import sys
   import os

   # Add your project directory to the sys.path
   project_home = '/home/yourusername/FlaskWWW'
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

8. **Important**: Replace `yourusername` with your actual PythonAnywhere username
9. Save the file

## Step 6: Configure Virtual Environment

1. Still in the **Web** tab, scroll to the **Virtualenv** section
2. Enter the path to your virtual environment:
   ```
   /home/yourusername/.virtualenvs/flask-env
   ```
3. Click the checkmark to save

## Step 7: Configure Static Files

1. In the **Static files** section, add:
   - **URL**: `/static/`
   - **Directory**: `/home/yourusername/FlaskWWW/Reservations/static/`

## Step 8: Reload and Test

1. Click the green **Reload** button at the top of the Web tab
2. Click on your app URL (e.g., `yourusername.pythonanywhere.com`)
3. Your app should now be live!

## Troubleshooting

### Check Error Logs

1. Go to the **Web** tab
2. Click on **Error log** link
3. Check for any errors

### Common Issues

**Import errors:**
- Make sure all dependencies are installed in the virtual environment
- Check that the virtual environment path is correct

**Database connection errors:**
- Verify database credentials in `.env` file
- Ensure database exists and is accessible
- Check that `python-dotenv` is installed

**Static files not loading:**
- Verify static files path in Web tab configuration
- Check file permissions

**500 Internal Server Error:**
- Check error logs for details
- Verify WSGI configuration
- Ensure SECRET_KEY is set in production

### Testing Database Connection

Open a Bash console and test:
```bash
cd ~/FlaskWWW
workon flask-env
python connection-with-DB.py
```

## Updating Your App

When you make changes:

1. Upload new files or pull from Git:
   ```bash
   cd ~/FlaskWWW
   git pull
   ```

2. Install any new dependencies:
   ```bash
   workon flask-env
   pip install -r requirements.txt
   ```

3. Reload your web app from the Web tab

## Security Notes

- **Never commit `.env` file** to Git (it's in `.gitignore`)
- Use strong, unique SECRET_KEY in production
- Keep database credentials secure
- Regularly update dependencies for security patches

## Free Tier Limitations

- 512MB disk space
- 100 seconds/day CPU time
- App sleeps after inactivity
- One web app only
- MySQL database limited to 20MB

## Need Help?

- PythonAnywhere Help: https://help.pythonanywhere.com/
- PythonAnywhere Forums: https://www.pythonanywhere.com/forums/
- Flask Documentation: https://flask.palletsprojects.com/

---

**Your app will be available at:** `https://yourusername.pythonanywhere.com`