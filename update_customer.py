import os
from dotenv import load_dotenv

load_dotenv()
import mysql.connector

def update_customer():

    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="sales_management"
    )

    print("===== UPDATE CUSTOMER =====")

    customer_id = int(input("Enter Customer ID: "))
    customer_city = input("Enter Customer City: ")

    mycursor = mydb.cursor()

    query = "UPDATE customers SET city=%s WHERE customer_id=%s"

    mycursor.execute(query, (customer_city, customer_id))
    mydb.commit()

    if mycursor.rowcount > 0:
        print("Customer updated successfully!")
    else:
        print("No customer updated. ID not found or city unchanged.")

    mycursor.close()
    mydb.close()
