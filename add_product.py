import os
from dotenv import load_dotenv

load_dotenv()
import mysql.connector

def add_product():

    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="sales_management"
    )

    print("===== ADD NEW PRODUCT =====")

    product_id = int(input("Enter Product ID: "))
    product_name = input("Enter Product Name: ")
    product_category = input("Enter Product Category: ")
    product_price = float(input("Enter Product Price: "))
    stock_quantity = int(input("Enter Stock Quantity: "))

    product = (
        product_id,
        product_name,
        product_category,
        product_price,
        stock_quantity
    )

    mycursor = mydb.cursor()

    query = """
        INSERT INTO products
        (product_id, product_name, category, price, stock_quantity)
        VALUES (%s, %s, %s, %s, %s)
    """

    mycursor.execute(query, product)
    mydb.commit()

    print("Product Added Successfully!")

    mycursor.close()
    mydb.close()
