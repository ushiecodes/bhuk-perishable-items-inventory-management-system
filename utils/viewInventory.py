from ..db.query import readQuery
from ..src.menu import menu

#<----------------<<VIEW INVENTORY FUNCTION>>------------------>

def view_inventory(connection, owner_id):
    query = f"SELECT item_id, item_name, item_quantity, item_price, mfg_date, exp_date, total_price FROM inventory WHERE owner_id = {owner_id} AND status = 'active'"
    result = readQuery(connection, query)

    if result:
        print("\nYour Inventory:")
        print("---------------------------------------------------------------")
        print("ID | Item | Quantity | Price | Mfg Date | Expiry Date | Total")
        print("---------------------------------------------------------------")
        for (item_id, item_name, item_quantity, item_price, mfg_date, exp_date, total_price) in result:
            print(f"{item_id} | {item_name} | {item_quantity} | ${item_price:.2f} | "
                  f"{mfg_date.strftime('%d-%m-%y')} | {exp_date.strftime('%d-%m-%y')} | ${total_price:.2f}")
    else:
        print("Your inventory is empty.")
    
    # Return to the menu after viewing the inventory
    menu(connection, owner_id)