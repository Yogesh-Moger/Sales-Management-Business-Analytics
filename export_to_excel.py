import os
from dotenv import load_dotenv

load_dotenv()
import mysql.connector
import pandas as pd

# Step 1: Connect to MySQL database
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password=os.getenv("DB_PASSWORD"),
    database="sales_management"
)

mycursor = mydb.cursor(dictionary=True)

# Step 2: Fetch customer records
mycursor.execute("SELECT * FROM customers")
customers_data = mycursor.fetchall()

# Convert customer records into DataFrame
customers_df = pd.DataFrame(customers_data)


# Step 3: Fetch product records
mycursor.execute("SELECT * FROM products")
products_data = mycursor.fetchall()

# Convert product records into DataFrame
products_df = pd.DataFrame(products_data)


# Step 4: Fetch sales records
mycursor.execute("SELECT * FROM sales")
sales_data = mycursor.fetchall()

# Convert sales records into DataFrame
sales_df = pd.DataFrame(sales_data)


# Step 5: Export all records into one Excel workbook
with pd.ExcelWriter(
    "Sales_Management_Data.xlsx",
    engine="openpyxl"
) as writer:

    customers_df.to_excel(
        writer,
        sheet_name="Customers",
        index=False
    )

    products_df.to_excel(
        writer,
        sheet_name="Products",
        index=False
    )

    sales_df.to_excel(
        writer,
        sheet_name="Sales",
        index=False
    )


# Step 6: Close database connection
mycursor.close()
mydb.close()


# Step 7: Display success message
print("Excel file exported successfully!")

print("Customers records:", len(customers_df))
print("Products records:", len(products_df))
print("Sales records:", len(sales_df))
