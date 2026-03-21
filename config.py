import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Base configuration"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or '728169f6a1448fba21d5312b'
    
    # SQLAlchemy configuration
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Flask configuration
    DEBUG = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    # SQLite database for development
    basedir = os.path.abspath(os.path.dirname(__file__))
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///' + os.path.join(basedir, 'reservations.db')

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    # In production, use SECRET_KEY from environment or fall back to a default
    # For better security, set SECRET_KEY in .env file or WSGI configuration
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'fallback-secret-key-change-in-production-728169f6a1448fba21d5312b'
    
    # SQLite database for production (on PythonAnywhere)
    basedir = os.path.abspath(os.path.dirname(__file__))
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///' + os.path.join(basedir, 'reservations.db')

# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
