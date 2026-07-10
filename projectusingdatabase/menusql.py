import mysql.connector as MyConn

if __name__ == '__main__':
    mydb = MyConn.connect(host="localhost", user="root", password="fruitshoot@123", database="fruitshoot")
    db_cursor = mydb.cursor()
    try:
        db_cursor.execute('''CREATE TABLE menu (
                          id INT AUTO_INCREMENT PRIMARY KEY,
                          name VARCHAR(100) NOT NULL,
                          price_per_kg INT NOT NULL);''')

        db_cursor.execute('''
                          INSERT INTO menu (name, price_per_kg) VALUES 
                          ("Bananas", 45),
                          ("Apples", 32),
                          ("Guavas", 60),
                          ("Oranges", 65),
                          ("Mangoes", 98);''')

        mydb.commit()
        print("Menu created!!")
    finally:
        db_cursor.close()
        mydb.close()
