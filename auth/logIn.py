import bcrypt
from ..db.query import readQuery, executeQuery
from ..src.menu import menu

#<----------------<<LOGIN FUNCTION>>------------------>

def logIn(connection):
    while True:
        username = input("Enter your username: ").strip()
        password = input("Enter your password: ").strip()

        # Retrieve the hashed password from the database
        query = f"SELECT user_id, password FROM user WHERE username = '{username}'"
        result = readQuery(connection, query)

        if result:
            user_id, hashed_password = result[0]  # Get the user ID and hashed password

            # Verify the entered password against the hashed password
            if bcrypt.checkpw(password.encode('utf-8'), hashed_password.encode('utf-8')):
                print("Login successful!")
                menu(connection, user_id)  # Pass connection and user_id to menu
                break
            else:
                print("Invalid password. Please try again.")
        else:
            print("Invalid username. Please try again.")