# Student Management System

class StudentManager():

    def __init__(self):
        self.studentdetails = {}

    def add_student(self):
        while True:
            rollnumber = int(input("Enter roll number: "))
            name = input("Enter name: ")
            marks = int(input("Enter marks: "))
            grade = input("Enter grade: ")

            self.studentdetails[rollnumber] = {
                "name": name,
                "marks": marks,
                "grade": grade
            }

            print("Student information added successfully")
            choice = input("Do u want add many student information (yes/no)")
            if choice.lower() != "yes":
                break

    def update_marks(self):
        rollnumber = int(input("Enter roll number to update: "))

        if rollnumber in self.studentdetails:
            old_marks = self.studentdetails[rollnumber]["marks"]
            print("Old Marks:", old_marks)

            new_marks = int(input("Enter New Marks: "))
            
            self.studentdetails[rollnumber]["marks"] = new_marks

            #grade calculation
            if new_marks>=90:
                grade="A"
            elif new_marks>=75:
                grade="B"
            elif new_marks>=60:
                grade="C"
            elif new_marks>=50:
                grade="D"
            else:
                grade="Fail"
            self.studentdetails[rollnumber]["grade"]=grade
            print("Marks  and Grade Updated Successfully")
        else:
            print("Student Not Found")

    def display_details(self):
        if not self.studentdetails:
            print("No Students Available")
        else:
            for rollnumber, details in self.studentdetails.items():
                print("Roll Number:", rollnumber)
                print("Name:", details["name"])
                print("Marks:", details["marks"])
                print("Grade:", details["grade"])
                print("------------------")

    def delete_details(self):
        rollnumber = int(input("Enter Roll Number to delete: "))

        if rollnumber in self.studentdetails:
            del self.studentdetails[rollnumber]
            print("Student Deleted Successfully")
        else:
            print("Student Not Found")

    def search_details(self):
        rollnumber = int(input("Enter Roll Number to search: "))

        if rollnumber in self.studentdetails:
            details = self.studentdetails[rollnumber]
            print("Name:", details["name"])
            print("Marks:", details["marks"])
            print("Grade:", details["grade"])
        else:
            print("Student Not Found")


manager = StudentManager()

while True:
    print("\n1. Add Student Details")
    print("2. Update Marks")
    print("3. Display All Students")
    print("4. Delete Student Details")
    print("5. Search Student Details")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        manager.add_student()
    elif choice == 2:
        manager.update_marks()
    elif choice == 3:
        manager.display_details()
    elif choice == 4:
        manager.delete_details()
    elif choice == 5:
        manager.search_details()
    elif choice == 6:
        print("Exiting Program")
        break
    else:
        print("Invalid Choice")

#i want to update many students then how to do
#i want to display all students after only which one i updated that student because it is updated or not seeing in many students it is very difficult.
        #so want only that studnet 
