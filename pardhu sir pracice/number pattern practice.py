#numbers practice
'''
123
894
765
nums=[1,2,3,8,9,4,7,6,5]
index=0
for i in range(3):
    for j in range(3):
        print(nums[index],end="")
        index += 1
    print()'''
#2
'''
147
258
369
nums=[1,4,7,2,5,8,3,6,9]
index=0
for i in range(3):
    for j in range(3):
        print(nums[index],end="")
        index += 1
    print()'''
#3
'''
167
258
349
nums=[1,6,7,2,5,8,3,4,9]
index = 0
for i in range(3):
    for j in range(3):
        print(nums[index],end="")
        index+=1
    print()'''
#4
'''
123
654
789
nums=[1,2,3,6,5,4,7,8,9]
index =0
for i in range(3):
    for j in range(3):
        print(nums[index],end="")
        index += 1
    print()'''
#5
'''
024
 68
  10
n=3
x=0
for i in range(n):
    for j in range(i):
        print(" ",end="")
    for k in range(n-i):
        print(x,end="")
        x += 2
    print()'''

#6
'''
   1
  234
 56789
10111213141516
n=4
x=1
for i in range(n):
    for j in range(n-i-1):
        print(" ",end="")
    for k in range(2*i+1):
        print(x,end="")
        x += 1
    print()'''

#7 ABC
'''
   A
  BCD
 EFGHI
JKLMNOP
n=4
ch=65
for i in range(n):
    for j in range(n-i-1):
        print(" ",end="")
    for k in range(2*i+1):
        print(chr(ch),end="")
        ch += 1
    print() '''   

#8
'''   A
  ABA
 ABCBA
ABCDCBA'''
n = 4

for i in range(n):
    # print spaces
    for j in range(n - i - 1):
        print(" ", end="")

    # print ascending letters
    for k in range(i + 1):
        print(chr(65 + k), end="")

    # print descending letters
    for k in range(i - 1, -1, -1):
        print(chr(65 + k), end="")

    print()









