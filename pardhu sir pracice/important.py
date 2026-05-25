#important
#print numbers up to 100
'''for num in range(2, 101):
    
    for i in range(2, num):
        if num % i == 0:
            break
    else:
        print(num, end=" ")'''
#or
'''for num in range(2, 101):   # numbers from 2 to 100
    is_prime = True
    
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            is_prime = False
            break
    
    if is_prime:
        print(num, end=" ")'''
#prime numbers count up to 100
'''count = 0
for num in range(2,101):
    for i in range(2,num):
        if num % i == 0:
            break
    else:
        count += 1
print("Total",count)'''
#or
'''count = 0

for num in range(2, 101):
    for i in range(2, num):
        if num % i == 0:
            break
    else:
        count += 1

print("Total prime numbers:", count)'''

#Fibnocci up to 100
'''a = 0
b = 1

while a <= 100:
    print(a, end=" ")
    
    next = a + b
    a = b
    b = next'''

#palindrome number
'''num = int(input("Enter a number: "))

original = num
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

if original == reverse:
    print("Palindrome")
else:
    print("Not Palindrome")'''

#Factorial of a number


