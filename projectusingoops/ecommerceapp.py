class Product:
    def __init__(self, name, cost):
        self.name = name
        self.cost = cost

class Item:
    def __init__(self, name, qty):
        self.name = name
        self.qty = qty
    
class Cart:
    def __init__(self):
        self.itemsincart = []
    
    def addItems(self, item):
        self.itemsincart.append([item.name, item.qty])
     
    def displayCart(self):
        print(self.itemsincart)

class Order:
    def __init__(self, cartitems, address):
        self.cartitems = cartitems
        self.address = address

    def displayOrder(self):
        return ([self.cartitems, self.address])
        

p1 = Product("Banana", 45)
p2 = Product("Apple", 32)
p3 = Product("Guava", 60)
p4 = Product("Orange", 65)
p5 = Product("Mango", 100)
c1 = Cart()
orders = []

while True:
    print('''Welcome to the FruitShoot, your online fruit store!
    Click 1 to view the catalogue 
    Click 2 to view past order
    Click 3 to view cart
    Clicl 4 to exit the application, we hope to see you again!''')

    choice1 = input("Please enter the number: ")


    if choice1 == "1":
        menu = {
            "1" : [p1.name, f"Rs.{p1.cost}/kg"],
            "2" : [p2.name, f"Rs.{p2.cost}/kg"],
            "3" : [p3.name, f"Rs.{p3.cost}/kg"],
            "4" : [p4.name, f"Rs.{p4.cost}/kg"],
            "5" : [p5.name, f"Rs.{p5.cost}/kg"]
            }
        print(menu)

        print("-------------------------------------------------------------------------------------------------------------------")
        
        print('''Press '1' to buy Bananas
Press '2' to buy Apples
Press '3' to buy Guavas
Press '4' to buy Oranges
Press '5' to buy Mangoes\n''')
        
        inp = input("What would you like to have?: ")
        
        for i in range(1,6):
            if i == int(inp):
                print(f"You are adding {menu[str(i)][0]} to your cart. How many kgs would you like?")
                qty = input()
                item = Item(menu[str(i)][0], qty)
                print(f"{item.name}, {item.qty}kg successfully added to cart.")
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
            order = Order(c1.itemsincart.copy(), address)
            print("Order has been placed.")
            orders.append(order)
            c1.itemsincart.clear()
            
        elif choice2 == "3":
            continue

        elif choice2 == "4":
            break

    if choice1 == "2":
        if len(orders) == 0:
            print("No order has been placed.")
        else: 
            for order in orders:
                print([order.cartitems, order.address])
    
    if choice1 == "3":
        if not c1.itemsincart:
            print("Cart is empty.")
            continue
        else:
            c1.displayCart()
            yorn = input("Would you like to place an order? Press Y for Yes or N for No: ") 
            if yorn == "Y":
                address = input("Enter your address: ")
                order = Order(c1.itemsincart.copy(), address)
                print("Order has been placed.")
                orders.append(order)
                c1.itemsincart.clear()
            else: 
                continue
    
    if choice1 == "4":
        break











