import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="testuser",
    password="ratnesh",
    #database="test_db"
    database="APIDevelop"
)
print(connection.is_connected())
print("MySQL connected successfully!")
cursor = connection.cursor()
cursor.execute('select * from CustomerInfo')
row = cursor.fetchone()
print(row[3])
rowall = cursor.fetchall()
print(rowall)
print(rowall[1][2])

#connection.close()
