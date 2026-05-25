#sets practice
'''1. Remove Duplicates
Input:
1 2 2 3 4 4
Output:
1 2 3 4  '''
#ans
'''nums=list(map(int,input("enter numbers").split()))
print(set(nums))'''

#Count Unique Elements
'''Input:
1 2 2 3 3 3
Output:
3 '''

'''nums=list(map(int,input().split()))
print(len(set(nums)))  '''

#Union Count
'''Input:
1 2 3
2 3 4
Output:
4  '''
'''a=set(map(int,input("enter numbers").split()))
b=set(map(int,input("enter numbers").split()))
print(len(a | b))'''

#. Intersection Elements
'''Input:
1 2 3
2 3 4
Output:
2 3  '''
#ans
'''a=set(map(int,input("enter numbers").split()))
b=set(map(int,input("enter numbers").split()))
#print(a&b)
print(*(a&b))'''

#. Difference
'''Input:
1 2 3 4
2 4
Output:
1 3 '''
#ans
a=set(map(int,input("enter numbers").split()))
b=set(map(int,input("enter numbers").split()))
#print(a-b)
print(*(a-b))







