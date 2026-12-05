
import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Amit@123"
    )

    if connection.is_connected():
        cursor = connection.cursor()
        print("Connected to MySQL")
        
        # Create Database
        # cursor.execute("create database demoropdb")
        # connection.commit()
        
        # Use Database
        cursor.execute("use demoropdb")
        connection.commit()
        
        # cursor.execute("""create table table1( ID int primary key,
        #                     name VARCHAR(50) NOT NULL UNIQUE,
        #                     Location VARCHAR(50) )""")
        # connection.commit()
        
        # insert Values
        # cursor.execute("""insert into table1 values
        #                (1, 'John Doe', 'New York'),
        #                (2, 'Jane Smith', 'Los Angeles'),
        #                (3, 'Michael Johnson', 'Chicago')""")
        # connection.commit()
        
        # Print Table Values
        # cursor.execute("select * from table1")
        # for data in cursor:
        #     print(data)
        
        # Drop Table
        cursor.execute("Drop table table1")
        connection.commit()

except Error as e:
    print("Error Occured:", {e})

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("Disconnected from MySQL")
