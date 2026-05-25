#Tuple Practice
'''1. Sum of Tuple
Input:
1 2 3 4
Output:
10 '''
#ans
'''t=tuple(map(int,input("enter nums").split()))
print(sum(t))  '''

#2. Count Occurrences
'''Input:
1 2 2 3 2
2
Output:
3  '''
#ans
'''t=tuple(map(int,input("enter nums").split()))
x=int(input( "enter which number you want to count"))
print(t.count(x))'''

#🔸 3. Find Index
'''Input:
10 20 30 40
30
Output:
2 '''
#ans
'''t=tuple(map(int,input("Enter numbers").split()))
x=int(input("Enter which number you want to find index"))
print(t.index(x)) '''

#Tuple Unpacking
'''Input:
1 2 3
Output:
1 2 3 '''

'''a,b,c=tuple(map(int,input("Enter nums").split()))
print(a,b,c) '''

#Check Element Exists
'''Input:
1 2 3 4
3
Output:
Yes '''
#ans
'''t=tuple(map(int,input("Enter nums").split()))
x=int(input("Enter number for check"))

if x in t:
    print("yes")
else:
    print("no")'''

#Max and Min (Without built-in)
'''t = tuple(map(int, input().split()))

max_val = t[0]

for i in t:
    if i > max_val:
        max_val = i

print(max_val)
________________________________________

'''
#Reverse Tuple
'''t=tuple(map(int,input("Enter nums").split()))
print(t[::-1])'''

#Remove Duplicates using Tuple
'''t=tuple(map(int,input("Enter nums").split()))
print(tuple(set(t))) '''























