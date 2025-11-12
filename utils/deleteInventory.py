import mysql.connector
from ..db.query import readQuery
from ..src.menu import menu

#<----------------<<DELETE INVENTORY FUNCTION>>------------------>

def delete_items(connection, owner_id):
    while True:
        item_id = input("Enter the item ID to delete (or 'q' to quit): ").strip()
        if item_id.lower() == 'q':
            menu(connection, owner_id)  # Return to the menu when the user chooses to quit
            break

        # Check if the item exists and belongs to the user
        query = f"SELECT * FROM inventory WHERE item_id = {item_id} AND owner_id = {owner_id} AND status = 'active'"
        result = readQuery(connection, query)

        if not result:
            print("Item not found or you do not have permission to delete this item.")
            continue

        # Confirm deletion
        confirm = input("Are you sure you want to delete this item? (y/n): ").strip().lower()
        if confirm == 'y':
            # Mark the item as deleted
            delete_query = """
            UPDATE inventory
            SET status = 'deleted', modified_at = CURRENT_TIMESTAMP
            WHERE item_id = %s AND owner_id = %s
            """
            data = (item_id, owner_id)

            cursor = connection.cursor()
            try:
                cursor.execute(delete_query, data)
                connection.commit()
                print("Item deleted successfully!")
            except mysql.connector.Error as e:
                print(f"Error: {e}")
            finally:
                cursor.close()
        else:
            print("Deletion cancelled.")