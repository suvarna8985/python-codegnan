#filter
a=[10,20,30,40,5,60,89,45,100,26]
'''for i in a:
    if i%2==0:
        print(i)'''
#without for
#even
'''b=list(filter(lambda a:a%2==0,a))
print(b)'''

#odd
'''b=list(filter(lambda a:a%2!=0,a))
print(b)'''


#[],(),{}
'''a=[]
print(type(a))

a=()
print(type(a))

a={}#we r thinking it is a set but in exam we have to write dict how to consider set is see down
print(type(a))

a=set()
print(type(a))'''

#i want to filter data types from below the list,in this list has empty data types and non empty data types
'''a=[[],(),{},set(),None,9,4.5,"","python",4+6j,True,False]
b=list(filter(None,a))
print(b)'''

#map()each object from a collection and forms a new collection
'''a=[2,6,8,9,10,23,56,12]
b=[5,7,9,20,12,45,56,98]
c=list(map(max,a,b))
print(c)

d=list(map(min,a,b))
print(d)'''

'''a=[2,6,8,9,10,23,56,12]
b=[5,7,9,20,12,45,56]'''#we take a,b values same like length will same other wise error

'''a=[2,6,8,9,10,23,56,12,40]
b=[5,7,9,20,12,45,56,98,40]
c=list(map(max,a,b))
print(c)
d=list(map(min,a,b))
print(d)'''

#run time
#1
'''a=input("data1")
b=input("data2")
print(a+b)'''
#2
'''a,b=input("enter the names").split(" ")
print(a+b)'''

#3list comprehentions
'''a,b=[x for x in input("enter the names").split(",")]
print(a+b)'''

#4
'''a,b=int(input("enter the value").split(","))
print(a+b)'''#error

#5
'''a,b=[int(x) for x in input("enter the value").split(",")]
print(a+b)'''

#6
'''a,b=map(int,input("enter the values").split(","))
print(a+b)'''

#7
'''a=list(map(int,input("enter the values").split(",")))
print(a)'''

'''a=tuple(map(int,input("enter the values").split(",")))
print(a)'''

'''a=set(map(int,input("enter the values").split(",")))
print(a)'''

'''a=list(map(eval,input("enter the values").split(",")))
print(a)'''

'''a=list(map(int,input("enter the values").split(",")))
print(sum(a))'''

'''a=dict(map(int,input("enter the values").split(",")))
print(a)'''#error
#we take dick then error came so how to take dict in run time

a=input("enter the key and values")
b=dict (i.split(":") for i in a.split(" "))
print(b)



















