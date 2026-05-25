# Contact Management System

class ContactManager():
    
    def __init__(self):
        self.contacts = {}

    def add_contact(self):
        name = input("Enter Name: ")
        mobile = input("Enter Mobile Number: ")
        email = input("Enter Email: ")

        self.contacts[name] = {
            "mobile": mobile,
            "email": email
        }

        print("Contact added successfully")

    def update_contact(self):
        name = input("Enter Name: ")

        if name in self.contacts:
            old_mobile = self.contacts[name]["mobile"]

            if old_mobile.startswith("7"):
                new_mobile = input("Enter New Mobile Number: ")
                self.contacts[name]["mobile"] = new_mobile
                print("Mobile number updated successfully")
            else:
                print("Old mobile is not 7 series")
        else:
            print("Contact not found")

    def display_contact(self):
        if not self.contacts:
            print("No contacts available")
        else:
            for name, details in self.contacts.items():
                print("Name:", name)
                print("Mobile:", details["mobile"])
                print("Email:", details["email"])
                print("----------------------")

    def delete_contact(self):
        name = input("Enter Name to delete: ")

        if name in self.contacts:
            del self.contacts[name]
            print("Contact Deleted")
        else:
            print("Contact not found")


manager = ContactManager()

while True:
    print("\n1. Add Contact")
    print("2. Update Contact")
    print("3. Display Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        manager.add_contact()

    elif choice == 2:
        manager.update_contact()

    elif choice == 3:
        manager.display_contact()

    elif choice == 4:
        manager.delete_contact()

    elif choice == 5:
        print("Exiting program")
        break

    else:
        print("Invalid choice")

