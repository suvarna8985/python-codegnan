#operator overriding
'''class A():
    def __init__(self,a):
        self.a=a
    def __add__(self,value):
        return self.a*value.b
class B():
    def __init__(self,b):
        self.b=b
x=A(5)
y=B(10)
#x=5
#y=10
print(x+y)'''

#method overloading
'''class New():
    def sum(self,a=None,b=None,c=None):
        if a!=None and b!=None and c!=None:
            print("the sum is",a+b+c)
        elif a!=None and b!=None:
            print("the product is",a*b)
        else:
            print("program ends")
x=New()
x.sum()
x.sum(3,4)
x.sum(4,5,3)'''

#values instead of None
'''class New():
    def sum(self,a=5,b=6,c=7):
        if a!=5 and b!=6 and c!=7:
            print("the sum is",a+b+c)
        elif a!=5 and b!=6:
            print("the product is",a*b)
        else:
            print("program ends")
x=New()
x.sum()
x.sum(1,2)
x.sum(1,2,3)'''

#method overriding
'''class Animal():
    def speak(self):
        print("animal can make sounds")
class Dog():
    def speak(self):
        print("dog can barks")
a=Animal()
b=Dog()
a.speak()
b.speak()'''

'''class Vehicle():
    def model(self):
        print("car model is very nice")
class Color():
    def model(self):
        print("model of the car color is very nice")
a=Vehicle()
b=Color()
a.model()
b.model()'''

#task marks analyzer
marks=int(input("enter the no.of students"))
count=[]
for i in range(marks):
    mark=int(input("enter the marks"))
    count.append(mark)
for j in count:
    print(j)
heighest_marks=max(count)
lowest_marks=min(count)
total_marks=sum(count)
average=total_marks/len(count)

print("\nMarks Analysis.....")
print(".....................")
print("heighest marks",heighest_marks)
print("lowest marks",lowest_marks)
print("average",average)



























