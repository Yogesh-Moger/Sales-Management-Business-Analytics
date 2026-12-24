import os
from dotenv import load_dotenv

load_dotenv()
import mysql.connector

def delete_sales():

    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="sales_management"
    )

    print("===== DELETE SALES RECORD =====")

    sale_id = int(input("Enter Sale ID to Delete: "))

    mycursor = mydb.cursor()

    query = "DELETE FROM sales WHERE sale_id = %s"

    mycursor.execute(query, (sale_id,))
    mydb.commit()

    if mycursor.rowcount > 0:
        print("Sales Record Deleted Successfully!")
    else:
        print("Sale ID not found!")

    mycursor.close()
    mydb.close()
