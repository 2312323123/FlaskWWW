"""
WSGI configuration file for PythonAnywhere deployment.

This file should be used in the PythonAnywhere web app configuration.
Update the path in the WSGI configuration file on PythonAnywhere to point to this file.
"""

import sys
import os

# Add your project directory to the sys.path
# IMPORTANT: Update this path to match your PythonAnywhere directory structure
# Example: /home/yourusername/FlaskWWW
project_home = '/home/yourusername/FlaskWWW'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Set environment variables for production
os.environ['FLASK_ENV'] = 'production'

# Import the Flask app
from run import app as application

# For debugging (remove in production)
# application.debug = False
