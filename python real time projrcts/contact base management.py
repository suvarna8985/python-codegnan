#contact Base management system

class ContactManager:
    def __init__(self):
        self.contacts={}
    def add_contact(self):  #If user selects 1 many times, many contacts will be added.
        name=input("Enter Name: ")
        mobile=input("Enter Mobile Number")
        email=input("Enter Email Id:")

        self.contacts[name]={
            "mobile":mobile,
            "email":email
            }
        print("contact Added Successfully")

    def update_contact(self):
        name=input("Enter Name to update")
        if name in self.contacts:
            old_mobile=self.contacts[name]["mobile"]
            print("Old Mobile Number",old_mobile)
            new_mobile=input("enter new mobile")
            self.contacts[name]["mobile"]=new_mobile
            print("mobile updated successfully")
        else:
            print("Contact not found")

        

    def display_contacts(self):
        if not self.contacts:
            print("No Contacts Available")
        else:
            for name,details in self.contacts.items():
                print("Name:",name)
                print("Mobile:",details["mobile"])
                print("Email:",details["email"])
                print("-----------------")
    def delete_contact(self):
        name=input("Enter Name to Delete:")

        if name in self.contacts:
            del self.contacts[name]
            print("Contact Deleted successfully")
        else:
            print("Contact Not Found")

manager=ContactManager()

while True:
    print("\n1.Add Contact")
    print("2.Update Contact")
    print("3.Display Contact")
    print("4.Delete Contact")
    print("5.Exit")

    choice=int(input("Enter Your Choice:"))

    if choice == 1:
        manager.add_contact()
    elif choice == 2:
        manager.update_contact()
    elif choice == 3:
        manager.display_contacts()
    elif choice == 4:
        manager.delete_contact()
    elif choice == 5:
        print("Exiting Program")
        break
    else:
        print("Invalid Choice")
    
                  
    
