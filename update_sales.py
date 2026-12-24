import os
from dotenv import load_dotenv

load_dotenv()
import mysql.connector

def update_sales_record():

    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="sales_management"
    )

    print("===== UPDATE SALES RECORD =====")

    sale_id = int(input("Enter Sales ID: "))
    sale_date = input("Enter Sale Date (YYYY-MM-DD): ")

    mycursor = mydb.cursor()

    query = """
        UPDATE sales
        SET sale_date = %s
        WHERE sale_id = %s
    """

    mycursor.execute(query, (sale_date, sale_id))
    mydb.commit()

    if mycursor.rowcount > 0:
        print("Sales Record Updated Successfully!")
    else:
        print("No sales record updated. ID not found or date unchanged.")

    mycursor.close()
    mydb.close()
