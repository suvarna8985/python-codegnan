#list practice
#1 Create a list of 5 numbers and print it.
'''a=[1,2.3,"python",True,5+6j]
print(a)

#2 Find the length of a list.
result=len(a)
print(result)

#3 Access the first and last elements of a list.
first=a[0]
last=a[-1]
print("first element is",first)
print("last element is",last)

#4Add an element to the end of a list.
a.append(3)
print(a)
#5 Remove an element from a list.
a.remove(1)
print(a)   '''


#1. Sum of List
'''Input:
Enter numbers: 1 2 3 4
Output:
Sum = 10'''

# ans
'''numbers = list(map(int, input("Enter numbers: ").split()))
sum=0
for i in numbers:
    sum += i
    #print(f"sum is{sum}")    this is inside loop it prints many times next one outside loop it prints one time
print(f"sum is{sum}")'''

#2Input:
'''1 5 3 9 2
Output:
Max = 9
________________________________________'''

'''nums=list(map(int,input("Enter numbers:").split()))
print(f"maximum number is {max(nums)}")  '''

#Reverse List
'''Input:
1 2 3 4
Output:
4 3 2 1
________________________________________'''
#1
'''nums=list(map(int,input("Enter numbers:").split()))
print(list(reversed(nums)))'''

#2 model

'''nums=list(map(int,input("Enter numbers:").split()))
print(nums[::-1])'''

#3 model
'''nums=list(map(int,input("Enter numbers:").split()))
rev=[]
for i in nums:
    rev=[i]+rev
print(rev)
'''
#4. Remove Duplicates
'''Input:
1 2 2 3 4 4
Output:
1 2 3 4'''
#ans
'''nums=list(map(int,input("Enter numbers:").split()))
print(set(nums))
'''
#5. Count Even Numbers
'''Input:
1 2 3 4 5 6
Output:	
Even count = 3
________________________________________

'''
#ans
'''nums=list(map(int,input("Enter numbers:").split()))
count=0
for i in nums:
    if i%2==0:
        count += 1
        print(i,end=" ")
print("\nEven nums",count)'''

#Second Largest Number (IMPORTANT)
'''Input:
10 20 4 45 99
Output:	
Second largest = 45'''
#ans
'''nums=list(map(int,input("Enter numbers:").split()))
nums=list(set(nums))#removed duplicates
nums.sort()
print("second largest=",nums[-2])'''

#how to find largest without using max
nums=list(map(int,input("Enter nums:").split()))
maximum=nums[0]#assume index 0 number is maximum
for i in nums:
    if i > maximum:
        maximum = i
print("Maximum num is",maximum)
    











