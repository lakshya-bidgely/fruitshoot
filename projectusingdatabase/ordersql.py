import mysql.connector as MyConn

mydb = MyConn.connect(host = "localhost", user = "root", password = "fruitshoot@123", database = "fruitshoot")
db_cursor = mydb.cursor()

db_cursor.execute('''CREATE TABLE orders (
                  order_id INT,
                  item VARCHAR(100) NOT NULL,
                  price_per_kg INT NOT NULL,
                  quantity INT NOT NULL,
                  customer_id INT,
                  address VARCHAR(200) NOT NULL,
                  CONSTRAINT foreign_key FOREIGN KEY (customer_id) REFERENCES customerdata(id),
                  placed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP);''')

print("ORDERS TABLE CREATED!!!")