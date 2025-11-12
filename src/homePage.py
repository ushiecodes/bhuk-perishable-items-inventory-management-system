from ..db.server import connect_to_database
from ..auth.logIn import logIn
from ..auth.signUp import signUp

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
            logIn(connection)
        elif choice == '2' or choice == 'signup':
            print("Signup selected.")
            signUp(connection)
        elif choice == '3' or choice == 'exit':
            print("Exiting... Thank you for using Bhookh!")
            break
        else:
            print("Invalid choice. Please select a valid option.")

#<----------------<<HOMEPAGE & SERVER FUNCTION CALLING>>------------------>

try:
    connection = connect_to_database()
    print(connection)
    if connection:
        homePage(connection)
        connection.close()
except Exception as e:
    print(f"An error occurred: {e}")