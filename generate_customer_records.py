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

# Generate and insert 100 products
query = """
INSERT INTO products
(product_id, product_name, category, price, stock_quantity)
VALUES (%s, %s, %s, %s, %s)
"""

# Product categories
categories = [
    "Electronics",
    "Clothing",
    "Furniture",
    "Accessories",
    "Home Appliances",
    "Books",
    "Sports"
]

# Find the highest existing product ID
mycursor.execute("SELECT MAX(product_id) FROM products")
max_id = mycursor.fetchone()[0] or 0

for i in range(100):

    product_id = max_id + i + 1
    product_name = fake.unique.word().title()
    category = random.choice(categories)
    price = round(random.uniform(100, 50000), 2)
    stock_quantity = random.randint(10, 500)

    values = (
        product_id,
        product_name,
        category,
        price,
        stock_quantity
    )

    mycursor.execute(query, values)

# Save changes
mydb.commit()

print("100 product records inserted successfully!")

# Close connection
mycursor.close()
mydb.close()
