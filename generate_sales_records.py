import os
from dotenv import load_dotenv

load_dotenv()
import mysql.connector
from faker import Faker
import random

# Create Faker object
fake = Faker("en_IN")

# Connect to MySQL database
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password=os.getenv("DB_PASSWORD"),
    database="sales_management"
)

mycursor = mydb.cursor()

# Get existing customer IDs
mycursor.execute("SELECT customer_id FROM customers")
customer_ids = [row[0] for row in mycursor.fetchall()]

# Get existing product IDs and prices
mycursor.execute("SELECT product_id, price FROM products")
products = mycursor.fetchall()

# Find highest existing sale ID
mycursor.execute("SELECT MAX(sale_id) FROM sales")
max_id = mycursor.fetchone()[0] or 0

# Generate and insert 10000 sales
query = """
INSERT INTO sales
(sale_id, customer_id, product_id, quantity, sale_date, total_amount)
VALUES (%s, %s, %s, %s, %s, %s)
"""

for i in range(10000):

    sale_id = max_id + i + 1
    customer_id = random.choice(customer_ids)

    product_id, price = random.choice(products)

    quantity = random.randint(1, 10)
    sale_date = fake.date_between(start_date="-2y", end_date="today")

    total_amount = round(float(price) * quantity, 2)

    values = (
        sale_id,
        customer_id,
        product_id,
        quantity,
        sale_date,
        total_amount
    )

    mycursor.execute(query, values)

# Save changes
mydb.commit()

print("10000 sales records inserted successfully!")

# Close connection
mycursor.close()
mydb.close()
