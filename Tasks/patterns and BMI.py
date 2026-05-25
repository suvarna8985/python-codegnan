#pattern Tasks

'''n = 4

for i in range(1, n + 1):
    # first spaces
    for j in range(n - i):
        print(" ", end="")

    # stars
    for j in range(2 * i - 1):
        print("*", end="")

    # last spaces
    for j in range(n - i):
        print(" ", end="")

    print()'''

#pyramid pattern
n = 4

for i in range(4):
    print(" " * (n - i), end="")
    
    print("*" * (2 * i - 1), end="")  
    print(" " * (n - i))              
print()

#pattern1
'''for i in range(5):
    for j in range(i+1):
        print("*",end="")
    print()'''
#pattern2
'''n=5
for i in range(5):
    for j in range(n-i):
        print("*",end="")
    print()'''
#3pattern
'''for i in range(5):
    for j in range(5):
        print("*",end="")
    print()'''

#BMI
while True:
    name=input("enter your name")
    weight=float(input("enter your weight"))
    feet=int(input("enter your height in feet"))
    metres = feet*0.3048
    BMI = weight/(metres*metres)

    if BMI< 18.5:
        print("under weight")
    elif BMI >= 18.5 and BMI <= 24.9:
        print("normal weight")
    elif BMI >= 25 and BMI <=29.9:
        print("over weight")
    else:
        print("obecity")
    
