#list comprehension practice
#a=[expr for var in collection/range]
#1Create a list of numbers from 1 to 10 using list comprehension.
'''a=[i for i in range(1,11)]
print(a)'''

#2Create a list of squares of numbers from 1 to 10.
'''a=[i**2 for i in range(1,11)]
print(a)'''

#3Create a list of even numbers between 1 and 20.
'''a=[i for i in range(1,21) if i%2==0]
print(a)'''

#4Create a list of odd numbers from a given list
#nums = [1,2,3,4,5,6,7,8,9,10]
'''nums = [1,2,3,4,5,6,7,8,9,10]
a=[i for i in nums if i%2!=0]
print(a)'''

#5Create a list of numbers greater than 50 from
'''nums = [12, 67, 45, 89, 23, 90, 34]
a=[i for i in nums if i>50]
print(a)'''

#6Convert all elements in a list to strings
data = [1, 2, 3, 4]
a=[i for i in data]
print(str(a))

'''🟡 Conditional List Comprehension

From a list, create a new list containing only positive numbers
nums = [-5, 3, -1, 7, -9, 2]

Create a list of numbers divisible by 3 between 1 and 50.

From a list, replace even numbers with "Even" and odd numbers with "Odd"
nums = [1,2,3,4,5]

Create a list of lengths of words that have more than 3 characters
words = ["hi", "hello", "python", "is", "great"]

🔵 String-based Questions

Convert all names to uppercase
names = ["suvarna", "sai", "ramana"]

Create a list of words that start with a vowel
words = ["apple", "banana", "orange", "grape", "umbrella"]

Create a list of first characters of each word
words = ["Python", "Java", "C", "JavaScript"]

Remove all spaces from a string and store characters in a list
s = "hello world"

🟣 Nested List Comprehension

Flatten the list
matrix = [[1,2], [3,4], [5,6]]

Create a list of all numbers from 1 to 3 repeated 3 times

Create a list of pairs (i, j) where i and j are from 1 to 3.

Create a 2D list (matrix) of zeros with 3 rows and 3 columns.

🔴 Interview-Level / Logical

From a list, create a new list with unique elements only
nums = [1,2,2,3,4,4,5]

Create a list of palindromes from
words = ["madam", "python", "level", "world"]

Create a list of numbers whose square is greater than 100
nums = [5, 8, 9, 11, 3]

From a sentence, create a list of words longer than 4 characters
"Python list comprehensions are powerful"

🧠 Challenge (Optional)

Create a list of prime numbers between 1 and 50 using list comprehension.

Convert a list of temperatures in Celsius to Fahrenheit

From two lists, create a list of common elements
a = [1,2,3,4]
b = [3,4,5,6]'''



