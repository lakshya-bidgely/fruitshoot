import mysql.connector as MyConn

mydb = MyConn.connect(host = "localhost", user = "root", password = "fruitshoot@123", database = "fruitshoot")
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

c1 = Cart()

new_acc = False
login1 = int(input("Welcome! Please login by entering your number before proceeding: "))
db_cursor.execute("SELECT * FROM customerdata WHERE number = %s;", (login1,))
found_customer = db_cursor.fetchone()
if found_customer:
    print(f"Your profile has been found. Welcome back {found_customer[1]}!")
else:
    new_acc = True
    print("Your profile has not been found. Kindly register.")
    name1 = input("Enter your name: ")
    number1 = int(input("Enter your number: "))
    db_cursor.execute('''INSERT INTO customerdata (
                      name, number) VALUES
                      (%s, %s);''', (name1, number1))
    mydb.commit()
    print(f"Sign up done successfully. Welcome {name1}!")
    

if new_acc == False:
    current_id = found_customer[0]
    current_name = found_customer[1]
    current_num = found_customer[2]
else:
    db_cursor.execute("SELECT id FROM customerdata WHERE (name = %s) AND (number = %s)", (name1, number1))
    person = db_cursor.fetchone()
    current_id = person[0]
    current_name = name1
    current_num = number1

catalogue = None

while True:
    print('''Welcome to the FruitShoot, your online fruit store!
    Click 1 to view the catalogue 
    Click 2 to view past order
    Click 3 to view cart and directly proceed to order
    Click 4 to exit the application, we hope to see you again!''')

    choice1 = input("Please enter the number: ")


    if choice1 == "1":
        if catalogue is None:
            db_cursor.execute("SELECT * FROM menu;")
            catalogue = db_cursor.fetchall()
        for i in catalogue:
            print(i)

        print("-------------------------------------------------------------------------------------------------------------------")
        
        print('''Press '1' to buy Bananas
Press '2' to buy Apples
Press '3' to buy Guavas
Press '4' to buy Oranges
Press '5' to buy Mangoes\n''')
        
        inp = input("What would you like to have?: ")
        if int(inp) not in range(1,6):
            print("Invalid input. Please try again.")
            continue
        else:
            for i in range(1,6):
                if i == int(inp):
                    fruitincart = next(row for row in catalogue if row[0] == i)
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
            address = input("Enter your address: ")
            db_cursor.execute("SELECT MAX(order_id) FROM orders")
            maximum = db_cursor.fetchone()
            if maximum[0] == None:
                order_id = 1
            else:
                order_id = maximum[0] + 1
            values = []
            for listh in c1.itemsincart:
                values.append((order_id, listh[0], listh[1], listh[2], current_id, address))
            db_cursor.executemany('''INSERT INTO orders (order_id, item, price_per_kg, quantity, customer_id, address) VALUES (
                                  %s, %s, %s, %s, %s, %s);''', values)
            mydb.commit()
            print("Order has been placed.")
            c1.itemsincart.clear()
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

                # ALSO TRY TO GET UNIQUE ORDER IDs IN THE FILEIO THINGY TOO.
    elif choice1 == "3":
        if not c1.itemsincart:
            print("Cart is empty.")
            continue
        else:
            c1.displayCart()
            yorn = input("Would you like to place an order? Press Y for Yes or N for No: ") 
            if yorn == "Y":
                address = input("Enter your address: ")
                db_cursor.execute("SELECT MAX(order_id) FROM orders")
                maximum = db_cursor.fetchone()
                if maximum[0] == None:
                    order_id = 1
                else:
                    order_id = maximum[0] + 1
                values = []
                for listh in c1.itemsincart:
                    values.append((order_id, listh[0], listh[1], listh[2], current_id, address))
                db_cursor.executemany('''INSERT INTO orders (order_id, item, price_per_kg, quantity, customer_id, address) VALUES (
                                          %s, %s, %s, %s, %s, %s);''', values)
                mydb.commit()
                print("Order has been placed.")
                c1.itemsincart.clear()
                continue
  
    elif choice1 == "4":
        break