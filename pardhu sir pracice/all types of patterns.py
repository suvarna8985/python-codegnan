#all types of patterns
'''
    *
   ***
  *****
 *******
*********
n=5
for i in range(n):
    for j in range(n-i-1):
        print(" ",end="")
    for  k in range(2*i+1):
        print("*",end="")
    print()'''
'''
*********
 *******
  *****
   ***
    *
n=5
for i in range(n):
    for j in range(i):
        print(" ",end="")
    for  k in range(2*(n-i)-1):
        print("*",end="")
    print()'''


'''
1
12
123
1234
12345
n=6
for i in range(n):
    for j in range(1,i+1):
        print(j,end="")
   
    print()'''
'''
1
22
333
4444
55555
n=6
for i in range(n):
    for j in range(1,i+1):
        print(i,end="")
   
    print()'''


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
'''
5
54
543
5432
54321
n = 5

for i in range(1, n+1):          # rows
    for j in range(n, n-i, -1):  # numbers decreasing
        print(j, end="")
    print()'''
'''
1
23
456
78910
1112131415
n=6
x=1
for i in range(n):
    for j in range(1,i+1):
        print(x,end="")
        x += 1
   
    print()'''
#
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
#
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
#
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
#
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
#
'''
    *    
   * *   
  *   *  
 *     * 
*********
n=5
for i in range(n):
    for j in range(9):
        if(i==n-1)or(i+j==4)or(j-i==4):
            print("*",end="")
        else:
            print(" ",end="")
    print()'''
#
'''    *
   ***
  *****
 *******
*********
*********
 *******
  *****
   ***
    *
n=5
for i in range(n):
    for j in range(n-i-1):
        print(" ",end="")
    for  k in range(2*i+1):
        print("*",end="")
    print()
n=5
for i in range(n-1):
    for j in range(i+1):
        print(" ",end="")
    for  k in range(2*(n-i-1)-1):
        print("*",end="")
    print()'''

#heart symbol pattern
'''
 ** ** 
*  *  *
 *   * 
  * *  
   *   

rows=5
cols=7
for i in range(rows):
    for j in range(cols):
        if i==0 and (j==1 or j==2 or j==4 or j==5):
            print("*",end="")
        elif i==1 and (j==0 or j==3 or j==6):
            print("*",end="")
        elif i==2 and (j==1 or j==5):
            print("*",end="")
        elif i==3 and (j==2 or j==4):
            print("*",end="")
        elif i==4 and j==3:
            print("*",end="")
        else:
            print(" ",end="")
    print() '''
#butterfly pattern
n=4
for i in range(n):
    for j in range(i+1):
        print("*",end="")
    for j in range(2*(n-i-1)):
        print(" ",end="")
    for j in range(i+1):
        print("*",end="")
    print()

for i in range(n,0,-1):
    for j in range(i):
        print("*",end="")
    for j in range(2*(n-i)):
        print(" ",end="")
    for j in range(i):
        print("*",end="")
    print()
    
   
    


