#remove stars
'''n=5
for i in range(5):
    for j in range(5):
        if  i==0 or j==0:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()'''

'''n=5
for i in range(5):
    for j in range(5):
        if  i==0 or j==0 or i==n-1 or j==n-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()'''
'''n=5
for i in range(5):
    for j in range(5):
        if  i==0 or j==0 or i==n-1 or j==n-1 or i==2 or j==2:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()'''

'''n=5
for i in range(5):
    for j in range(5):
        if i==2 or j==2:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()'''

'''n=5
for i in range(5):
    for j in range(5):
        if i==1 or j==2:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()'''
#'A'
'''n=5
for i in range(5):
    for j in range(5):
        if i==0 or j==0  or i==2 or j==n-1 :
            print("*",end="")
        else:
            print(" ",end="")
        
    print()'''
#'B'
'''n=5
for i in range(5):
    for j in range(5):
        if (i==0 and  j!=n-1) or \
           (i==n//2 and j!=n-1) or \
           (i==n-1 and j!=n-1) or \
           j==0 or \
           (j==n-1 and i!=0 and i!=n//2 and i!=n-1):
             print("*",end="")
        else:
            print(" ",end="")
    print()'''
#'C'
'''n=5
for i in range(5):
    for j in range(5):
        if i==0 or j==0 or i==n-1:
            print("*",end="")
        else:
            print(" ",end="")
    print()'''
