'''1️⃣ Print Numbers
•	Print numbers from 1 to 10
•	Print numbers from 10 to 1
•	Print only even numbers from 1 to 20
•	Print only odd numbers from 1 to 20'''

#1
'''for i in range(1,11):
    print(i)'''
#2
'''for i in range(10,0,-1):
    print(i)'''
#3
'''for i in range(1,21):
    if i%2==0:
        print(i)'''
#4
'''for i in range(1,21):
    if i%2!=0:
        print(i)'''
'''2️⃣ Sum Problems
•	Find the sum of numbers from 1 to n
•	Find the sum of even numbers from 1 to 50
•	Find the sum of digits of a number
o	Example: 1234 → 1+2+3+4 = 10'''

#1
'''n=int(input("enter the numbers from 1 to n"))
total=0
for i in range(1,n+1):
     total=total+i
     print(total)'''
#how to add list of numbers
'''nums = [10, 20, 30, 40, 50, 45]

total = 0

for num in nums:
    total = total + num

print("Sum is:", total)'''

#by using built in function sum()
'''nums=[10,20,30,40,50]
result=sum(nums)
print(result)'''
#2
'''n= int(input("enter a value from 1 to 50"))
total=0
for i in range(1,51):
    if i%2==0:
        total=total+i
        print(total)'''
#i want final answer
'''n=int(input("enter a value"))
total = 0
for i in range(1,n+1):
    if i%2 == 0:
        total += i
print("final sum is",total)'''

#3
'''n=int(input("enter a digit"))
total=0
while n>0:
    digit = n%10 #it gives last digit like remainder
    total += digit #add digit to total
    n = n // 10
    #remove last digit like it is in quitient
print("sum of digits",total)'''

'''3️⃣ Multiplication Table
•	Print multiplication table of a given number
Example: 5 →
5 x 1 = 5
5 x 2 = 10
…
5 x 10 = 50'''
#ans
'''while True:
    n=int(input("enter a number"))
    for i in range(1,11):
         j=n * i
         print(n,"*",i,"=",j)'''

#i want to what i gave number upto tables print
'''n=int(input("enter a given number"))
for i in range(1,n+1):
    print("table of",i)
    for j in range(1,11):
        print(i, "*", j, "=", i*j)'''

'''🔹 Part 2: Pattern Programs (Important 🔥)
4️⃣ Star Patterns
*
**
***
****
*****
________________________________________
*****
****
***
**
*
________________________________________
    *
   **
  ***
 ****
*****
________________________________________
5️⃣ Number Patterns
1
12
123
1234
12345
________________________________________
1
22
333
4444
55555
________________________________________

'''
#1
'''n=5
for i in range(5):
    for j in range(i+1):
        print("*",end=" ")
    print()'''
#2
'''n=5
for i in range(5):
    for j in range(n-i):
        print("*",end="")
    print()'''
#3

'''for i in range(1,6):
    for j in range(1,i+1):
        print(j,end=" ")
    print()'''
#4

'''for i in range(1,6):
    for j in range(1,i+1):
        print(i,end="")
    print()'''

'''Part 3: While Loop Practice
6️⃣ Reverse a Number
Example:
Input: 1234
Output: 4321
________________________________________
7️⃣ Check Palindrome Number
Example:
121 → Palindrome
123 → Not Palindrome
________________________________________
8️⃣ Count Digits in a Number
Example:
12345 → 5 digits
________________________________________

'''

#6 reverse
'''n=int(input("enter a digit"))
reverse=0
while n>0:
    digit=n%10
    reverse=reverse*10+digit
    n=n//10
print("the reverse num is",reverse)'''

#7 palidrome number
'''while True:
    num=int(input("enter a digit"))
    original=num
    reverse=0
    while num>0:
        digit=num%10
        reverse=reverse*10+digit
        num=num//10
    if original==reverse:
        print("the palindrome num")
    else:
        print("not palindrome")'''
      
# word palindrome
'''while True:
    word=input("enter a word")
    if word==word[::-1]:
        print("palindrome")
    else:
        print("not palindrome")'''

#or

'''word = input("Enter a word: ")

reverse = ""

for ch in word:
    reverse = ch + reverse

if word == reverse:
    print("Palindrome")
else:
    print("Not Palindrome")'''

#count
while True:
    num=int(input("enter a number"))
    count = 0
    while num>0:
        num=num//10
        count = count+1
    print("total digits is",count)

'''Part 4: Logical Loop Problems (Important for Interviews)
9️⃣ Factorial of a Number
Example:
5 → 5 × 4 × 3 × 2 × 1 = 120
________________________________________
🔟 Prime Number Check
Check whether a number is prime or not.
________________________________________
1️⃣1️⃣ Print Prime Numbers from 1 to 50
________________________________________
1️⃣2️⃣ Fibonacci Series (First n numbers)
Example:
0 1 1 2 3 5 8 13 ...'''

#9 Factorial of a number means:

#👉 Multiply that number with all numbers below it until 1.
#5! = 5 × 4 × 3 × 2 × 1
#n! = n × (n-1) × (n-2) × ... × 1

'''num=int(input("enter a number"))
fact=1
while num>0:
    fact=fact*num
    num=num-1
print("the factor of a number is",fact)'''
    
#10
'''while True:
    num = int(input("Enter a number: "))

    if num <= 1:
        print("Not Prime")
    else:
        for i in range(2, num):
            if num % i == 0:
                print("Not Prime")
                break
        else:
            print("Prime")'''

#or efficient method
num = int(input("Enter a number: "))

if num <= 1:
    print("Not Prime")
else:
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime")

#Because we only need to check factors up to √num (square root of num).

#Not till num-1.

#11
num=int(input("enter numbers from 1 to 50"))
for i in range(1,51):
    if i<=1:
        print("not prime")
    elif i % 2==0:
        print("not prime")
        break
    else:
        print("prime")
        







    
