import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "Amit@123",
        database = "university_db"
    )
    if connection.is_connected():
        cursor = connection.cursor()
        print("Connected to MySQL")

        # 1 insert
        # query = """ INSERT INTO Students (stu_id, stu_name, gender, city, dept_id, admission_year)
        #             VALUES
        #             (116, 'Amit Singh', 'Male', 'Bihar', 1, 2006);"""
        # cursor.execute(query)
        # connection.commit()

        # cursor.execute("select * from Students")
        # for data in cursor:
        #     print(data)
        
        #2 update
        query = "UPDATE Students SET gender = 'Male' WHERE stu_name = 'Priya Patel'"
        cursor.execute(query)
        connection.commit()
        cursor.execute("select * from Students")
        for data in cursor:
         print(data)

except Error as e :
    print(f"Error Occured : {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("DISCONNECTED to MySQL")