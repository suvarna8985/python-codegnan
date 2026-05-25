#Data types practice
#1
'''a = 10
b = 3.5
c = a + b
print(type(c))'''
#2
'''x = "10"
y = int(x)
print(type(y))'''

#3
'''a = [1,2,3]
a[0] = 10
print(a)'''

#4
'''t = (1,2,3)
t[0] = 10
print(t)'''

#5
'''s = {1,2,3,2,1}
print(s)'''

#6
'''d = {"name":"Suvarna", "age":31}
print(d["age"])'''

#7
'''x = True
y = False
print(x + y)'''

#8
'''a = 10
b = 20
c = a / b
print(type(c))'''

#Practical Coding Questions
#1 Take input from user and print its data type

'''a=int(input())
print(type(a))'''

#2 Convert float to int, int to string, string to float
'''a=4.5
b=int(a)
print(b)'''

'''a=5
b=float(a)
print(b)'''

'''a=6
b=str(a)
print(b)'''

'''a="4"
b=float(a)
print(b)'''

#3 Create a list, tuple, set, and dictionary
'''a=[10,20,30,40,50]
print(a)

b=(10,20,30,40,50)
print(b)

c={1,4,6,9,10,12,45}
print(c)

d={"name":"suvarna","age":30}
print(d)'''

#4 Access elements from list, tuple, dictionary

'''a=[10,20,30,40]
print(a[3])'''

'''t=(10,20,30,40,50)
print(t[1])
print(t[-1])'''

'''a={"name":"suvarna","age":31,"city":"Rayanapadu","village":"mandepudi"}
print(a["name"])'''

#5 Change list element
'''a=[10,20,30,40,50]
a[1] = 200
print(a)'''

#6 Merge two lists
'''a=[2,3,5,6,7]
b=[20,30,10,50,60]
print(a+b)'''

#7 Find length, min, max of numeric data
'''a=[10,20,30,40,50,60,70,80,90]
print(len(a))
print(min(a))
print(max(a))'''

#8 Check type of variable using type()
'''a=5
print(type(a))'''

#9  Perform arithmetic operations with int, float, complex

'''a=5
b=4
print("Addition",a+b)

print("Addition",a-b)
print("multiplication",a*b) '''

#Arithmetic Operations with int
a = 10
b = 3

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Power:", a ** b)
#Arithmetic Operations with float
x = 10.5
y = 2.5

print("Addition:", x + y)
print("Subtraction:", x - y)
print("Multiplication:", x * y)
print("Division:", x / y)
print("Floor Division:", x // y)
print("Modulus:", x % y)
print("Power:", x ** y)
#Arithmetic Operations with complex

# Complex number format: a + bj

c1 = 3 + 4j
c2 = 1 + 2j

print("Addition:", c1 + c2)
print("Subtraction:", c1 - c2)
print("Multiplication:", c1 * c2)
print("Division:", c1 / c2)

'''⚠ Note:

Floor division (//) and Modulus (%) do not work with complex numbers

Only + - * / are allowed

🔹 Mixed Data Type Example

Python automatically converts smaller type to bigger type.

a = 5        # int
b = 2.5      # float
c = 1 + 1j   # complex'''

print(a + b)   # int + float → float
print(a + c)   # int + complex → complex
print(b + c)   # float + complex → complex
#10 bool
print(True and True)    # True
print(True and False)   # False
print(False and True)   # False
print(False and False)  # False









