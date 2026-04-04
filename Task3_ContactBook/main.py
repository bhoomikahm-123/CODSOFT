import json
import os

FILE_NAME = "contacts.json"

def load_contacts():
    if not os.path.exists(FILE_NAME):
        return []
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except:
        return []

def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)

def is_duplicate(contacts, name):
    for contact in contacts:
        if contact["name"].lower() == name.lower():
            return True
    return False

def add_contact(contacts):
    print("\n--- Add Contact ---")
    name = input("Enter Name: ").strip()

    if is_duplicate(contacts, name):
        print("Contact with this name already exists!")
        return

    phone = input("Enter Phone: ")
    email = input("Enter Email: ")
    address = input("Enter Address: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }

    contacts.append(contact)
    save_contacts(contacts)
    print("Contact added successfully!")

def view_contacts(contacts):
    print("\n--- Contact List (Sorted A–Z) ---")

    if not contacts:
        print("No contacts found.")
        return

    sorted_contacts = sorted(contacts, key=lambda x: x["name"].lower())

    for i, contact in enumerate(sorted_contacts, start=1):
        print(f"\nContact {i}")
        print(f"Name   : {contact['name']}")
        print(f"Phone  : {contact['phone']}")
        print(f"Email  : {contact['email']}")
        print(f"Address: {contact['address']}")

def search_contact(contacts):
    print("\n--- Search Contact ---")
    query = input("Enter name or phone: ").lower()

    found = False
    for contact in contacts:
        if query in contact["name"].lower() or query in contact["phone"]:
            print("\nFound Contact:")
            print(f"Name   : {contact['name']}")
            print(f"Phone  : {contact['phone']}")
            print(f"Email  : {contact['email']}")
            print(f"Address: {contact['address']}")
            found = True

    if not found:
        print("No matching contact found.")

def update_contact(contacts):
    print("\n--- Update Contact ---")
    name = input("Enter name to update: ").lower()

    for contact in contacts:
        if contact["name"].lower() == name:
            print("Leave blank to keep old value.")

            new_phone = input(f"New Phone ({contact['phone']}): ")
            new_email = input(f"New Email ({contact['email']}): ")
            new_address = input(f"New Address ({contact['address']}): ")

            if new_phone:
                contact["phone"] = new_phone
            if new_email:
                contact["email"] = new_email
            if new_address:
                contact["address"] = new_address

            save_contacts(contacts)
            print("✅ Contact updated successfully!")
            return

    print("Contact not found.")

def delete_contact(contacts):
    print("\n--- Delete Contact ---")
    name = input("Enter name to delete: ").lower()

    for contact in contacts:
        if contact["name"].lower() == name:
            confirm = input("Are you sure? (y/n): ").lower()
            if confirm == "y":
                contacts.remove(contact)
                save_contacts(contacts)
                print("✅ Contact deleted.")
            return

    print("Contact not found.")

def main():
    contacts = load_contacts()

    while True:
        print("\n====== CONTACT BOOK ======")
        print("1. Add Contact")
        print("2. View Contacts (Sorted A–Z)")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            update_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            print("Exiting...")
            break
        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()