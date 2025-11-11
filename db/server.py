import os
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv
load_dotenv()

#<----------------<<SERVER CONNECTION FUNCTION>>------------------>
def connect_to_database():
    connection = None
    try:
        db_host = os.getenv('DB_HOST')
        db_user = os.getenv('DB_USER')
        db_pass = os.getenv('DB_PASSWORD')
        db_name = os.getenv('DB_NAME')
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

#<----------------<<SERVER CONNECTION FUNCTION CALLING>>------------------>
if __name__ == '__main__':
    connection = connect_to_database()
    if connection is None:
        print("Failed to connect to the database. Please check your connection settings.")
        exit(1)