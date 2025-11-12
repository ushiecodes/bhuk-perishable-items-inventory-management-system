import bcrypt
from ..db.query import readQuery, executeQuery
from ..src.menu import menu

#<----------------<<SIGNUP FUNCTION>>------------------>

def signUp(connection):
    while True:
        username = input("Enter a new username: ").strip()
        password = input("Enter a new password: ").strip()

        # Check if the username already exists
        query = "SELECT * FROM user WHERE username = %s"
        result = readQuery(connection, query, (username,))

        if result:
            print("Username already exists. Please try a different one.")
        else:
            # Hash the password
            hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

            # Insert the new user into the database
            insert_query = """
            INSERT INTO user (username, password)
            VALUES (%s, %s)
            """
            data = (username, hashed_password.decode('utf-8'))
            executeQuery(connection, insert_query, data)

            # Get the new user's ID
            user_id_query = "SELECT user_id FROM user WHERE username = %s"
            user_id_result = readQuery(connection, user_id_query, (username,))
            if user_id_result:
                user_id = user_id_result[0][0]
            else:
                print("Error retrieving user ID.")
                return

            # Prompt for subscription plan
            while True:
                print("Choose a subscription plan:")
                print("1. Monthly")
                print("2. Half-Yearly")
                print("3. Yearly")
                plan_choice = input("Enter your choice: ").strip()

                if plan_choice == '1':
                    plan_type = 'Monthly'
                elif plan_choice == '2':
                    plan_type = 'Half-Yearly'
                elif plan_choice == '3':
                    plan_type = 'Yearly'
                else:
                    print("Invalid choice. Please try again.")
                    continue

                # Insert subscription details
                insert_subscription_query = """
                INSERT INTO subscription (subscriber_id, plan_type)
                VALUES (%s, %s)
                """
                executeQuery(connection, insert_subscription_query, (user_id, plan_type))
                print("Signup and subscription successful!")
                
                # Return to the menu with the correct arguments
                menu(connection, user_id)
                break
            break