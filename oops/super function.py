#super function()
#super()
'''the super function is used to call the methods from the parent (base class) inside the child class (derived class)
it helps in method overriding constructor chaining and avoids directly using the parent class name.'''

'''class Parent():
    def __init__(self,name):
        self.name=name
        print("parent constructor")
class Child(Parent):
    def __init__(self,name,age):
        self.age=age
        print("child constructor")
a=Child("punith",7)'''

#above code only i got child but i want parent also so then we can apply super()
class Parent():
    def __init__(self,name):
        self.name=name
        print("parent constructor")
class Child(Parent):
    def __init__(self,name,age):
        super().__init__(name)
        self.age=age
        print("child constructor")
a=Child("punith",7)
print(a.name)
print(a.age)
