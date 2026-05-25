#practice questions on file handling
#1 . Problem
'''Read a file and print its content.
Input file (data.txt)
Python
Java
C++
Output
Python
Java
C++
Constraints
•	File size ≤ 1MB '''
#ans
'''file=open("data.txt","r")
data=file.read()
print(data)
file.close() '''

#2.Problem 2: Count Lines in File

'''Count number of lines in a file.
Input (file)
Apple
Banana
Mango
Orange
Output
4
Constraints
1 ≤ lines ≤ 10000 '''
#ans
'''file=open("data.txt","r")
data=file.readlines()
print(len(data))
file.close()'''

#Problem 3: Count Words in File
'''Input file
Python is easy
Python is powerful
Output
Total words: 6
Constraints
File size ≤ 1MB'''
#ans
'''file=open("data.txt","r")
data=file.read()
data1=data.split()
print(len(data1))
file.close() '''

#Problem 4: Append Student Name
'''Problem
Write a program to append student names to a file.
Input
Enter name: Ravi
Enter name: Ram
Enter name: Anu
File Output
Ravi
Ram
Anu'''
#ans
'''file=open("data.txt","a")
while True:
    name=input("Enter Name")
    file.write(name+"\n")
    choice = input("Do u want add another name(yes/no)?")

    if choice == "no":
        break
        
   
file.close()  '''

#Problem 5: Find Longest Word in File
'''Input File
python
programming
code
developer
Output
programming
Constraints
1 ≤ words ≤ 10000'''
#ans
'''file=open("data.txt","r")
data=file.read()
words=data.split()

longest_word=""
for word in words:
    if len(word)>len(longest_word):
        longest_word=word
print(longest_word)
file.close()  '''

#Question
'''Write a program to count vowels in a file.
Input file
Python Programming
Output
Vowels: 4'''
#ans
file=open("data.txt","r")
data=file.read()

count=0
for ch in data:
    if ch.lower() in "aeiou":
        count=count+1
print("vowels",count)
file.close()
    








