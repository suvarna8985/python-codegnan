#hackerrank sums using chatgpt
#even or odd
'''n=int(input())
if n%2==0:
    print("Even")
else:
    print("Odd")'''
#2 Positive, Negative or Zero
'''n=int(input())
if n>0:
    print("Positive")
elif n<0:
    print("Negative")
else:
    print("Zero")'''

#3 Question: Divisible by 3 and 5
'''n=int(input())
if n%3==0 and n%5==0:
    print("FizzBuzz")  #divisible means remainder 0,so we have to use %
elif n%3==0:
    print("Fizz")
elif n%5==0:
    print("Buzz")
else:
    print("None")'''
#4 Given three integers separated by space, print the largest one.
#a, b, c = map(int, input().split())

a,b,c = map(int,input().split())
if a>=b and a>=c:
    print(a)
elif b>=a and b>=c:
    print(b)
else:
    print(c)
    



