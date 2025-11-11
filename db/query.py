import mysql
from mysql.connector import Error

#<----------------<<EXECUTE QUERY FUNCTION>>------------------>

def executeQuery(connection, query, data=None):
    cursor = connection.cursor()
    try:
        if data:
            cursor.execute(query, data)
        else:
            cursor.execute(query)
        connection.commit()
        print("Query Successfully Executed!")
    except mysql.connector.Error as e:
        print(f"Error: {e}")
    finally:
        cursor.close()

#<----------------<<READ QUERY FUNCTION>>------------------>

def readQuery(connection, query, data=None):
    cursor = connection.cursor()
    result = None
    
    try:
        if data:
            cursor.execute(query, data)
        else:
            cursor.execute(query)
        result = cursor.fetchall()
        return result
    except mysql.connector.Error as e:
        print(f"Error: {e}")
    finally:
        cursor.close()

#<----------------<<END>>------------------>