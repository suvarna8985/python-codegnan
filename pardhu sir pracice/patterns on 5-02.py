#i,j,k
'''for i in range(3):
    for j in range(10,13):
        for k in range(2):
            print(j,k)'''
'''for i in range(4):
    for j in range(i+1):
        print("*",end="")
    print()'''

'''for i in range(5,0,-1):
    for j in range(i):
        print("*",end=" ")
    print()'''
#
'''n=6
for i in range(1,6):
    for j in range(1,n-i+1):
        print(j,end=" ")
    print()'''
'''n=5
for i in range(5):
    for j in range(n-i):
        print("*",end=" ")
    print()'''
    
#i real time
'''n=int (input("enter a value"))
for i in range(n):
    for j in range(n-i):
        print("*",end=" ")
    print()'''
'''for i in range(1,6):
    for j in range(1,i+1):
        print(j,end=" ")
    print()'''
'''n=5
for i in range(5,0,-1):
    for j in range(5,n-i,-1):
        print(j,end="")
    print()'''

'''n=10
for i in range(10,14):
    for j in range(10,n+1):
        print(j,end="")
    print()'''
'''n=4
for i in range(4):
    for j in range(0,i):
        print(" ",end="")
    for k in range(n-i):
        print("*",end="")
    print()'''

'''n=5
for i in range(1,n):
    for j in range(i-1):
        print(" ",end="")
    for k in range(i,n):
        print(k,end="")
    print()'''

'''n=4
for i in range(4,0,-1):
    for j in range(n-i):
        print(" ",end="")
    for k in range(i,0,-1):
        print(k,end="")
    print()'''

'''n=4
for i in range(n):
    for j in range(i+1):
        print(chr(65+j),end="")
    print()'''

'''n=4
for i in range(4,0,-1):
    for j in range(n,n-i,-1):
        print(chr(64+j),end="")
    print()'''

'''n=4
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end="")
    print()'''
#reverse
'''n=4
for i in range(n,0,-1):
    for j in range(n,n-i,-1):
        print(j,end="")
    print()'''

'''n=4
for i in range(4):
    for j in range(i+1):
        print(chr(68-j),end="")
    print()'''

'''n=4
for i in range(4):
    for j in range(n-i-1):
        print(" ",end="")
    for k in range(i+1):
        print("*",end="")
    print()'''

#13-02
'''n=5
for i in range(6):
    for j in range(1,i+1):
        print(j,end="")
    print()'''
#* REVERSE
'''n=5
for i in range(5,0,-1):
    for j in range(i):
        print("*",end="")
    print()'''
#A AB ABC ABCD
'''n=4
for i in range(4):
    for j in range(i+1):
        print(chr(65+j),end="")
    print()'''
##pyramid
'''n=4
for i in range(4):
    for j in range(n-i-1):
        print(" ",end="")
    for j in range(i+1):
        print("* ",end="")
    print()'''
#pyramid reverse
'''n=4
for i in range(4):
    for j in range(i):
        print(" ",end="")
    for k in range(n-i):
        print("* ",end="")
    print()'''
#12345678910    
'''n=4
x=1
for i in range(1,5):
    for j in range(i):
        print(x,end="")
        x +=1
    print()'''

#10987654321
'''n=4
x=10
for i in range(4):
    for j in range(i):
        print(" ",end="")
    for k in range(n-i):
        print(x,end="")
        x =x-1
    print()'''





    




