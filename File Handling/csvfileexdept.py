import csv
with open("C:\Users\amit8\OOPS concept python\departments.csv", newline='') as csvfile:
    data = csv.reader(csvfile, delimiter='')
    for row in data:
        print(''.join(row))