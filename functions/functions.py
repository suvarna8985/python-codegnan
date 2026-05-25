#functions
'''a=10
b=20
print("the sum is",a+b)
print("the diff is",a-b)
print("the product is",a*b)

a=100
b=200
print("the sum is",a+b)
print("the diff is",a-b)
print("the product is",a*b)

a=1000
b=2000
print("the sum is",a+b)
print("the diff is",a-b)
print("the product is",a*b)'''

'''def calculate(a,b):
    print("the sum is",a+b)
    print("the diff is",a-b)
    print("the product is",a*b)
calculate(10,20)    
calculate(100,200)
calculate(1000,2000)'''

'''def calculate(a,b):
    print("the integer division is",a//b)
    print("the power is",a**b)
    print("the modulus is",a%b)
calculate(10,5)'''

#run time
'''def add(a,b):
     c=a+b
     print(c)
add(5,7)'''

'''def add():
    a=int(input("enter a value is"))
    b=int(input("enter b value is"))
    print(a+b)
add()'''

'''def fullname():
    fname=input("first name")
    lname=input("last name")
    print(fname+" "+lname)
fullname()'''

#recursive function
'''def add():
    a=int(input("a value"))
    b=int(input("b value"))
    print(a+b)
    add()
add()'''

'''def mul(a,b):
    print(a*b)
mul(3,4)'''

'''def mul(a,b):
    return a*b
print(mul(3,4))'''

#print v/s return
'''def cal(a,b):
    c=a+b
    d=a-b
    e=a*b
    print(c)
    print(d)
    print(e)
cal(2,4)'''

'''def cal(a,b):
    c=a+b
    d=a-b
    e=a*b
    print(c,d,e)
    
cal(2,4)'''

'''def cal(a,b):
    c=a+b
    d=a-b
    e=a*b
    return c
    return  d
    return e
print(cal(2,4))'''
#the above code gives only 6 because only do one operation it used in realtime ,if u want to all write allin single return
#like return c,d,e

'''def cal(a,b):
    c=a+b
    d=a-b
    e=a*b
    return c,d,e
    
print(cal(2,4))'''
#if you want to print one condition put remaing in comment like belove
'''a = 2
b = 4

choice = int(input("Enter choice (1-Add, 2-Sub, 3-Mul): "))

if choice == 1:
    print(a + b)
elif choice == 2:
    print(a - b)
elif choice == 3:
    print(a * b)
else:
    print("Invalid choice")'''

# use return
'''                                                                                                                                                                           m,mmmmmmmmmmmmmmmmmmmmmmmmmmm,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,def calculate(choice):
    a=2
    b=4
    if choice == 1:
        return a+b
    elif choice == 2:
        return a-b
    elif choice == 3:
        return a*b
    else:
        return "Invalid choice"
print(calculate(choice))'''

def calculate(choice):
    a = 2
    b = 4

    if choice == 1:
        return a + b
    elif choice == 2:
        return a - b
    elif choice == 3:
        return a * b
    else:
        return "Invalid choice"

#Write a function that takes an integer as input and returns TRUE if the number is even, otherwise returns FALSE.



'''def is_even(number):
    if number % 2 == 0:
        return True
    else:
        return False
print(is_even(4))'''

#Write a function that takes a list as input and returns its length.
'''lst=[10,20,30,40,50]
def length(lst):
    return len(lst)
print(length(lst))'''

#in real time two methods one is
while True:
    def cal():
        a=int(input("enter a value"))
        b=int(input("enter b value"))
        option=int(input('''choose the option
                              1.add
                              2.sub
                              3.mul'''))
        if option==1:
            print(a+b)
        elif option==2:
            print(a-b)
        elif option==3:
            print(a*b)
    cal()

#2nd
'''def add():
    print(a+b)
def sub():
    print(a-b)
def mul():
    print(a*b)
while True:
    a=int(input("enter a value"))
    b=int(input("enter b value"))
    option=int(input(choose the option
                     1.add
                     2.sub
                     3.mul))
    if option==1:
        add()
    elif option==2:
        sub()
    elif option==3:
        mul()'''
   


