import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "Amit@123",
        database = "employeedb"
    )
    if connection.is_connected():
        cursor = connection.cursor()
        print("Successfully connected to the database")
        
        # cursor.execute("SELECT * FROM employees")
        # for row in cursor:
        #     print(row)
            
        # insert_query = """INSERT INTO departments (DepartmentID,DepartmentName,Location)VALUES(%s,%s,%s)"""
        # values = [("8","aiml","banglore"),
        #           ("9","mech","up"),
        #           ("10","ds","Delhi")]
        # cursor.executemany(insert_query,values)
        # connection.commit()
        
        #update row
        # query = "UPDATE employees SET lastName = 'Singh' WHERE EmployeeID = 1"
        # cursor.execute(query)
        # connection.commit()
        
        #delete row
        # parent_query = "DELETE FROM employee_project WHERE EmployeeID = 1"
        # cursor.execute(parent_query)
        # connection.commit()
        # delete_query = "DELETE FROM employees WHERE FirstName = 'Rahul'"
        # cursor.execute(delete_query)
        # connection.commit()
        
        # cursor.execute("SELECT * FROM employees")
        # for row in cursor:
        #     print(row)
        # cursor.execute("SELECT * FROM departments")
        # for row in cursor:
        #     print(row)
        
        #fetch all
        # cursor.execute("SELECT * FROM departments")
        # myresult = cursor.fetchall()
        # for data in myresult:
        #     print (data)

        # #where clause
        # query = "SELECT * from departments wher location = 'Delhi'"
        # cursor.execute(query)
        # myresult = cursor.fetchall()
        # for data in myresult:
        #     print(data)
        
        # order by query
        # query= "SELECT * FROM employees ORDER BY FirstName"
        # cursor.execute(query)
        # myresult = cursor.fetchall()
        # for data in myresult:
        #     print(data)
            
        # # join query
        # query = """ select e.EmployeeID,
        #             e.FirstName , e.LastName ,
        #             p.ProjectID,
        #             p.ProjectName
        #             from employees e
        #             join employee_project ep
        #             on e.EmployeeID = ep.EmployeeID
        #             join projects p
        #             on p.ProjectID= ep.ProjectID;"""
        # cursor.execute(query)
        # myresult = cursor.fetchall()
        # for data in myresult:
        #     print(data)
        
except Error as e:
    print(f"Error Ocurred: {e}")
    
finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("MySQL connection is disconnected")
        