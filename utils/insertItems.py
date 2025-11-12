import mysql.connector
from datetime import datetime, timedelta
from ..src.menu import menu

#<----------------<<INSERT ITEMS FUNCTIONS>>------------------>
def get_float(prompt):
    while True: #always True until error occurs
        try:
            return float(input(prompt)) #returns the value back
        except ValueError:
            print("Invalid input! Please enter a valid number...")

def get_date(prompt):
    while True: #always True until error occurs
        try:
            date_str = input(prompt)
            return datetime.strptime(date_str, "%d-%m-%y") #returns the value back
        except ValueError: 
            print("Invalid date format! Please enter in DD-MM-YY format...")

def insert_items(connection, owner_id):
    while True:
        item = input("Enter item name (press q to quit): ").strip()
        if item.lower() == "q":
            print("returning back to menu...")
            menu(connection, owner_id)  # Return to the menu when the user chooses to quit
            break

        quantity = int(input("Enter quantity: "))
        price = get_float("Enter the price of 1 unit: $")
        mfg_date = get_date("Enter the Manufacturing date (in DD-MM-YY): ")
        exp_days = int(input("Enter the number of days until expiry: "))
        exp_date = mfg_date + timedelta(days=exp_days)
        total_price = price * quantity

        # Insert the item into the inventory table using parameterized query
        insert_query = """
        INSERT INTO inventory (owner_id, item_name, item_quantity, item_price, mfg_date, exp_date, total_price, status)
        VALUES (%s, %s, %s, %s, %s, %s, %s, 'active')
        """
        data = (owner_id, item, quantity, price, mfg_date.strftime('%Y-%m-%d'), exp_date.strftime('%Y-%m-%d'), total_price)

        cursor = connection.cursor()
        try:
            cursor.execute(insert_query, data)
            connection.commit()
            print(f"Item added: {item}, Quantity: {quantity}, Price: ${price:.2f}, "
                  f"Mfg Date: {mfg_date.strftime('%d-%m-%y')}, Expiry Date: {exp_date.strftime('%d-%m-%y')}")
        except mysql.connector.Error as e:
            print(f"Error: {e}")
        finally:
            cursor.close()