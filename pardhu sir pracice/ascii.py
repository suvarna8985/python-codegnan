#ASCII PRACTICE IN MORNING
#1Take input from user and print its ASCII value.
'''while True:
    a=input("enter a character")
    print(ord(a))'''
#2
'''User gives a number → print character.

Example:

Input: 97
Output: a '''

'''while True:
    a=int(input("enter a number"))
    print(chr(a))'''
#3 Print all uppercase letters using ASCII
'''for i in range(65,91):
    print(chr(i),end=" ")'''

#4 Print all lowercase letters using ASCII
'''for i in range(97,123):
    print(chr(i),end="")'''
#5 Q5. Alphabet Increasing Pattern
'''A
AB
ABC
ABCD
ABCDE'''

'''n=5
for i in range(5):
    for j in range(i+1):
        print(chr(65+j),end="")
    print()'''

'''n=5
for i in range(5):
    for j in range(i+1):
        print(chr(65+i),end="")
    print()'''

#6
'''n=4
ch=65
for i in range(1,n+1):
    for j in range(i):
        print(chr(ch),end="")
        ch += 1
    print()'''

#all alphabets print
n=7
ch=65
for i in range(1,n+1):
    for j in range(i):
        print(chr(ch),end="")
        ch += 1
    print()


