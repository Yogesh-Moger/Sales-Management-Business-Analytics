import os
from dotenv import load_dotenv

load_dotenv()
import mysql.connector

def delete_product():

    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="sales_management"
    )

    print("===== DELETE PRODUCT =====")

    product_id = int(input("Enter Product ID to Delete: "))

    mycursor = mydb.cursor()

    mycursor.execute(
        "SELECT product_id FROM sales WHERE product_id = %s",
        (product_id,)
    )

    sales_records = mycursor.fetchall()

    if sales_records:
        print("Cannot delete product. Sales records are associated with it.")

    else:
        mycursor.execute(
            "DELETE FROM products WHERE product_id = %s",
            (product_id,)
        )

        mydb.commit()

        if mycursor.rowcount > 0:
            print("Product Deleted Successfully!")
        else:
            print("Product ID not found!")

    mycursor.close()
    mydb.close()
