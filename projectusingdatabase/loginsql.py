import mysql.connector as MyConn

mydb = MyConn.connect(host = "localhost", user = "root", password = "fruitshoot@123", database = "fruitshoot")
db_cursor = mydb.cursor()

db_cursor.execute('''CREATE TABLE customerdata (
id INT AUTO_INCREMENT PRIMARY KEY,
name VARCHAR(100) NOT NULL,
number INT UNIQUE NOT NULL);''')

print("Customer data table created!!!")