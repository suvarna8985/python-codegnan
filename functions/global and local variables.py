#global and local variables:(Defination)

#variables inside and outside the function is called global and local variables
#a variable is defined  above the function and is accesible to the entire global space is called a global variable
#a variable is defined  inside the function is called local variable
#there are 4 steps
#1st case of global variable

'''a=2
def check():
    print("inside value is",a)
check()
print("outside value is",a)'''

#2nd case global variable
'''a=3
def check1():
    a=5
    a=a**2
    print("inside value is",a)
check1()
print("outside value is",a)'''

#3rd case of both global and local variable
'''a=4
b=4
def check2():
    a=10
    print("inside value is",a)
    a=15
    print("updated value is",a+5)
    b=13#local varible
    b=b+a
    print("value of b is",b)
check2()
print("a value is",a)
print("b value is",b)'''
#the local variable can not access to the outside ,it access only inside
#now i am taking b valu outside the it will come output


#usage of global keyword:Defination
#when user wants to access the global variable inside the function directly
#and carry forward the updated value even outside the function then we need to use global keyboard
'''a=6
def final():
    global a
    print("inside value is",a)
    a=15
    print("updated value is",a)
    b=20
    b=b+a
    print("value of b is",b)
final()
print("a value is",a)
print("b value is",b)'''

# the above code b value error came then we will use global of b also
'''a=6
def final():
    global a
    print("inside value is",a)
    a=15
    print("updated value is",a)
    global b
    b=20
    b=b+a
    print("value of b is",b)
final()
print("a value is",a)
print("b value is",b)'''

#or

'''a=6
def final():
    global a,b
    print("inside value is",a)
    a=15
    print("updated value is",a)
    
    b=20
    b=b+a
    print("value of b is",b)
final()
print("a value is",a)
print("b value is",b)'''


