import mysql.connector as MyCon

mydb = MyCon.connect(host = "localhost", user = "root", password = "fruitshoot@123", database = "fruitshoot")
db_cursor = mydb.cursor()

db_cursor.execute('''CREATE TABLE cart(
                  customer_id INT,
                  item_id INT,
                  quantity INT,
                  FOREIGN KEY (customer_id) REFERENCES customerdata(id),
                  FOREIGN KEY (item_id) REFERENCES menu(id));''')

#multiple lines isliye ''' ''' instead of ""