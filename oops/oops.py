#oops
#1.A class contains attributes,variables,methods and functions that can manipulate the data.
#2.An object is an initiation of a clsss.
#3.Methods are Functions defined inside the body of a class.
#4,class is the blueprint of an object.


#oops suntax
'''class classname():
    name="suvarna"
    age=31
    place="vja"
    def fname(self):
        print(statements.....)
a=classname()
print(dir(a))
a.fname()'''

#class declaration
'''class Details():
    name="suvarna"
    age=31
    place="vja"
    def display(self):
        print(self.name,self.age,self.place)
a=Details()
print(dir(a))
a.display()'''

#object instantiation
'''class Details():
    def Data(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)
a=Details()
print(dir(a))
a.Data("Ramana",30,"vja")
a.display()
b=Details()
b.Data("Bhargav",10,"vja")
b.display()'''

#object initialization
'''class Details():
    #create a constructor
    def __init__(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
            print(self.name,self.age,self.place)
a=Details("suvarna",31,"vja")
print(dir(a))
a.display()'''

#task
'''class Details():
    #create a constructor
    def _init_(self):
        self.name=input("name")
        self.age=int(input("age"))
        self.place=input("place")
    def display(self):
        print(self.name,self.age,self.place)
a=Details()
a.display()'''


'''class Details():
    #create a constructor
    def _init_(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)
a=Details(input("name"),int(input("age")),input("place"))
a.display()'''



#difference b/w _ and __
#We generally use it for private variables,that means whenever we use __ our python interpreter treats it as a special variable in order to avoid name conflict with methods and inner classes
'''class Employee():
    def __init__(self):
        self.name="pooja"
        self._mailid="pooja@codegnan.com"
        self.__salary=10000#private variable
a=Employee()
print(dir(a))
print(a.name)
print(a._mailid)
#print(a.__salary)
print(a._Employee__salary)'''


#task
'''class Employee1():
    def __init__(self):
        self.name="siri"
        self._mailid="sirichandanakolipaka@gmail.com"
        self.__salary=30000#priavte variable
class Employee2():
    def __init__(self):
        self.name="sai"
        self._mailid="saivenkatcool@gmail.com"
        self.__salary=40000
a=Employee2()
print(dir(a))
print(a.name)
print(a._mailid)
#print(a.__salary)
print(a._Employee2__salary)'''


#Polymorphism
#operator overloading
'''a=4;b=8
print(a+b)
print(a._add_(b))
print(a._add_(5))
print(a._sub_(3))
print(a._mul_(9))
#print(a._div_(2))#error
print(a._pow_(2))
print(a._ge_(1))
print(a._le_(1))
a=[1,2,3,4,5,6,7];b=[5,6,7,8,9,10]
print(a+b)
print(a._add_(b))
print(a._getitem_(5))
print(b._getitem_(4))
a="code";b="gnan"
print(a+b)
print(a._add_(b))
a="python";b="course"
print(a._add_(" "+b))
print("siri"._add_(" "+"kolipaka"))'''
