#inheritance Person-->student
#this is call Parent instead of Person
'''class Person():
    def __init__(self,name,age):
        self.name=name
        self.age=age
        #print("Added Parent")
class Student(Person):
    def __init__(self,name,age,course):
        super().__init__(name,age)
        self.course=course
        #print("child Details")
a=Person("suvarna",31)
print(a.name)
print(a.age)  '''


'''class Person():
    def __init__(self,name,age):
        self.name=name
        self.age=age
        #print("Added Parent")
class Student(Person):
    def __init__(self,name,age,course):
        super().__init__(name,age)
        self.course=course
        #print("child Details")
a=Student("suvarna",31,"course")
#print(a.name)
#print(a.age)
#print(a.course)
#or
#print(a.name, a.age, a.course)
print("Name:", a.name, "Age:", a.age, "Course:", a.course)'''

#codegnan institute project
class CodegnanMember():
    def __init__(self,name,age,address):
        self.name=name
        self.age=age
        self.address=address
class Mentor(CodegnanMember):
    def __init__(self,name,age,address,subject,salary,experience):
        super().__init__(name,age,address)
        self.subject=subject
        self.salary=salary
        self.experience=experience
class Student(CodegnanMember):
    def __init__(self,name,age,address,course,duration,fee):
        super().__init__(name,age,address)
        self.course=course
        self.duration=duration
        self.fee=fee
class Developer(CodegnanMember):
    def __init__(self,name,age,address,technology,project,salary):
        super().__init__(name,age,address)
        self.technology=technology
        self.project=project
        self.salary=salary
class Worker(CodegnanMember):
    def __init__(self,name,age,address,work_type,salary):
        super().__init__(name,age,address)
        self.work_type=work_type
        self.salary=salary
class Receptionist(CodegnanMember):
    def __init__(self,name,age,address,shift,salary):
        super().__init__(name,age,address)
        self.shift=shift
        self.salary=salary
#institute=CodegnanMember("suvarna",31,"Rayanapadu")
institute=Mentor("suvarna",31,"Rayanapadu","python",30000,5)
print(institute.name,institute.age,institute.address,institute.subject,institute.salary,institute.experience)
        

























        
