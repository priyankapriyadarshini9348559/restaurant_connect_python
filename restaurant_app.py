import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="resturant"
)

cursor = conn.cursor()
print("mysql server connected successfully")


# -----------------------------------
# SHOW MENU
# -----------------------------------
def show_menu():
    cursor.execute("SELECT * FROM menu")
    rows = cursor.fetchall()
    print("\n--- MENU ---")
    for row in rows:
        print(f"Item ID: {row[0]}, Name: {row[1]}, Price: {row[2]}")


# -----------------------------------
# SHOW CUSTOMERS
# -----------------------------------
def show_customers():
    cursor.execute("SELECT * FROM customer")
    rows = cursor.fetchall()
    print("\n--- CUSTOMERS ---")
    for row in rows:
        print(f"Customer ID: {row[0]}, Name: {row[1]}, Phone: {row[2]}")


# -----------------------------------
# ADD ORDER
# -----------------------------------
def add_order(order_id, customer_id, item_id, quantity):
    query = """
        INSERT INTO orders (order_id, customer_id, item_id, quantity)
        VALUES (%s, %s, %s, %s)
    """
    data = (order_id, customer_id, item_id, quantity)
    cursor.execute(query, data)
    conn.commit()
    print("Order Placed Successfully!")



while True:
    print("\n===== RESTAURANT APP =====")
    print("1. Show Menu")
    print("2. Show Customers")
    print("3. Add Order")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        show_menu()

    elif choice == 2:
        show_customers()

    elif choice == 3:
        oid = int(input("Order ID: "))
        cid = int(input("Customer ID: "))
        iid = int(input("Item ID: "))
        qty = int(input("Quantity: "))
        add_order(oid, cid, iid, qty)

    elif choice == 4:
        print("Exiting...")
        break

    else:
        print("Invalid choice. Try again.")

cursor.close()
conn.close()
