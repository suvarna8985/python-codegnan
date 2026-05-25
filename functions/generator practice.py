#generator practice
#Write a generator to print odd numbers up to n.
#1
'''def odd_num(n):
    for i in range(1,n,2):
      if i % 2!=0:
       yield i

g=odd_num(10)
print(list(*g))'''

#2 even
'''def even_num(n):
    for i in range(0,n):
        if i % 2 ==0:
            yield i
g=even_num(12)
print(list(g))'''

#3Write a Python generator function called fibonacci_gen(n) that generates the first n numbers of
#the Fibonacci sequence.
'''def fibonacci_num(n):
    a,b = 0,1
    for _ in range(n):
        yield a
        a,b = b,a+b
        
g=fibonacci_num(10)
print(list(g))'''

#Squares Generator

#Create a generator squares(n) that yields squares of numbers from 1 to n.

#Hint: yield i*i

'''def square_gen(n):
    for i in range(n):
        yield i*i
g=square_gen(12)
print(list(g))'''

#reverse a number Write a generator reverse_numbers(n) that yields numbers from n down to 1.

#Hint: Use range(n, 0, -1)
'''def rev_gen(n):
    for i in range(n,0,-1):
        yield i
g=rev_gen(50)
print(list(g))'''

#Character Generator :Write a generator char_generator(s) that yields each character in a string s one by one.

#Hint: Loop through the string and yield each character.

'''def char_generator(word):
    for ch in word:
        yield ch
word=input("enter a word")
g=char_generator(word)
print(list(g))'''

#prime numbers
def prime_num(num):
    if num < 2:
        return False
    for i in range(2,int(num**0.5)+1):
        if num % i==0:
            return False
        return True
def prime_gen(n):
    for i in range(2,n):
        if prime_num(i):
            yield i
n=int(input("enter a number:"))
g=prime_gen(n)
print(list(g))



            

