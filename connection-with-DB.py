import mysql.connector
from config import config
import os

# Get configuration based on environment
env = os.environ.get('FLASK_ENV', 'development')
app_config = config.get(env, config['default'])

connection = mysql.connector.connect(
    user=app_config.DB_USER,
    password=app_config.DB_PASSWORD,
    host=app_config.DB_HOST,
    database=app_config.DB_NAME,
    auth_plugin='mysql_native_password'
)

query = 'SELECT * FROM users'

cursor = connection.cursor()
cursor.execute(query)
for row in cursor:
    print(row)

connection.close()

