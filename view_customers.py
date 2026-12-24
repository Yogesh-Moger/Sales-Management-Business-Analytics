import os
from dotenv import load_dotenv

load_dotenv()
import mysql.connector
from tabulate import tabulate


def view_all_records():

    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="sales_management"
    )

    if mydb.is_connected():
        print("Database Connected Successfully\n")

    mycursor = mydb.cursor()

    print("CUSTOMERS TABLE")
    mycursor.execute("SELECT * FROM customers")
    customer_records = mycursor.fetchall()
    headers = [i[0] for i in mycursor.description]
    print(tabulate(customer_records, headers, tablefmt="fancy_grid"), "\n")

    print("PRODUCT TABLE")
    mycursor.execute("SELECT * FROM products")
    product_records = mycursor.fetchall()
    headers = [i[0] for i in mycursor.description]
    print(tabulate(product_records, headers=headers, tablefmt="fancy_grid"), "\n")

    print("SALES TABLE")
    mycursor.execute("SELECT * FROM sales")
    sales_record = mycursor.fetchall()
    headers = [i[0] for i in mycursor.description]
    print(tabulate(sales_record, headers=headers, tablefmt="fancy_grid"), "\n")

    mycursor.close()
    mydb.close()
