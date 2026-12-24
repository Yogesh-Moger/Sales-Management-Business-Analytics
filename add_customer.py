import os
from dotenv import load_dotenv

load_dotenv()

import mysql.connector

def add_customer():

    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="sales_management"
    )

    if mydb.is_connected():
        print("Database connected successfully")

    print("===== ADD NEW CUSTOMER =====")

    customer_id = int(input("Enter Customer ID: "))
    customer_name = input("Enter Customer Name: ")
    email = input("Enter Customer Email: ")
    phone = input("Enter Customer Phone Number: ")
    city = input("Enter Customer City: ")

    customer_data = (
        customer_id,
        customer_name,
        email,
        phone,
        city
    )

    mycursor = mydb.cursor()

    query = """
        INSERT INTO customers
        (customer_id, customer_name, email, phone, city)
        VALUES (%s, %s, %s, %s, %s)
    """

    mycursor.execute(query, customer_data)
    mydb.commit()

    print("Customer added successfully!")

    mycursor.close()
    mydb.close()
