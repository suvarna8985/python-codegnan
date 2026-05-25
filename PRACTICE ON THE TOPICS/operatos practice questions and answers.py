#operators answers
'''1.	Take two numbers from user and print:
o	Addition
o	Subtraction
o	Multiplication'''
'''a=int(input("enter a value"))
b=int(input("enter b value"))
print("Addition",a+b)
print("Subtraction",a-b)
print("Multiplication",a*b)'''

#2.	Take a number and print its square and cube.
'''a=int(input("enter a value"))
print("Square",a*a)
print("Cube",a*a*a)'''
#3.	Take two numbers and print:
'''o	Quotient using /
o	Floor division using //
o	Remainder using %'''
'''a=int(input("a value"))
b=int(input("b value"))
print("Quotient",a/b)
print("Floor division",a//b)
print("module",a%b)'''

#4	Check whether a number is even or odd using %.
'''while True:
    a=int(input("a value"))

    if a%2==0:
            print("even")
    else:
            print("odd")'''
#5.	Calculate simple interest:
#Formula → (P * T * R) / 100
'''p=float(input("enter principle amount"))
t=float(input("enter time"))
r=float(input("enter rate of interest"))
si=p*t*r/100
print("simple interest is",si)'''

#6.	Take two numbers and print which one is greater.
'''a=int(input("a value"))
b=int(input("b value"))
if a<=b:
    print("b is greater")
else:
    print("a is greater")'''
#7	Check whether a number is positive, negative, or zero.
'''while True:
    a=int(input("a value"))
    if a>0:
        print("positive")
    elif a<0:
        print("negative")
    else:
        print("zero")'''
#88.	Take age as input.
'''If age >= 18 → print "Eligible to vote"
else → print "Not eligible"'''
'''while True:
    age=int(input())
    if age>=18:
        print("eligible")
    else:
        print("not eligible")'''
#9.	Take two numbers and check whether they are equal.
'''a=int(input())
b=int(input())
if a==b:
    print("equal")'''
#10	Check whether a number lies between 10 and 50.
'''while True:
    a=int(input("enter a value "))
    if 10<=a<=50:
        print("it is lies between 10 and 50")
    else:
        print("invalid")'''

#3️⃣ Logical Operators
#11.	Take a number and check whether it is between 1 and 100.
'''while True:
    a=int(input("enter a value"))
    if a >= 1 and a <= 100:
        print("it lies")
    else:
        print("invalid")'''

#12.	Take username and password.
'''If username == "admin" and password == "1234"
→ print "Login Success"'''
'''while True:
    username=input("enter username")
    password=input("enter password")
    if username=="admin" and password=="1234":
        print("Login Success")
    else:
        print('invalid')'''
#13.	Take marks.
'''If marks >= 35 and marks <= 100
→ print "Pass"  '''
'''while True:
    marks=int(input("enter marks"))
    if marks >= 35 and marks <= 100:
        print("pass")
    else:
        print("fail")'''
#14.	Check whether a year is a leap year:
'''year % 4 == 0 and year % 100 != 0
or
year % 400 == 0'''
'''
while True:
    year=int(input("enter a year"))
    if year % 4 == 0 and year % 100 != 0 or year % 400 == 0 :
        print("leap year")
    else:
        print('not leap')'''
#15.	Use not operator to reverse a boolean value
'''a=input("enter a True or False")
a=a.lower()
print("reverse value",not a)'''

#16.	Take a number and add 10 using +=.
'''num=int(input("enter a number"))
num += 10
print("After adding 10",num)'''

#17.	Take a number and multiply by 5 using *=.

'''num=int(input("enter a number"))
num *= 5
print("After multiply 5",num)'''

#18.	Start with a = 50.
#Subtract 20 using -=.

'''num=int(input("enter a number"))
num -= 20
print("After subtract 20",num)'''

#19.	Start with x = 100.
#Divide by 4 using /=.
'''num=int(input("enter a number"))
num /= 4
print("After Divide 4",num)'''

#20.	Write a program using all assignment operators in one program
'''num = int(input("Enter a number: "))

print("Original value:", num)

num += 5
print("After += 5:", num)

num -= 2
print("After -= 2:", num)

num *= 3
print("After *= 3:", num)

num /= 2
print("After /= 2:", num)

num %= 4
print("After %= 4:", num)

num **= 2
print("After **= 2:", num)

num //= 2
print("After //= 2:", num)'''

#🔹 5️⃣ Bitwise Operators (Interview Level)
#21.	Perform bitwise AND on two numbers.
'''a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

result = a & b

print("Bitwise AND result:", result)'''

#22.	Perform bitwise OR on two numbers.
'''a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

result = a | b

print("Bitwise OR result:", result)'''

#23.	Left shift a number by 2
'''a=int(input("enter a number"))
result= a << 2
print("left shift",result)'''

#24.	Right shift a number by 1.
'''a=int(input("enter a number"))
result= a >> 1
print("right shift",result)'''

#25.	Find bitwise NOT of a number.
'''a=int(input("enter a number"))
result= ~ a
print("bitwise not",result)'''

#6️⃣ Mixed Logic Practice (Important 🔥)

#26.	Check whether a number is divisible by both 3 and 5.
'''while True:
    a=int(input("enter a number"))
    if a % 3 == 0 and a % 5 ==0:
        print("valid")
    else:
        print("invalid")'''
#27.	Take 3 numbers and print the largest
'''a=int(input("enter a value"))
b=int(input("enter b value"))
c=int(input("enter c value"))
if a>=b and a>=c:
    print("a is greater")
elif b>=a and b>=c:
    print("b is greater")
else:
    print("c is greater")'''

#28.	Swap two numbers without using third variable.
'''a=10
b=20
a,b=b,a
print(a)
print(b)'''

#29.	Check whether a character is vowel or consonant
'''while True:
    character=input("enter character")
    if character in "aeiouAEIOU":
        print("vowel")
    else:
        print("consonant")'''

#30.	Take salary.
'''If salary > 50000 → Tax 20%
else → Tax 10%'''
'''while True:
    salary=int(input("enter salary"))
    if salary > 50000:
        print("Tax 20%")
    else:
        print("Tax 10%")'''

#💡 Interview Type Trick Questions
'''print(5 > 3 and 2 < 1)
print(10 or 20)
print(not(5 > 2))'''
'''a = 5
a += 3 * 2
print(a)'''

print(2 ** 3 ** 2)








