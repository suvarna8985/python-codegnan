# dict practice quetions and answers
#1 Question 1: Print Value
'''Input:
{'a': 10, 'b': 20}
key = 'a'
👉 Output: 10'''
# ans
'''n={
    'a':10,
 'b':20
    }
print(n['a'])'''

#: Count Frequency
'''👉 Input:
aabbc
👉 Output:
a:2 b:2 c:1'''

# ans
'''n="aabbc"
result=n.count("a")
print(result) '''

#Student Marks
'''👉 Input:
3
ram 80
sam 90
tom 70
👉 Output:
Average = 80'''
# ans

'''n=int(input("Enter how many students"))
total=0
for i in range(n):
    name=input("Enter names")
    marks=int(input("Enter marks"))
    total += marks
    average=total/n

print("Average",average) '''

#Find Max Value
'''👉 Input:
{'a': 10, 'b': 50, 'c': 30}
👉 Output:
b
________________________________________'''
'''n={
    'a':10,'b':50,'c':30
    }
max_key=max(n,key=n.get)
print(max_key)'''

#Merge Two Dictionaries
'''👉 Input:
d1 = {'a':1, 'b':2}
d2 = {'b':3, 'c':4}
👉 Output:
{'a':1, 'b':3, 'c':4} '''
#ans

''' d1 = {'a':1, 'b':2}
d2 = {'b':3, 'c':4}
print(d1 | d2)'''

#Word Count (IMPORTANT🔥)
'''👉 Input:
"this is is test"
👉 Output:
this:1 is:2 test:1  '''
#ans
'''n="this is is test"
for word in n:
    result=n.count(word)
print(result)'''

#answer
n="this is is test"
words=n.split()

for word in set(words):
    print(word,":",words.count(word))
























