# Sales Management & Business Analytics System

## Project Overview
A Python-based Sales Management System integrated with MySQL and FastAPI. The project provides customer, product, and sales management features, along with business analytics and interactive dashboards.

## Technologies Used
- Python
- MySQL
- FastAPI
- Postman
- Pandas
- Faker
- Excel
- Power BI
- Git & GitHub

## Features
- Customer Management – Add, View, Update and Delete customers.
- Product Management – Add, View, Update and Delete products.
- Sales Management – Add, View, Update and Delete sales.
- REST API development using FastAPI.
- API testing using Postman.
- Automated sample data generation using Faker.
- Export MySQL data into Excel.
- Sales analysis using Excel Pivot Tables.
- Interactive Power BI dashboards.

## Database Structure
- Customers
- Products
- Sales

## Installation

1. Clone this repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

   `pip install -r requirements.txt`

4. Create a `.env` file in the project folder and add your MySQL password:

   `DB_PASSWORD=your_mysql_password`

5. Create the `sales_management` database and required tables in MySQL.
6. Run the application:

   `python main.py`

## Security
Database credentials are stored in environment variables and are not included in the repository.

## Author
Yogesh Moger