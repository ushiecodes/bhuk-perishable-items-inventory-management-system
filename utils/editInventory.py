import mysql.connector
from datetime import timedelta
from ..db.query import readQuery
from ..src.menu import menu
from ..utils.insertItems import get_float, get_date

#<----------------<<EDIT INVENTORY FUNCTION>>------------------>

def edit_inventory(connection, owner_id):
    while True:
        item_id = input("Enter the item ID to edit (or 'q' to quit): ").strip()
        if item_id.lower() == 'q':
            menu(connection, owner_id)  # Return to the menu when the user chooses to quit
            break
            

        # Check if the item exists and belongs to the user
        query = f"SELECT * FROM inventory WHERE item_id = {item_id} AND owner_id = {owner_id} AND status = 'active'"
        result = readQuery(connection, query)

        if not result:
            print("Item not found or you do not have permission to edit this item.")
            continue

        # Prompt for new details
        new_name = input("Enter new item name: ").strip()
        new_quantity = int(input("Enter new quantity: "))
        new_price = get_float("Enter new price: $")
        new_mfg_date = get_date("Enter new manufacturing date (DD-MM-YY): ")
        new_exp_days = int(input("Enter new number of days until expiry: "))
        new_exp_date = new_mfg_date + timedelta(days=new_exp_days)
        new_total_price = new_price * new_quantity

        # Update the item in the inventory
        update_query = """
        UPDATE inventory
        SET item_name = %s, item_quantity = %s, item_price = %s, mfg_date = %s, exp_date = %s, total_price = %s, modified_at = CURRENT_TIMESTAMP
        WHERE item_id = %s AND owner_id = %s
        """
        data = (new_name, new_quantity, new_price, new_mfg_date.strftime('%Y-%m-%d'), new_exp_date.strftime('%Y-%m-%d'), new_total_price, item_id, owner_id)

        cursor = connection.cursor()
        try:
            cursor.execute(update_query, data)
            connection.commit()
            print("Item updated successfully!")
        except mysql.connector.Error as e:
            print(f"Error: {e}")
        finally:
            cursor.close()
