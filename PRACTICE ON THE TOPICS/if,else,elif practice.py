#practice on if,else,elif

'''Python Practice Questions – if, else, elif
🟢 Basic Level	
1.	Write a program to check whether a number is positive or negative.
2.	Write a program to check whether a number is even or odd.
3.	Write a program to check whether a person is eligible to vote (age ≥ 18).
4.	Write a program to check whether a given number is greater than 10 or not.
5.	Write a program to check whether a character is a vowel or consonant.'''


'''#1
num=int(input("Enter a number is"))
if num>0:
    print("it is a positive number")
else:
    print("it is a negative number")'''

#2
'''num=int(input("enter a number is"))
if num%2==0:
    print("Even")
else:
    print("Odd")'''

#3
'''age=int(input("enter the age is"))
if age>=18:
    print("Eligible to vote")
else:
    print("Not Eligible to vote")'''

#4
'''num=int(input("enter a number is"))
if num>10:
    print("greater")
else:
    print("less")'''
#5
'''ch = input("Enter a character: ")

if ch in "aeiouAEIOU":
    print("Vowel")
else:
    print("Consonant")'''

#Intermediate Level
'''6.	Write a program to find the largest of two numbers.
7.	Write a program to find the largest of three numbers using elif.
8.	Write a program to check whether a year is a leap year or not.
9.	Write a program to check whether a given number is:
o	Positive
o	Negative
o	Zero
10.	Write a program to calculate student grade:
•	Marks ≥ 90 → Grade A
•	Marks ≥ 75 → Grade B
•	Marks ≥ 50 → Grade C
•	Else → Fail'''

#6
'''a=int(input("enter the first num is"))
b=int(input("enter the second num is"))

if a>b:
    print("the largest num is",a)
else:
    print("the largest num is",b)'''

#7
    
'''a=int(input("enter the first num is"))
b=int(input("enter the second num is"))
c=int(input("enter the third num is"))

if a>b and a>c:
    print("the largest num is",a)
elif b>c and c>a:
    print("the largest num is",b)
else:
    print("the largest num is",c)'''

#8
'''year=int(input("enter the year is"))
if  year%4==0:
    print("Leap year")
else:
    print("not leap year")'''

#9
'''num=int(input("Enter a number is"))
if num>0:
    print("it is a positive number")
elif num<0:
    print("it is a negative number")
else:
    print("it is a zero")'''

#10
'''marks=int(input("enter your marks"))
if marks>=90:
    print("Grade A")
elif marks>=75:
    print("Grade B")
elif marks>=50:
    print("Grade c")
else:
    print("Fail")'''

#11
#11.	Write a program to check login status:
#	If username and password are correct → Login Successful
#	Else → Login Failed

'''user_name=input("enter your name")
password=int(input("enter your password"))
if user_name=="suvarna" and password==12345:
    print("login successfully")
else:
    print("login failed")'''

#12
'''12.	Write a program to calculate electricity bill:
•	Units ≤ 100 → ₹1 per unit
•	Units ≤ 200 → ₹2 per unit
•	Units > 200 → ₹3 per unit '''

'''units= int(input("enter your electricity bill"))
if units <= 100:
    bill = units * 1
elif units <= 200:
    bill = units * 2
else:
    bill = units * 3
    print("the total bill is",bill)

units = int(input("Enter your electricity units: "))

if units <= 100:
    bill = units * 1
elif units <= 200:
    bill = units * 2
else:
    bill = units * 3 

print("The total bill is", bill)'''

#13
'''13.	Write a program to check traffic signal:
•	Red → Stop
•	Yellow → Ready
•	Green → Go'''
'''signal=input("enter signal color").lower()
if signal=="red":
    print("STOP")
elif signal=="green":
    print("GO")

elif signal=="yellow":
    print("Ready")
else:
    print("invalid")'''

#14
'''14.	Write a program to create a simple calculator using if-elif:
•	Addition
•	Subtraction
•	Multiplication
•	Division'''

'''a=int(input("enter a value"))
b=int(input("enter b value"))
if a+b:
    print("Addition",a+b)
elif a-b:
    print("subtraction",a-b)
elif a*b:
    print("multiplication",a*b)
elif a%b:
    print("Division",a%b)'''

'''a = int(input("Enter a value: "))
b = int(input("Enter b value: "))
op = input("Enter operation (+, -, *, /): ")

if op == "+":
    print("Addition =", a + b)
elif op == "-":
    print("Subtraction =", a - b)
elif op == "*":
    print("Multiplication =", a * b)
elif op == "/":
    print("Division =", a / b)
else:
    print("Invalid operation")'''

#15
'''15.	Write a program to check whether a number is:
•	Divisible by 3
•	Divisible by 5
•	Divisible by both'''

num = int(input("Enter a number: "))

if num % 3 == 0 and num % 5 == 0:
    print("Divisible by both 3 and 5")
elif num % 3 == 0:
    print("Divisible by 3")
elif num % 5 == 0:
    print("Divisible by 5")
else:
    print("Not divisible by 3 or 5")

