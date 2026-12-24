from add_customer import add_customer
from view_customers import view_all_records
from update_customer import update_customer
from delete_customer import delete_customer


def customer_menu():

    while True:

        print("\n===== CUSTOMER MANAGEMENT =====")
        print("1. Add Customer")
        print("2. View Customers")
        print("3. Update Customer")
        print("4. Delete Customer")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_customer()

        elif choice == "2":
            view_all_records()

        elif choice == "3":
            update_customer()

        elif choice == "4":
            delete_customer()

        elif choice == "5":
            print("Returning to Main Menu...")
            break

        else:
            print("Invalid choice! Please try again.")
