#modules practice
'''Practice Questions
1️⃣ Generate a random number between 1 and 100.
2️⃣ Pick a random fruit from a list.
3️⃣ Shuffle a list of numbers.
4️⃣ Create a random password generator.'''
#1 ans
'''import random
a=random.randrange(1,101)
print(a)'''
#2 ans
'''import random
fruits=["banana","mango","grapes","papaya"]
print(random.choice(fruits))'''
#3ans
'''import random
nums=[1,3,4,6,9,7,3,8]
random.shuffle(nums)
print(nums)'''
#4 ans
'''import random
a=random.randrange(100000,999999)
print(a)'''
#math
'''Practice Questions
1️⃣ Find square root of a number.
2️⃣ Find factorial of a number.
3️⃣ Calculate area of circle using π.
4️⃣ Find power of a number'''
#1 ans
'''import math
print(math.sqrt(5))'''

#2 ans
'''import math
print(math.factorial(5))'''
#3ans
'''import math
r=4
print(math.pi*r*r)
#or
import math
r = 4
area = math.pi * r ** 2
print(area)'''
#4 ans
'''import math
print(math.pow(2,3))'''

#calendar
'''Practice Questions
1️⃣ Print calendar of current month.
2️⃣ Print calendar of full year.
3️⃣ Find which day 15 Aug 2026 is.
________________________________________'''

#1 ans
'''import calendar
print(calendar.month(2026,3))'''
#2 ans
'''import calendar
print(calendar.calendar(2026))'''
#3 ans
'''import calendar
day=calendar.weekday(2026, 3, 16)
print(calendar.day_name[day])'''
#datetime
'''Practice Questions
1️⃣ Print current date and time.
2️⃣ Print only year from current date.
3️⃣ 
________________________________________'''
#1 ans
'''from datetime import datetime
now=datetime.now()
print(now)'''

'''from datetime import date
now=date.today()
print(now)'''

#2 ans

'''from datetime import date
now=date.today()
print(now.year)
print(now.month)
print(now.day)'''
#3 ans

'''from datetime import date

birth_year = int(input("Enter your birth year: "))
current_year = date.today().year

age = current_year - birth_year
print("Your age is:", age)'''
#is operator

'''1️Write a program to check two variables refer to same object.
2️Show difference between == and is.'''
#1 ans
'''a=10
b=10
print(a is b)

a=15
b=5
b=a
print(a is b)'''

#2 ans
'''a=10
b=10
print(a==b)
print(a is b)'''

'''a=[1,2,3]
b=[1,2,3]
print(a==b)
print(a is b)'''

#sys module
'''1. Print Python version.
2️Write program using command line arguments.
3️Exit program using sys.exit().
________________________________________'''
#1 ans
'''import sys
print(sys.version)'''

#2 ans
'''import sys
print(sys.argv)'''

#3 ans
'''
import sys
print(sys.exit())'''

#re module
'''import re

text = "Python is powerful"

result = re.search("Python", text)

print(result)'''

#
'''import re

text = "My number is 987654"

print(re.findall("[0-9]", text))'''

'''1 Find all digits in string.
2️⃣ Validate email format.
3️⃣ Replace all spaces with dash.
4️⃣ Find all words starting with capital letter.'''

#1 ans
'''import re
text="python123 is verry 7890"
result=re.findall(r"\d",text)
print(result)'''
#2 ans
'''import re
#email="text123@gmail.com"
email=input("enter email")
pattern =r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

if re.match(pattern,email):
    print("valid email")
else:
    print("Invalid Email")'''

#3
'''import re
test="python is very easy"
result=re.sub(" ","-",test)
print(result)'''

#4 ans
'''import re
test="i am learning python"
result=re.sub(r'\b[a-z]', lambda x: x.group().upper(),test)
print(result)'''

#Hacker Rank style
'''Random Number Guess Game Create a program where:
    • computer generates random number
    • user guesses number
    • print Too High / Too Low'''
#ans
'''import random
number=random.randint(1,100)
while True:
    guess=int(input("Enter your guess(1-100)"))
    if guess>number:
        print("Too High")
    elif guess<number:
        print("Too low")
    else:
        print("Correct you gussed")
        break '''
#or

'''import random

number = random.randint(1, 100)
attempts = 0

while True:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess > number:
        print("Too High")
    elif guess < number:
        print("Too Low")
    else:
        print("Correct! Attempts:", attempts)
        break'''

#2
'''2️⃣ Password Generator
Generate 8 character password using:
•	letters
•	numbers
________________________________________'''
'''import random
import string

characters=string.ascii_letters+string.digits
password = ""
for i in range(8):
    password += random.choice(characters)

print("Generated password",password)'''

#3
'''Email Validator
Check whether email is valid using regex.
________________________________________'''
'''import re
email="suvarna@gmail.com"
pattern=r'^[a-zA-Z0-9.+_%]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

if re.match(pattern,email):
    print("valid mail")
else:
    print("invalid")'''

#4
'''4️⃣ Calendar Program
Input: month and year
Output: print calendar.
________________________________________'''
'''import calendar
year=int(input("enter year"))
month=int(input("enter month"))

print(calendar.month(year,month))'''

#5
'''5️⃣ Prime Number Generator
Generate random number and check prime.
______________________________________'''
'''import random
number=random.randint(1,100)

print("Generated Number",number)
if number>1:
    for i in range(2,number):
        if number % 2 == 0:
            print("not prime")
            break
        else:
            
            print("prime")
else:
    print("nor prime number")'''

#6
'''6️⃣ Date Difference
Input: two dates
Output: number of days difference.
________________________________________'''

'''from datetime import datetime
date1=input("Enter first date(YYYY-MM-DD)")
date2=input("Enter second date(YYYY-MM-DD)")#why here take strings because date'-'this symbol there so string not int
#convert date in string to dateformat so use 
d1=datetime.strptime(date1,"%Y-%m-%d")
d2=datetime.strptime(date2,"%Y-%m-%d")

difference=abs((d2-d1).days)
#abs use is any negative integer comes it converts positive
print("Number of Days",difference) '''

#7
'''7️⃣ Pattern Matcher
Find all phone numbers in string.
________________________________________'''
'''import re
test="suvarna123456"
print(re.findall(r"\d",test))'''

#or
import re
test = "call me 9876543210 or 9123456780"

result = re.findall(r"\d{10}", test)
print(result)




























