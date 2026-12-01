import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="testuser",
    password="ratnesh",
    database="test_db"
)

print("MySQL connected successfully!")

connection.close()
