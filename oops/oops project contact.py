#task contact
class ContactManager():
    def __init__(self):
        self.contacts={}
    def add_contact(self):
        name=input("Enter name")
        mobile=input("Enter mobile")
        email=input("Enter email")

        self.contacts[name]={
            "name":name,
            "mobile":mobile

            }
        print("Contacts added successfully")
    def update_contact(self):
        name=input("entet name")

        if name in self.contacts:
            old_mobile=self.contacts[name]["mobile"]
            
            if old_mobile.startswith("7"):
                new_mobile=input("Enter 9 series")
                self.contacts[name]["mobile"]=new_mobile
                print("Contact Updated successfully")
            else:
                print("old mobile not 7 series")
        else:
            print("Contact not found")
    def display_contact(self):
        

        if not self.contacts:
            print("Contact Not Available")
        else:
            for name,details in self.contacts.items():
                print("Name",name)
                print("Mobile",details["mobile"])
                print("Email",details["email"])
                print("------------------")
    def delete_contact(self):
        name=input("Enter name")

        if name in self.contacts:
            del self.contacts[name]
            print("Deleted Data Successfully")
        else:
            print("Contact Not found")
manager=ContactManager()

while True:
    print("1.ADDEd Contact")
    print("2.Update Contact")
    print("3.Display Contact")
    print("4.Delete Contact")
    print("5.Exiting Program")

    choice=int(input("enter u r choice"))

    if choice == 1:
        manager.add_contact()
    elif choice == 2:
        manager.update_contact()
    elif choice == 3:
        manager.display_contact()
    elif choice  == 4:
        manager.delete_contact()
    elif choice == 5:
        print("Exiting Program")
        break
    else:
        print("Contact Not Found")
        
          
            









        
            
    
