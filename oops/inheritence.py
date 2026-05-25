#single inheritance
'''class RBI():#parent class
    cash=100000
    @classmethod #decorate with out also this will run
    def available_cash(cls):
        #print("available_cash is",cls.cash)
        print("available_cash is",RBI.cash)
class SBI(RBI):#child-1
    pass
class HDFC(RBI):#child-2
    cash=50000
    def new_cash(cls):
        #print("new cash is",cls.cash+cls.cash)
        print("new cash is",cls.cash+RBI.cash)
a=HDFC()
a.available_cash()
a.new_cash()'''



#task
#Father-->weight
#mother-->height
#kid-->DOB
'''class Father():
    def weight(cls):
        print("weight is 65 kgs")
class Mother():
    def Height(cls):
        print("height is 5.5 inches")
class Kid():
    def DoB(cls):
        print("just born.....")
a=Father()
a.weight()
b=Mother()
b.Height()
c=Kid()
c.DoB()'''
#applying inheritance
#multiple inheritance
'''class Father():
    def weight(cls):
        print("weight is 65 kgs")
class Mother():
    def Height(cls):
        print("height is 5.5 inches")
class Kid(Father,Mother):
    def DoB(cls):
        print("just born.....")
c=Kid()
c.weight()
c.Height()
c.DoB()'''

#Multi-level inheritance
class Grand_parent():
    def land(cls):
        print("land is 2 echores")
class Parent(Grand_parent):
    def house(cls):
        print("house")
class Child(Parent):
    def vehicle(cls):
        print("vehicle")
a=Child()
a.land()
a.house()
a.vehicle()

#super function()
the super function is used to call the methods from the parent (base class) inside the child class (derived class)
it helps in method overriding constructor chaining and avoids directly using the parent class name.
