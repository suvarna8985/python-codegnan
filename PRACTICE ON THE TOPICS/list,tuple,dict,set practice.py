#list,set,tuple,dict,practice  questions and answers
'''LIST PRACTICE QUESTIONS

1.	Create a list of 5 numbers and print it.
2.	Find the length of a list.
3.	Access the first and last elements of a list.
4.	Add an element to the end of a list.
5.	Remove an element from a list. '''

#1 ans
'''num=list(map(int,input("enter numbers").split()))
print(num) '''

#2 ans
'''num=list(map(int,input("enter numbers").split()))
print(len(num)) '''

#3 ans
'''num=[2, 4.5 ,67, "python", 6+5j]
print(num[0])
print(num[4])'''

#4 ans
'''num=[2, 4.5 ,67, "python", 6+5j]
num.append(5)
print(num) '''

#5ans
'''num=[2, 4.5 ,67, "python", 6+5j, 5]
num.remove(5)
print(num)  '''

'''Intermediate
6.	Reverse a list.
7.	Find the maximum and minimum values in a list.
8.	Count how many times a number appears in a list.
9.	Merge two lists into one.
10.	Sort a list in ascending order  '''

#6 ans
'''num=[2, 4.5 ,67, "python", 6+5j, 5]
num.reverse()
print(num)'''

#7 ans
'''num=[45,32,12,8,90,46]
print(max(num))
print(min(num))'''
#8 ans
'''num=[2,3,6,7,9,2,45,67,8,4,2,3,4]
print(num.count(2))
'''

#9 ans
'''a=[2,3,4,5,6,7]
b=[1,4,6,8,10]
print(a+b) '''

#10 ans
'''num=[12,45,67,43,23,78,90]
num.sort()
print(num)'''

'''Tricky
11.	Remove duplicate elements from a list.
12.	Find the second largest number in a list.
13.	Convert a list of strings to uppercase.
14.	Check if a list is empty or not.
15.	Create a list of squares from 1 to 10.'''

#11 ans
'''num=[2,3,6,7,9,2,45,67,8,4,2,3,4]
print(set(num)) '''
#or
'''num=[2,3,6,7,9,2,45,67,8,4,2,3,4]
unique=[]
for i in num:
    if i not in unique:
        unique.append(i)
print(unique) '''

#12 ans
'''num=[12,45,67,43,23,78,90]
num.sort()
print(num[-2]) '''
#13 ans
'''a=["python","sql","java"]
upper_words=[]
for i in a:
    upper_words.append(i.upper())
print(upper_words)'''

#14 ans
'''num=[]
if not  num:
    print("list is empty")
else:
    print("list is not empty") '''

#15 ans
'''squares=[]
for i in range(1,11):
    squares.append(i **  i)
print(squares)'''


# TUPLE PRACTICE QUESTIONS
''' Basic
1.	Create a tuple with 4 elements.
2.	Access the second element of a tuple.
3.	Find the length of a tuple.
4.	Convert a tuple into a list.
5.	Check whether an element exists in a tuple.'''

#1 ans
'''num=tuple(map(int,input("Enter numbers").split()))
print(num) '''

#2 ans
'''num=(2,4.5,"python",5+9j)
print(num[1]) '''

#3 ans

'''num=(2,4.5,"python",5+9j)
print(len(num)) '''

#4 1ns

'''num=(2,4.5,"python",5+9j)
print(list(num)) '''

# 5 ans
'''num=(2,4.5,"python",5+9j)
value=input("Enter value to check")

if value in num:
        print(" exist")
else:
        print(" not exist") '''
#or

    
'''num=(2,4.5,"python",5+9j)
if not num:
    print("not exist")
else:
    print("exist") '''

#Intermediate
'''6.	Find the index of an element in a tuple.
7.	Count occurrences of an element in a tuple.
8.	Convert a list into a tuple.
9.	Unpack a tuple into variables.
10.	Concatenate two tuples. '''

#6 ans
'''num=(2,4.5,"python",5+9j)
print(num.index("python"))'''

#7 ans
'''num=(2,4,2,5,7,2,9)
print(num.count(2)) '''

# 8 ans
'''a=[3,5,6.8,"java",5+8j]
print(tuple(a))'''

#9 ans
'''num=(2,4,2,5,7,2,9)
print(*num)'''

#10 ans
'''a=(1,2,3,4,5)
b=(4,6,7,8,9)
print(a+b) '''

''' Tricky
11.	Find the maximum and minimum in a tuple.
12.	Check if a tuple contains only numbers.
13.	Convert a tuple of characters into a string.
14.	Create a tuple with one element.
15.	Loop through a tuple and print elements.
________________________________________'''
#11 ans
'''a=(23,43,56,87,12,4,22,90,68,98)
print(max(a))
print(min(a))'''
#12 ans
'''a=(23,4.7,"java",6+8j)
for i in a:
    if type(i)!= int and type(i)!=float:
        print("Not only numbers")
        break
else:
    print("only numbers")'''

#13 ans
'''a=('p','y','t','h','o','n')
result="".join(a)
print(result) '''

#14 ans

'''a=(5, )
print(a) '''

#15 ans
'''a=(23,4.7,"java",6+8j)
for i in a:
    print(i)  '''

 #SET PRACTICE QUESTIONS
'''Basic
1.	Create a set with 5 elements.
2.	Add an element to a set.
3.	Remove an element from a set.
4.	Check if an element is present in a set.
5.	Find the length of a set. '''

#1 ans
'''num={12,3.4,"python",9+7j}
print(num) '''

#2 ans

'''num={12,3.4,"python",9+7j}
result=num.add(5)
print(num)'''

#3 ans
'''num={12,3.4,"python",9+7j}
num.remove(12)
print(num)'''

#4 ans
'''num={12,3.4,"python",9+7j}
if 5 in num:
    print(" present")
else:
    print(" not present") '''

#5 ans
'''num={12,3.4,"python",9+7j}
print(len(num))'''

#Intermediate
'''6.	Find the union of two sets.
7.	Find the intersection of two sets.
8.	Find the difference between two sets.
9.	Remove duplicate elements from a list using a set.
10.	Convert a set into a list. '''

#6 ans
'''a={1,2,3,4,5}
b={2,5,7,8,9}
print(a | b)'''

# 7 ans
'''a={1,2,3,4,5}
b={2,5,7,8,9}
print(a & b) '''

#8 ans
'''a={1,2,3,4,5}
b={2,5,7,8,9}
print(a - b)'''

#9 ans
'''a=[1,2,5,6,7,2,4,6,8,9,10,2]
print(set(a)) '''

#10 ans
'''a={1,2,5,6,7,2,4,6,8,9,10,2}
print(list(a)) '''
# Tricky
'''11.	Check if one set is a subset of another.
12.	Find common elements between two sets.
13.	Remove all elements from a set.
14.	Create a set from a string.
15.	Find the symmetric difference of two sets.  '''

#11 ans

 #Check if one set is a subset of another.
'''a={1,2}
b={1,2,3}
print(a.issubset(b)) '''

#12 ans
'''a={1,2,3,4,5}
b={2,5,7,8,9}
print(a & b)'''

#13 ans
'''a={1,2,5,6,7,2,4,6,8,9,10,2}
a.clear()
print(a) '''

#14 ans
'''test="python"
result=set(test)
print(result)'''

#15 ans
#Elements present in either set but NOT in both
'''a={1,2,3}
b={6,7,8}
result=(a^b)
print(result)'''







    






























