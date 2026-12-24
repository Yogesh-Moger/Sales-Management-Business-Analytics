import os
from dotenv import load_dotenv

load_dotenv()
from fastapi import FastAPI
from pydantic import BaseModel
import mysql.connector
app = FastAPI()
@app.get("/")
def home():
    return {"message":"Welcome to Sales Management"}

# RETRIVEING ALL THE CUSTOMERS DATA
@app.get("/customers")
def get_customers():
    mydb=mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="sales_management"
    )
    mycursor = mydb.cursor(dictionary=True)
    mycursor.execute("SELECT * FROM customers")
    customers = mycursor.fetchall()
    mydb.commit()
    mycursor.close()
    mydb.close()
    return customers

# RETRIVEING ALL THE PRODUCTS DATA
@app.get("/products")
def get_products():
    mydb=mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="sales_management"
    )

    mycursor = mydb.cursor(dictionary=True)
    mycursor.execute("SELECT * FROM products")
    products = mycursor.fetchall()
    mydb.commit()
    mycursor.close()
    mydb.close()
    return products

# RETRIVEING ALL THE SALES DATA
@app.get("/sales")
def get_sales():
    mydb=mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="sales_management"
    )

    mycursor = mydb.cursor(dictionary=True)
    mycursor.execute("SELECT * FROM sales")
    sales = mycursor.fetchall()
    mydb.commit()
    mycursor.close()
    mydb.close()
    return sales


# RETRIVEING INDIVIDUAL CUSTOMER DATA
@app.get("/customers/{customer_id}")
def get_customer(customer_id: int):

    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="sales_management"
    )

    mycursor = mydb.cursor(dictionary=True)

    query = "SELECT * FROM customers WHERE customer_id = %s"

    mycursor.execute(query, (customer_id,))

    customers = mycursor.fetchall()

    mycursor.close()
    mydb.close()

    return customers

# RETRIVEING INDIVIDUAL PRODUCT DATA
@app.get("/products/{product_id}")
def get_product(product_id: int):
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="sales_management"
    )
    mycursor = mydb.cursor(dictionary=True)
    query="SELECT * FROM products WHERE product_id = %s"
    mycursor.execute(query, (product_id,))
    products = mycursor.fetchall()
    mycursor.close()
    mydb.close()
    return products

# RETRIVEING INDIVIDUAL SALE DATA
@app.get("/sales/{sale_id}")
def get_sale(sale_id:int):
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="sales_management"
    )

    mycursor = mydb.cursor(dictionary=True)
    query="SELECT * FROM sales WHERE sale_id = %s"
    mycursor.execute(query, (sale_id,))
    sales = mycursor.fetchall()
    mycursor.close()
    mydb.close()
    return sales

# INSERTING NEW DATA TO A CUSTOMER BY USING POST METHOD
class Customer(BaseModel):
    customer_id: int
    customer_name: str
    email: str
    phone: str
    city: str
@app.post("/customers")
def add_customer(customer: Customer):
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="sales_management"
    )

    mycursor = mydb.cursor()
    query="insert into customers values(%s,%s,%s,%s,%s)"
    values = (customer.customer_id,
              customer.customer_name,
              customer.email,
              customer.phone,
              customer.city,
    )
    mycursor.execute(query, values)
    mydb.commit()
    mycursor.close()
    mydb.close()
    return {"message":"Customer successfully added"}

# INSERTING NEW DATA TO A PRODUCT BY USING POST METHOD
class Product(BaseModel):
    product_id: int
    product_name: str
    category:str
    price: int
    stock_quantity: int

@app.post("/products")
def add_product(product: Product):
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="sales_management"
    )
    mycursor = mydb.cursor()
    query="insert into products values(%s,%s,%s,%s,%s)"
    values = (product.product_id,
              product.product_name,
              product.category,
              product.price,
              product.stock_quantity)
    mycursor.execute(query, values)
    mydb.commit()
    mycursor.close()
    mydb.close()
    return {"message":"Product successfully added"}

# INSERTING NEW DATA TO A SALES BY USING POST METHOD
class Sale(BaseModel):
    sale_id: int
    customer_id: int
    product_id: int
    quantity: int
    sale_date: str
    total_amount: int

@app.post("/sales")
def add_sale(sale: Sale):
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="sales_management"
    )

    mycursor = mydb.cursor()
    query="insert into sales values(%s,%s,%s,%s,%s,%s)"
    values = (sale.sale_id,
              sale.customer_id,
              sale.product_id,
              sale.quantity,
              sale.sale_date,
              sale.total_amount)
    mycursor.execute(query, values)
    mydb.commit()
    mycursor.close()
    mydb.close()
    return {"message":"Sale successfully added"}

# UPDATING EXISTING CUSTOMER IN CUSTOMER TABLE BY USING PUT METHOD
class CustomerUpdate(BaseModel):
    city: str
@app.put("/customers/{customer_id}")
def update_customer(customer_id: int,customer: CustomerUpdate):
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="sales_management"
    )
    mycursor = mydb.cursor()
    query="update customers set city = %s where customer_id = %s"
    values = (customer.city, customer_id)
    mycursor.execute(query, values)
    mydb.commit()
    mycursor.close()
    mydb.close()
    return {"message":"Customer successfully updated"}

# UPDATING EXISTING PRODUCT IN PRODUCT TABLE BY USING PUT METHOD
class ProductUpdate(BaseModel):
    price:str
@app.put("/products/{product_id}")
def update_product(product_id: int,product : Product):
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="sales_management"
    )
    mycursor = mydb.cursor()
    query="update products set price = %s where product_id = %s"
    values = (product.price, product_id)
    mycursor.execute(query, values)
    mydb.commit()
    mycursor.close()
    mydb.close()
    return {"message":"Product successfully updated"}

# UPDATING EXISTING SALE IN SALES TABLE BY USING PUT METHOD
@app.put("/sales/{sale_id}")
def update_sale(sale_id: int,sale: Sale):
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="sales_management"
    )
    mycursor = mydb.cursor()
    query="update sales set quantity = %s where sale_id = %s"
    values = (sale.quantity, sale_id)
    mycursor.execute(query, values)
    mydb.commit()
    mycursor.close()
    mydb.close()
    return {"message":"Sale successfully updated"}

# DELETE CUSTOMER VALUE BY USING DELETE METHOD
@app.delete("/customers/{customer_id}")
def delete_customer(customer_id: int):
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="sales_management"
    )
    mycursor = mydb.cursor()
    query="delete from customers where customer_id = %s"
    values = (customer_id,)
    mycursor.execute(query, values)
    mydb.commit()
    mycursor.close()
    mydb.close()
    return {"message":"Customer successfully deleted"}

# DELETE DEPARTMENT VALUE BY USING DELETE METHOD
@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="sales_management"
    )
    mycursor = mydb.cursor()
    query="delete from products where product_id = %s"
    values = (product_id,)
    mycursor.execute(query, values)
    mydb.commit()
    mycursor.close()
    mydb.close()
    return {"message":"Product successfully deleted"}

# DELETE SALES VALUE BY USING DELETE METHOD
@app.delete("/sales/{sale_id}")
def delete_sale(sale_id: int):
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="sales_management"
    )
    mycursor = mydb.cursor()
    query="delete from sales where sale_id = %s"
    values = (sale_id,)
    mycursor.execute(query, values)
    mydb.commit()
    mycursor.close()
    mydb.close()
    return {"message":"Sale successfully deleted"}