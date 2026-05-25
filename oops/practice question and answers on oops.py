#oops
#1Create class Employee with:
'''•	name
•	salary
•	designation
•	display()'''

'''class Employee_Details():
    def Data(self,name,salary,designation):
        self.name=name
        self.salary=salary
        self.designation=designation
    def display(self):
        print(self.name,self.salary,self.designation)
a=Employee_Details()
a.Data("Ramana",15000,"tailor")
a.display()

b=Employee_Details()
b.Data("Suvarna",20000,"Trainer")
b.display()'''
#using constructor



'''class Employee_Details():
    def __init__(self,name,salary,designation):
        self.name=name
        self.salary=salary
        self.designation=designation
    def display(self):
        print(self.name,self.salary,self.designation)
a=Employee_Details("suvarna",20000,"Trainer")
a.display()'''

#using run time inputs

'''class Employee_Details():
    def __init__(self):
        self.name=input("enter name")
        self.salary=int(input("enter salary"))
        self.designation=input("enter designation")
    def display(self):
        print(self.name,self.salary,self.designation)
a=Employee_Details()
a.display()'''










