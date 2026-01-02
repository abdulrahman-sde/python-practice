def display_menu():
    """Display the main menu"""
    print("\n=== Contact Manager ===")
    print("1. Add Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Update Contact")
    print("6. Show Statistics")
    print("7. Exit")


contacts = {"1234567890": {"name": "asdf"}}


def is_valid_input(phone, name):
    if len(phone) != 10 or not phone.isdigit() or not name:
        return False
    return True


def add_contact():
    phone = input("Enter phone number : ").strip()
    name = input("Enter contact name : ").strip()

    if not is_valid_input(name=name, phone=phone):
        print()
        return print("Invalid inputs")

    if phone in contacts:
        print()
        return print("Contact is already present")

    contacts[phone] = {"name": name}

    return print("Contact added successfully")


def view_all_contacts():
    for phone, info in contacts.items():
        print(f"Phone:{phone} | Name: {info['name']}")


def search_contact():
    name = input("Enter name to search : ")

    for contact, info in contacts.items():
        if name in info["name"]:
            print()
            print("Contact " + contact)


def delete_contact():
    phone = input("Enter phone to delete : ")
    if phone in contacts:
        del contacts[phone]
        print("Contact Deleted ")


def update_contact():
    pass


def show_statistics():
    pass


def main():
    while True:
        display_menu()

        try:
            choice = int(input("\nEnter your choice (1-7): "))
        except ValueError:
            print("Invalid input! Please enter a number between 1 and 7.")
            choice = None

        if choice == 1:
            print(contacts.keys())
            add_contact()
        elif choice == 2:
            view_all_contacts()

        elif choice == 3:
            search_contact()
        elif choice == 4:
            delete_contact()
        elif choice == 5:
            update_contact()
        elif choice == 6:
            show_statistics()
        elif choice == 7:
            print("Goodbye!")
            break


main()
