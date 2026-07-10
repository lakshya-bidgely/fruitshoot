import mysql.connector as MyConn


def create_customer_table():
    mydb = MyConn.connect(
        host="localhost",
        user="root",
        password="fruitshoot@123",
        database="fruitshoot"
    )
    db_cursor = mydb.cursor()
    try:
        sql = (
            "CREATE TABLE customerdata ("
            "id INT AUTO_INCREMENT PRIMARY KEY, "
            "name VARCHAR(100) NOT NULL, "
            "number INT UNIQUE NOT NULL)"
        )
        db_cursor.execute(sql)
        mydb.commit()
        print("Customer data table created!!!")
    finally:
        db_cursor.close()
        mydb.close()


create_customer_table()
