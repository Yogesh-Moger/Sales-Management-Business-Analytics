import os
from dotenv import load_dotenv

load_dotenv()
import mysql.connector
from mysql.connector import cursor

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password=os.getenv("DB_PASSWORD"),
    database="sales_management"
)
if mydb.is_connected():
    print("Database Connected Successfully")
mydb.close()