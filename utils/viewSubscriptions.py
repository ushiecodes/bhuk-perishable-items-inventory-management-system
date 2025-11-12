from datetime import datetime
import mysql.connector
from ..db.query import readQuery
from ..src.menu import menu

# <----------------<<VIEW SUBSCRIPTION FUNCTION>>------------------>

def view_subscriptions(connection, owner_id):
    # Query to get the current subscription
    query = f"""
    SELECT plan_type, start_date, end_date
    FROM subscription
    WHERE subscriber_id = {owner_id}
    """
    result = readQuery(connection, query)

    if result:
        plan_type, start_date, end_date = result[0]
        current_date = datetime.now()

        # Determine status based on end_date
        if end_date is None:
            status = "unknown (end date not set)"
        else:
            status = "active" if current_date <= end_date else "expired"

        print("\nYour Subscription:")
        print(f"Plan Type: {plan_type}")
        print(f"Status: {status}")
        print(f"Activation Date: {start_date.strftime('%d-%m-%Y')}")
        if end_date is not None:
            print(f"Expiry Date: {end_date.strftime('%d-%m-%Y')}")
        else:
            print("Expiry Date: Not set")

        # Option to switch plans
        switch = input("Do you want to switch plans? (y/n): ").strip().lower()
        if switch == 'y':
            while True:
                print("Choose a new subscription plan:")
                print("1. Monthly")
                print("2. Half-Yearly")
                print("3. Yearly")
                plan_choice = input("Enter your choice: ").strip()

                if plan_choice == '1':
                    new_plan_type = 'Monthly'
                elif plan_choice == '2':
                    new_plan_type = 'Half-Yearly'
                elif plan_choice == '3':
                    new_plan_type = 'Yearly'
                else:
                    print("Invalid choice. Please try again.")
                    continue

                # Update the subscription plan
                update_subscription(connection, owner_id, new_plan_type)
                break
        # Return to the menu after updating or if no switch is made
        menu(connection, owner_id)
    else:
        print("No subscription found.")
        menu(connection, owner_id)      
        
#<----------------<<UPDATE SUBSCRIPTION FUNCTION>>------------------>

def update_subscription(connection, owner_id, plan_type):
    # Define validity in days for each plan
    validity_days = {'Monthly': 30, 'Half-Yearly': 180, 'Yearly': 360}
    end_date_query = f"DATE_ADD(CURRENT_TIMESTAMP, INTERVAL {validity_days[plan_type]} DAY)"

    # Update the subscription plan
    update_query = f"""
    UPDATE subscription
    SET plan_type = %s, start_date = CURRENT_TIMESTAMP, end_date = {end_date_query}
    WHERE subscriber_id = %s
    """
    data = (plan_type, owner_id)

    cursor = connection.cursor()
    try:
        cursor.execute(update_query, data)
        connection.commit()
        print("Subscription plan updated successfully!")
    except mysql.connector.Error as e:
        print(f"Error: {e}")
    finally:
        cursor.close()