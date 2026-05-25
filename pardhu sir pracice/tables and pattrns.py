#tables
'''n=int(input("enter a table"))
for i in range(1,11):
    j=n*i
    print(n,"x",i,"=",j)'''
    
'''n=int(input("entera table"))
x=int(input('enter a number'))
for i in range(1,n+1):
    for j in range(1,x+1):
        a=i*j
        print(i,"X",j,"=", a)'''
#reverse order
'''n=int(input("enter a table"))
x=int(input('enter a number'))
for i in range(1,n+1):
    for j in range(x,0,-1):
        a=i*j
        print(i,"X",j,"=", a)'''
#i want only multiplicands only even
'''n=int(input("enter a table"))
x=int(input('enter a number'))
for i in range(1,n+1):
    for j in range(0,x+1,2):
        a=i*j
        print(i,"X",j,"=", a)'''
#i want only multiplicands only odd
'''n=int(input("enter a table"))
x=int(input('enter a number'))
for i in range(1,n+1):
    for j in range(1,x+1,2):
        a=i*j
        print(i,"X",j,"=", a)'''

#prime numbers upto 100

'''for num in range(2,101):
    for i in range(2,int(num**0.5)+1):
        if num % i==0:
            break
    else:
            print(num,end=" ")'''
# print numbers count upto 100
'''count=0
for i in range(100):
    count += 1
    print(count,end=" ")'''
#Fibonacci up to 100
#Each number is the sum of the previous two numbers.
'''a=0
b=1
while a<=100:
    print(a,end=" ")
    c=a+b
    a=b
    b=c'''
#fibonacci sum upto 100
'''a=0
b=1
total = 0
while a<=100:
    print(a,end=" ")
    total += a
    c=a+b
    a=b
    b=c
print("sum is",total)'''
    

        

    
