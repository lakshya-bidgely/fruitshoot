import mysql.connector as MyConn

mydb = MyConn.connect(host="localhost", user="root", password="fruitshoot@123", database="fruitshoot")
db_cursor = mydb.cursor()

class Item:
    def __init__(self, name, price, qty):
        self.name = name
        self.price = price
        self.qty = qty

class Cart:
    def __init__(self):
        self.itemsincart = []

    def addItems(self, item):
        self.itemsincart.append([item.name, item.price, item.qty])

    def displayCart(self):
        print(self.itemsincart)

def _checkout(cart, current_id):
    address = input("Enter your address: ")
    db_cursor.execute("SELECT MAX(order_id) FROM orders")
    maximum = db_cursor.fetchone()
    order_id = 1 if maximum[0] is None else maximum[0] + 1
    values = [
        (order_id, listh[0], listh[1], listh[2], current_id, address)
        for listh in cart.itemsincart
    ]
    db_cursor.executemany(
        'INSERT INTO orders (order_id, item, price_per_kg, quantity, customer_id, address) VALUES (%s, %s, %s, %s, %s, %s);',
        values
    )
    mydb.commit()
    print("Order has been placed.")
    cart.itemsincart.clear()

c1 = Cart()

login1 = int(input("Welcome! Please login by entering your number before proceeding: "))
db_cursor.execute("SELECT * FROM customerdata WHERE number = %s;", (login1,))
found_customer = db_cursor.fetchone()
if found_customer:
    print(f"Your profile has been found. Welcome back {found_customer[1]}!")
    current_id = found_customer[0]
    current_name = found_customer[1]
    current_num = found_customer[2]
else:
    print("Your profile has not been found. Kindly register.")
    name1 = input("Enter your name: ")
    number1 = int(input("Enter your number: "))
    db_cursor.execute('INSERT INTO customerdata (name, number) VALUES (%s, %s);', (name1, number1))
    mydb.commit()
    current_id = db_cursor.lastrowid
    current_name = name1
    current_num = number1
    print(f"Sign up done successfully. Welcome {name1}!")

catalogue_cache = None
catalogue_map_cache = {}

while True:
    print('''Welcome to the FruitShoot, your online fruit store!
    Click 1 to view the catalogue 
    Click 2 to view past order
    Click 3 to view cart and directly proceed to order
    Click 4 to exit the application, we hope to see you again!''')

    choice1 = input("Please enter the number: ")

    if choice1 == "1":
        if catalogue_cache is None:
            db_cursor.execute("SELECT * FROM menu;")
            catalogue_cache = db_cursor.fetchall()
            catalogue_map_cache = {row[0]: row for row in catalogue_cache}
        for i in catalogue_cache:
            print(i)

        print("-------------------------------------------------------------------------------------------------------------------")

        print('''Press '1' to buy Bananas
Press '2' to buy Apples
Press '3' to buy Guavas
Press '4' to buy Oranges
Press '5' to buy Mangoes\n''')

        inp = input("What would you like to have?: ")
        inp_int = int(inp)
        if inp_int not in range(1, 6):
            print("Invalid input. Please try again.")
            continue
        else:
            fruitincart = catalogue_map_cache[inp_int]
            print(f"You are adding {fruitincart[1]} to your cart. How many kgs would you like?")
            qty = int(input())
            item = Item(fruitincart[1], fruitincart[2], qty)
            print(f"{item.name}, Rs{item.price}/kg, {item.qty}kg successfully added to cart.")
            c1.addItems(item)

        print('''Press 1 to view the cart
Press 2 to finalise order and checkout
Press 3 to return to main page
Press 4 to exit''')

        choice2 = input()

        if choice2 == "1":
            c1.displayCart()

        elif choice2 == "2":
            _checkout(c1, current_id)
            continue

        elif choice2 == "3":
            continue

        elif choice2 == "4":
            break

    elif choice1 == "2":
        db_cursor.execute("SELECT * FROM orders WHERE customer_id = %s", (current_id,))
        exists = db_cursor.fetchall()
        if not exists:
            print("No order has been placed.")
            continue
        else:
            for order in exists:
                print(order)

    elif choice1 == "3":
        if not c1.itemsincart:
            print("Cart is empty.")
            continue
        else:
            c1.displayCart()
            yorn = input("Would you like to place an order? Press Y for Yes or N for No: ")
            if yorn == "Y":
                _checkout(c1, current_id)
                continue

    elif choice1 == "4":
        break
