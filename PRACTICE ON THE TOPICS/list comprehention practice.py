#Practice list comprehention

#1
'''1. Create numbers list
👉 Create a list from 1 to 10
Output: [1,2,3,4,5,6,7,8,9,10]
'''
#ans
'''nums=[i for i in range(1,11)]
print(nums) '''

#2. Square numbers
'''👉 Create squares from 1 to 5
Output: [1,4,9,16,25]'''
#ans
'''squares=[i*i for i in range(1,6) ]
print(squares)'''

#. Multiply by 2
'''👉 From list [1,2,3,4], create new list
Output: [2,4,6,8]'''
#ans
'''list=[1,2,3,4]
mul=[i*2 for i in list]
print(mul)'''

#Convert to uppercase
'''👉 "python" →
Output: ['P','Y','T','H','O','N']'''
#ans
'''name="python"
result=[ch.upper() for ch in name]
print(result)'''

#Add 5 to each element
'''👉 [10,20,30] →
Output: [15,25,35]'''
#ans
'''list=[10,20,30]
result=[i+5 for i in list]
print(result)'''

#Even numbers
'''👉 From 1 to 20, get only even numbers'''
#ans
'''list=[i for i in range(1,21) if i%2==0]
print(list)'''

#Odd numbers
'''👉 From 1 to 15, get only odd numbers '''

'''list=[i for i in range(1,16) if i%2!=0]
print(list) '''

#Numbers greater than 10
'''👉 From [5,12,7,18,3] →
Output: [12,18]'''
#ans
'''nums=[5,12,7,18,3]
list=[i for i in nums if i>10 ]
print(list) '''

#. Remove vowels
'''👉 "suvarna" →
Output: ['s','v','r','n'] '''
#ans
'''name="suvarna"
result=[ch  for ch in name if ch not in "aeiouAEIOU" ]
print(result)  '''

#. Positive numbers
'''👉 From [-2,3,-1,5,6] →
Output: [3,5,6]'''
#ans
'''list=[-2,3,-1,5,6]
result=[i for i in list if i>0]
print(result)'''

#. Replace negative with 0
'''👉 [-1,2,-3,4] →
Output: [0,2,0,4]'''
#ans
'''list=[-1,2,-3,4]
num=[0 if i<0  else i for i in list ]
print(num) '''

#Even → "Yes", Odd → "No"
'''👉 [1,2,3,4] →
Output: ['No','Yes','No','Yes'] '''
#ans
'''list=[1,2,3,4]
result=['yes' if i%2==0 else 'No' for i in list ]
print(result) '''

#Length of each word
'''👉 ["hi","hello","python"] →
Output: [2,5,6]'''
#ans
'''list=["hi","hello","python"]
result=[len(i) for i in list]
print(result)  '''

#. First letter of each word
'''👉 ["apple","banana","cherry"] →
Output: ['a','b','c']'''
#ans
'''list=["apple","banana","cherry"]
result=[i[0] for i in list]
print(result) '''

#. Remove spaces
'''👉 "my name" →
Output: ['m','y','n','a','m','e']  '''
#ans
'''name="my name"
result=[ch for ch in name if ch!=" "]
print(result)'''

'''10. Practice Tasks for YOU
Try now:
1.	Create list of cubes (1–10) 
2.	Get only odd numbers from list 
3.	Count digits in string 
4.	Create list of first letters of words 
5.	Remove spaces from string  '''

#1 ans
'''cubes=[i*i*i for i in range(1,11)]
print(cubes)  '''

#2 ans
'''odd=[i for i in range(1,11) if i%2!=0]
print(odd) '''

#3 ans
'''name="python"
result=[name.count(ch) for ch in name]
print(result) '''

#4 ans
'''words=["python","java","sql"]
result=[word[0] for word in words]
print(result)  '''

#5 ans
'''name="my sql"
result=[ch for ch in name if ch!=" "]
print(result)'''















































