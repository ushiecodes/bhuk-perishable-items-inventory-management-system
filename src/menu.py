#<----------------<<MENU FUNCTION>>------------------>

def menu(connection, owner_id,):
    while True:
        print("\n--- Inventory Management Menu ---")
        print("Please select an option:")
        print("1. Insert Items")
        print("2. View Inventory")
        print("3. Edit Inventory")
        print("4. Delete Items")
        print("5. View Subscriptions")
        print("q. Exit")

        choice = input("Please select an option: ").strip()

        if choice == '1':
            print("Insert Items selected.")
            insert_items(connection, owner_id)
        elif choice == '2':
            print("View Inventory selected.")
            view_inventory(connection, owner_id)
        elif choice == '3':
            print("Edit Inventory selected.")
            edit_inventory(connection, owner_id)
        elif choice == '4':
            print("Delete Items selected.")
            delete_items(connection, owner_id)
        elif choice =='5':
            print("View Subscriptions Selected")
            view_subscriptions(connection, owner_id)
        elif choice == 'q':
            print("Exiting. Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")

#<----------------<<UTILITY IMPORTS>>------------------>

from ..utils.insertItems import insert_items
from ..utils.viewInventory import view_inventory
from ..utils.editInventory import edit_inventory
from ..utils.deleteInventory import delete_items
from ..utils.viewSubscriptions import view_subscriptions