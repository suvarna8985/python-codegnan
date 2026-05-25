#practice all patterns
#1
'''
*****
*****
*****
*****
*****
n=5
for i in range(n):
    for j in range(n):
        print("*",end="")
    print()
'''
#2
'''
*
**
***
****
*****
n=5
for i in range(n):
    for j in range(i+1):
        print("*",end="")
    print()'''
#3
'''
*****
****
***
**
*
n=5
for i in range(n):
    for j in range(n-i):
        print("*",end="")
    print()'''
#4
'''
*****
*   *
*   *
*   *
*****
n=5
for i in range(n):
    for j in range(n):
        if(i==0)or(j==0)or(i==n-1)or(j==n-1):
            print("*",end="")
        else:
            print(" ",end="")
    print()'''
#5
'''
1
12
123
1234
12345
n=5
for i in range(1,6):
    for j in range(1,i+1):
        print(j,end="")
    print()'''
#6
'''
12345
1234
123
12
1
n=6
for i in range(n):
    for j in range(1,n-i):
        print(j,end="")
    print()'''
#7
'''
1
23
456
78910
n=4
x=1
for i in range(n):
    for j in range(i+1):
        print(x,end="")
        x += 1
    print()'''
#8
'''
A
AB
ABC
ABCD
ABCDE
n=5
for i in range(n):
    for j in range(i+1):
        print(chr(65+j),end="")
    print()'''
#9
'''
A
BB
CCC
DDDD
EEEEE
n=5
for i in range(n):
    for j in range(i+1):
        print(chr(65+i),end="")
    print()'''
#10
'''
ABCDE
ABCD
ABC
AB
A
n=5
for i in range(n):
    for j in range(n-i):
        print(chr(65+j),end="")
    print()'''
#11
'''
    *
   ***
  *****
 *******
*********
n=5
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end="")
    for k in range(2*i-1):
        print("*",end="")
    print()'''







