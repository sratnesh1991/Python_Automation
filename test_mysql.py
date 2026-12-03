import mysql.connector
from utilities.configurations import *

# connection = mysql.connector.connect(
#     host="localhost",
#     user="testuser",
#     password="ratnesh",
#     #database="test_db"
#     database="APIDevelop"
# )

#print(connection.is_connected())
#print("MySQL connected successfully!")
connection = getConnection()
cursor = connection.cursor()
cursor.execute('select * from CustomerInfo')
#row = cursor.fetchone()
#print(row[3])
rowall = cursor.fetchall()
print(rowall)
#print(rowall[1][2])
sum=0
for row in rowall:
    sum = sum + row[2]
print(sum)
assert sum == 340

query = 'update CustomerInfo set Location = %s where CourseName = %s'
data = ('US', 'Jmeter')
cursor.execute(query, data)
connection.commit()

cursor.execute('select * from CustomerInfo')
rowall1 = cursor.fetchall()
print(rowall1)

insert_query = 'INSERT INTO CustomerInfo (CourseName, PurchasedDate, Amount, Location) VALUES (%s, %s, %s, %s)'
data1 = ('Playwright', '2026-12-09', '134', 'India')
cursor.execute(insert_query, data1)
connection.commit()
print(cursor.rowcount, "record(s) added successfully")
cursor.execute('select * from CustomerInfo')
rowall1 = cursor.fetchall()
print(rowall1)

delete_query = 'DELETE FROM CustomerInfo WHERE CourseName = %s'
data2 = ('Playwright',)
cursor.execute(delete_query, data2)
connection.commit()
print(cursor.rowcount, "record(s) deleted successfully")

cursor.execute('select * from CustomerInfo')
rowall1 = cursor.fetchall()
print(rowall1)

connection.close()
