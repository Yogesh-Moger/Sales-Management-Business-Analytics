from customer_menu import customer_menu
from product_menu import product_menu
from sales_menu import sales_menu

def main_menu():

    while True:

        print("\n================================")
        print("     SALES MANAGEMENT SYSTEM")
        print("================================")

        print("1. Customer Management")
        print("2. Product Management")
        print("3. Sales Management")
        print("4. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            customer_menu()

        elif choice == "2":
            product_menu()

        elif choice == "3":
            sales_menu()

        elif choice == "4":
            print("Thank you for using Sales Management System!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main_menu()
