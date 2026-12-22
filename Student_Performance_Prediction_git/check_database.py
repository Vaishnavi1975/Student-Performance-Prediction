
import sqlite3

connection = sqlite3.connect("registration.db")

cursor = connection.cursor()

cursor.execute("SELECT id, full_name, email, phone FROM customers")

records = cursor.fetchall()

print("Registered Customers:")

for record in records:
    print(record)

connection.close()
