
#codegnan oops practice

class codegnan():
    def __init__(self):
        self.contacts={}
    def add_contacts(self):
        name=input("Enter Name")
        marks=int(input("Enter marks"))
        college=input("Enter College name")
        course=input("Enter Course")
        self.contacts[name]={
            "name":name,
            "marks":marks,
            "college":college,
            "course":course
            }
        print("Contacts added successfully")
    def calculate_fee(self):
        name=input("Enter Name")
        if name in self.contacts:
            marks=self.contacts[name]["marks"]
            if marks>500:
                print("Training is free")
            elif marks>400:
                print("Fee is 30,000")
            else:
                print("Fee is 50,000")
        else:
            print("Student not found")
system=codegnan()
while True:
    print("1.Add contact")
    print("2.Calculate_fee")
    print("3.Exit")

    choice=int(input("Enter your choice"))

    if choice==1:
        system.add_contacts()
    elif choice==2:
        system.calculate_fee()
    elif choice==3:
        print("Exiting program")
        break
    

    else:
        print("Marks not found")
               

        

