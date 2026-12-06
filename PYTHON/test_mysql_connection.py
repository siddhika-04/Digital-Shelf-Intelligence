import mysql.connector
from getpass import getpass

password = getpass("Enter MySQL root password: ")

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password=password,
    database="digital_shelf_intelligence"
)

if connection.is_connected():
    print("MySQL Connected Successfully!")
    print("Database: digital_shelf_intelligence")

connection.close()
