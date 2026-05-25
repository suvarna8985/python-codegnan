#1
'''for i in range(10,0,1):
    print("python")
    print(i-i)
    break'''
#2    
'''for i in range(10,0,-1):
    print("python")
    print(i-i)
    break'''
#3
'''for i in range(10,0,-1):
    if i==5:
        print("python")
        print(i-i)
        break
    print(i)'''

#2table
'''n=int(input("enter the table"))
for i in range(1,11):
    a=n*i
    print(n,"x",i,"=",a)'''
#4
'''for i in range(5):
    for j in range(5):
        print(i,j)'''

#5which number is big
'''a=10
b=20
c=30
big=a
if b>big:
    big=b
if c>big:
    big=c
print(big)'''
#or
'''a=30
b=20
c=30
big=a
if b>big:
    big=b
if c>big:
    big=c
print(big)'''

#6 remove duplicates from tuple
#A set is a collection that does NOT allow duplicates

#So when Python converts the tuple to a set, duplicates are automatically removed


'''x=(1,2,1,3,1,2,3)
result=tuple(set(x))
print(result)'''

#7combine& sort
#co
'''x=(1,2,71)
y=(9,10,17)
result=sorted(x+y)
print(result)'''

#8check palindrome or not
'''x=(1,2,3,3,2,1)
if x==x[::-1]:
    print("it is palindrome")
else:
    print("it is not a palindrome")'''

#another
'''x=(1,2,3,1)
if x==x[::-1]:
    print("it is palindrome")
else:
    print("it is not a palindrome")'''

#9tuple compression
'''x=(1,1,2,2,3,1)
compressed=tuple(counter(x).items)
print(compressed)'''

#list practice
#1
x=["sai","bhargav","teja","rupa"]
#2
#print(x[3][3])
#3
#print(x[1][0:4])
#4
'''result=x.insert(2,"python")
print(x)'''
#5
'''x.pop(3)
print(x)
x.insert(3,"java")
print(x)'''
#6 order
'''n=[1,7,10,0,2,5,3]
n.sort()
print(n)'''
#reverse
'''n.reverse()
print(n)'''





    


