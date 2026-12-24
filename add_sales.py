import os
from dotenv import load_dotenv

load_dotenv()
import mysql.connector

def add_sales():

    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="sales_management"
    )

    print("===== ADD SALES DETAILS =====")

    sale_id = int(input("Enter Sale ID: "))
    customer_id = int(input("Enter Customer ID: "))
    product_id = int(input("Enter Product ID: "))
    quantity = int(input("Enter Quantity: "))
    sale_date = input("Enter Sale Date (YYYY-MM-DD): ")
    total_amount = float(input("Enter Total Amount: "))

    sale_data = (
        sale_id, customer_id, product_id,
        quantity, sale_date, total_amount
    )

    mycursor = mydb.cursor()

    query = """
        INSERT INTO sales
        (sale_id, customer_id, product_id, quantity, sale_date, total_amount)
        VALUES (%s, %s, %s, %s, %s, %s)
    """

    mycursor.execute(query, sale_data)
    mydb.commit()

    print("Sales Data Added Successfully!")

    mycursor.close()
    mydb.close()
