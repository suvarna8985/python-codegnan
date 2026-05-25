#string concate and formatting
'''1.	Take name and age → print:
My name is ___ and I am ___ years old '''

#ans
'''name=input("enter name")
age=int(input("enter age"))
print(f"My name is {name} and I am {age} years old")'''

#2.	Take two numbers → print sum using f-string
'''num1=int(input("enter num1"))
num2=int(input("enter num2"))
print(f"sum is {num1+num2}")'''

#3.	Print float value up to 2 decimal places
'''num=float(input("enter number"))
print(f"{num:.2f}")
print(f"{num:.1f}")
print(f"{num:.3f}")
print(f"{num:.4f}")'''

#4 Taking decimals from user (INTERVIEW LEVEL)
'''num = float(input("Enter number: "))
decimals = int(input("Enter decimal places: "))

print(f"{num:.{decimals}f}")'''

#interview
#We use format specifiers like .2f in f-strings or format() method. It allows us to control how many decimal places we want to display.”

#Print 100/3 with 4 decimal places
'''result=100/3
print(f"{result:.4f}")'''

#4.	Swap two variables and print using format()
'''a=5
b=6
a,b=b,a
#print("swap{},{}".format(a,b))
print(f"swap{a},{b}") '''

#5.	Print multiplication table using f-string
'''num=int(input("enter a number"))
for i in range(1,11):
    print(f"{num}x{i}={num*i}")'''

#6.	Print: 
'''Name: Suvarna
Age: 25
City: Vijayawada'''

#ans
'''name=input("enter name")
age=int(input('enter age'))
city=input('enter city')
#print("my name is{} and my age is{} and my city is{}".format(name,age,city))
print(f"{name},{age},{city}")'''

#7.	Format number with commas
#👉 Example: 1000000 → 1,000,000 
'''num=int(input("enter number"))
print(f"{num:,}")'''

#8.	Print percentage with 2 decimal places
'''num=float(input("enter number"))
print(f"{num:.2%}")'''

#9.	Align text: 
'''Name      Age
Suvarna   25   '''

'''name="suvarna"
age=31
print(f"{'Name':<10}{'Age':<5}") #< → left alignment
                                  #10 → width (space reserved)
print(f"{name:<10}{age:<5}")'''

#10.	Take input and print in this format: 
#Hello SUVARNA (uppercase)
name=input("enter name")
result="Hello" +" " +name.upper()
print(f"the for mat is{result}")












































