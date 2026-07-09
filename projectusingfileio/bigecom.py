import pandas as pd
import os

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

on = False

login1 = input("Welcome! Please login by entering your number before proceeding: ")
with open("customerdata.csv", "r") as f:
    data = f.readlines()

new_acc = False
for line in data:
    name1, number1 = line.strip().split(",")
    if number1 == login1:
        print(f"Your account has been found and you are logged in. Welcome back, {name1}!")
        on = True
        break
else:
    new_acc = True
    print("No such account exists. Please sign up:")
    name = input("Enter your name: ")
    number = input("Enter your number: ")
    with open("customerdata.csv", "a") as f:
        f.write(f"{name},{number}\n")
    os.mkdir(f"customers/{name}")
    print("Sign-up successfully done. Welcome!")
    on = True


if new_acc == False:
    current_name = name1
    current_num = number1
else:
    current_name = name
    current_num = number

while on:
    print('''Welcome to the FruitShoot, your online fruit store!
    Click 1 to view the catalogue 
    Click 2 to view past order
    Click 3 to view cart and directly proceed to order
    Click 4 to exit the application, we hope to see you again!''')

    choice1 = input("Please enter the number: ")


    if choice1 == "1":
        menu = pd.read_csv("menu.csv", index_col = "Index")
        print(menu)

        print("-------------------------------------------------------------------------------------------------------------------")
        
        print('''Press '1' to buy Bananas
Press '2' to buy Apples
Press '3' to buy Guavas
Press '4' to buy Oranges
Press '5' to buy Mangoes\n''')
        
        inp = input("What would you like to have?: ")
        if int(inp) not in range(1,6):
            print("Invalid input. Please try again.")
            break
        else:
            for i in range(1,6):
                if i == int(inp):
                    print(f"You are adding {menu.loc[i]} to your cart. How many kgs would you like?")
                    qty = input()
                    item = Item(menu.loc[i, "Name"], str(menu.loc[i, "Price"]), qty)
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
            for i in range(1,100):
                if os.path.exists(f"customers/{current_name}/{current_name}order{i}.csv"):
                    continue
                else:
                    with open(f"customers/{current_name}/{current_name}order{i}.csv", "w") as f:
                        f.write("prod,prod_price,prod_qty,address\n")
                        for list in c1.itemsincart:
                            f.write(f"{list[0]},{list[1]},{list[2]},{address}\n")
                        break
            print("Order has been placed.")
            c1.itemsincart.clear()
            
        elif choice2 == "3":
            continue

        elif choice2 == "4":
            break

    elif choice1 == "2":
        for i in range(1,100):
            if not os.path.exists(f"customers/{current_name}/{current_name}order1.csv"):
                print("No order has been placed.")
                break
            elif os.path.exists(f"customers/{current_name}/{current_name}order{i}.csv"):
                with open(f"customers/{current_name}/{current_name}order{i}.csv", "r") as f:
                    data = f.read()
                    print(f"ORDER{i}\n{data}")
            else:
                break

    elif choice1 == "3":
        if not c1.itemsincart:
            print("Cart is empty.")
            continue
        else:
            c1.displayCart()
            yorn = input("Would you like to place an order? Press Y for Yes or N for No: ") 
            if yorn == "Y":
                address = input("Enter your address: ")
                for i in range(1,100):
                    if os.path.exists(f"customers/{current_name}/{current_name}order{i}.csv"):
                        continue
                    else:
                        with open(f"customers/{current_name}/{current_name}order{i}.csv", "w") as f:
                            f.write("prod,prod_price,prod_qty,address\n")
                            for list in c1.itemsincart:
                                f.write(f"{list[0]},{list[1]},{list[2]},{address}\n")
                        break
                print("Order has been placed.")
                c1.itemsincart.clear()

            else: 
                continue
    
    elif choice1 == "4":
        break