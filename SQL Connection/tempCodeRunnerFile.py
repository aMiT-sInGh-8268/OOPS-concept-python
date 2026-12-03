cursor.execute("SELECT * FROM employees")
        for row in cursor:
            print(row)