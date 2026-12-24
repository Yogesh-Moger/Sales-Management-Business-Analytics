import os
from dotenv import load_dotenv

load_dotenv()
import mysql.connector

def delete_customer():

    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="sales_management"
    )

    print("===== DELETE CUSTOMER =====")

    customer_id = int(input("Enter Customer ID to Delete: "))

    mycursor = mydb.cursor()

    query = "DELETE FROM customers WHERE customer_id=%s"

    mycursor.execute(query, (customer_id,))
    mydb.commit()

    if mycursor.rowcount > 0:
        print("Customer deleted successfully!")
    else:
        print("Customer ID not found!")

    mycursor.close()
    mydb.close()
