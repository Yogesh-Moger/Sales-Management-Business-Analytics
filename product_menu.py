
from add_product import add_product
from view_customers import view_all_records
from update_product import update_product
from delete_product import delete_product


def product_menu():

    while True:

        print("\n===== PRODUCT MANAGEMENT =====")
        print("1. Add Product")
        print("2. View Products")
        print("3. Update Product")
        print("4. Delete Product")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_product()

        elif choice == "2":
            view_all_records()

        elif choice == "3":
            update_product()

        elif choice == "4":
            delete_product()

        elif choice == "5":
            print("Returning to Main Menu...")
            break

        else:
            print("Invalid choice! Please try again.")
