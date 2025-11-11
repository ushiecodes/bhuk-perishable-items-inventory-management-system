import os
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv
load_dotenv()

#<----------------<<SERVER CONNECTION FUNCTION>>------------------>
def connect (db_host, db_user, db_pass, db_name):
    connection = None
    try:
        connection = mysql.connector.connect(
            host=db_host,
            user=db_user,
            password=db_pass,
            database=db_name
        )
        print(f"Connection to {db_name} DB successful!")
    except Error as e:
        print(f"Error: {e}")
    return connection

db_host = os.getenv('DB_HOST')
db_user = os.getenv('DB_USER')
db_pass = os.getenv('DB_PASSWORD')
db_name = os.getenv('DB_NAME')

#<----------------<<SERVER CONNECTION FUNCTION CALLING>>------------------>
connection = connect(db_host, db_user, db_pass, db_name)
if connection is None:
    print("Failed to connect to the database. Please check your connection settings.")
    exit(1)