from fastapi import FastAPI
import mysql.connector as MyConn
from models import Register, Login, Cart, Checkout

mydb = MyConn.connect(host = "localhost", user = "root", password = "fruitshoot@123", database = "fruitshoot")
db_cursor = mydb.cursor()

app = FastAPI()

@app.get("/")
def greet():
    return {"message" : "Hello! Welcome to Fruitshoot."}

@app.post("/register")
def register_customer(register : Register):
      db_cursor.execute("SELECT * FROM customerdata WHERE number = %s", (register.number,))
      exists = db_cursor.fetchone()
      if exists: #maine if else nahi kiya return ke case mein. sirf if kiya hai. also works. 
            return {"message" : "This account already exists. Please login."}
      db_cursor.execute("INSERT INTO customerdata (name, number) VALUES (%s,%s)", (register.name, register.number))
      mydb.commit()
      return {"message" : "Registration successful!"}

@app.post("/login")
def login_customer(login : Login):
      db_cursor.execute("SELECT * FROM customerdata WHERE number = %s", (login.number,))
      customer1 = db_cursor.fetchone()
      if customer1:
            return {"message" : f"Welcome back {customer1[1]}, you are logged in!",
                    "id" : customer1[0],
                    "name" : customer1[1],
                    "number" : customer1[2]}
      return {"message" : "You are not registered. Please register."}
      


@app.get("/menu")
def get_menu():
        db_cursor.execute("SELECT * FROM menu;")
        catalogue = db_cursor.fetchall()
        result = []
        for i in catalogue:
              result.append(
                    {
                          "id" : i[0],
                          "name" : i[1],
                          "priceperkg" : i[2]

                
                    }
              )
        return result

@app.post("/cart/add")
def add_to_cart(cart : Cart):
      db_cursor.execute("INSERT INTO cart (customer_id, item_id, quantity) VALUES (%s,%s,%s)",
                        (cart.customer_id, cart.item_id, cart.quantity))
      mydb.commit()
      return {"message" : "Item has been added to the cart."}

@app.get("/cart/view/{customer_id}") #cant miss the /{customer_id} otherwise where is that customer_id being used? OR can use a query parameter
def view_cart(customer_id : int):
      db_cursor.execute("SELECT * FROM cart WHERE customer_id = %s", (customer_id,))
      exists = db_cursor.fetchall()
      if not exists:
            return {"message" : "Your cart is empty."}      
      return exists

@app.post("/checkout")
def order_and_checkout(checkout : Checkout):
      db_cursor.execute("SELECT * FROM cart WHERE customer_id = %s", (checkout.customer_id,))
      cartitems = db_cursor.fetchall()
      if not cartitems:
            return {"message" : "No orders have been placed."}
      db_cursor.execute("SELECT MAX(order_id) FROM orders")
      maxorderid = db_cursor.fetchone()
      if maxorderid[0] == None:
            order_id = 1
      else:
            order_id = maxorderid[0] + 1
      
      item_ids = list({item[1] for item in cartitems})
      placeholders = ",".join(["%s"] * len(item_ids))
      db_cursor.execute(f"SELECT id,name,price FROM menu WHERE id IN ({placeholders})", tuple(item_ids))
      menu_by_id = {row[0] : (row[1], row[2]) for row in db_cursor.fetchall()}

      values = []
      for item in cartitems:
            itemid = item[1]
            quantity = item[2]

            itemname, itemprice = menu_by_id[itemid]

            values.append(
                  (
                        order_id, itemname, itemprice, quantity, checkout.customer_id, checkout.address
                  )
            )
      
      db_cursor.executemany('''
INSERT INTO orders (order_id, item, price_per_kg, quantity, customer_id, address ) VALUES (%s, %s, %s, %s, %s, %s);''', 
values)
      
      db_cursor.execute("DELETE FROM cart WHERE customer_id = %s", (checkout.customer_id,))

      mydb.commit()

      return {"message" : "Order has been placed successfully.",
              "order_id" : order_id}


      

@app.get("/orders/{customer_id}")
def get_orders(customer_id : int):
      db_cursor.execute("SELECT * FROM orders WHERE customer_id = %s", (customer_id,))
      return db_cursor.fetchall()




      
      
      
            
      





