
from add_sales import add_sales
from view_customers import view_all_records
from update_sales import update_sales_record
from delete_sales import delete_sales


def sales_menu():

    while True:

        print("\n===== SALES MANAGEMENT =====")
        print("1. Add Sales")
        print("2. View Sales Records")
        print("3. Update Sales")
        print("4. Delete Sales")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_sales()

        elif choice == "2":
            view_all_records()

        elif choice == "3":
            update_sales_record()

        elif choice == "4":
            delete_sales()

        elif choice == "5":
            print("Returning to Main Menu...")
            break

        else:
            print("Invalid choice! Please try again.")
