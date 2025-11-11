import sys
import os

# Add the project root directory to the Python path
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, project_root)

import db.server
import auth.logIn
import auth.signUp

#<----------------<<FHOMEPAGE FUNCTION>>------------------>

def homePage(connection):
    while True:
        print("\n--- Welcome to Bhookh | An Inventory Management System for Perishable Items ---")
        print("Please select an option:")
        print("1. Login")
        print("2. Signup")
        print("3. Exit")
        
        choice = input("Please select an option: ").strip().lower() 
        
        if choice == '1' or choice == 'login':
            print("Login selected.")
            auth.logIn.logIn(connection)
        elif choice == '2' or choice == 'signup':
            print("Signup selected.")
            auth.signUp.signUp(connection)
        elif choice == '3' or choice == 'exit':
            print("Exiting... Thank you for using Bhookh!")
            break
        else:
            print("Invalid choice. Please select a valid option.")

#<----------------<<HOMEPAGE FUNCTION CALLING>>------------------>

if __name__ == "__main__":
    connection = db.server.connect_to_database()
    if connection:
        homePage(connection)
        connection.close()
