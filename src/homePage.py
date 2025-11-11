from db.server import connection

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
            # Importing loginPage function
            pass
        elif choice == '2' or choice == 'signup':
            # Importing signupPage function
            pass
        elif choice == '3' or choice == 'exit':
            print("Exiting... Thank you for using Bhookh!")
            break
        else:
            print("Invalid choice. Please select a valid option.")

#<----------------<<HOMEPAGE FUNCTION CALLING>>------------------>

homePage(connection)