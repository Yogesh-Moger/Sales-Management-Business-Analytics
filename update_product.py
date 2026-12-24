import os
from dotenv import load_dotenv

load_dotenv()
import mysql.connector

def update_product():

    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="sales_management"
    )

    print("===== UPDATE PRODUCT =====")

    product_id = int(input("Enter Product ID: "))
    product_category = input("Enter Product Category: ")

    mycursor = mydb.cursor()

    query = """
        UPDATE products
        SET category = %s
        WHERE product_id = %s
    """

    mycursor.execute(query, (product_category, product_id))
    mydb.commit()

    if mycursor.rowcount > 0:
        print("Product Updated Successfully!")
    else:
        print("No product updated. ID not found or category unchanged.")

    mycursor.close()
    mydb.close()
