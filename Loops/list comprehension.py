#list comprehension
a=["codegnan","python","course"]
#["codegnan","python","course"]
#print(a.upper())


'''b=str(a)
c=b.upper()
print(c)'''

'''for i in a:
    print(i.upper(),end=" ")'''

#syntax
#a=[expr(output) for var in collection/range]
'''b=[i.upper() for i in a]
print(b)'''

'''a=["vja","vza","bng"]
b=[i.capitalize() for i in a]
print(b)

#or we can use title
a=["vja","vza","bng"]
b=[i.title() for i in a]
print(b)'''

'''a=[1,2,3,4,5,6,7,8,12,13]
#[1,4,9,25,36,49,64,144,169]
b=[i**2 for i in a]
#or
b=[i*i for i in a]
#or
b=[pow(i,2) for i in a]

print(b)'''

#if conditions by using list comprehension
#even numbers by if
'''a=[i for i in range(16) if i%2==0]
print(a)

#odd
a=[i for i in range(16) if i%2!=0]
print(a)'''

#even numbers squares
'''a=[i*i for i in range(21) if i%2==0]
print(a)'''
#i want to print a letter fruit 
'''a=["banana","mango","orange","apple","berry","kiwi","dragon"]
b=[i for i in a if "a" in i]
print(b)

#with out a letter
a=["banana","mango","orange","apple","berry","kiwi","dragon"]
b=[i for i in a if "a" not in i]
print(b)'''

#no-elif usage in list comprehension
#if-else usage in list comprehension
#this code is even nubers squares and odd numbers is multiply by 5
'''b=[i**2  if i%2==0 else i*5 for i in range(25)  ]
print(b)'''
#task
'''a=[1,2,3,4,5]
b=[5,4,3,2,1]
#[6,6,6,6,6]
a=[a[i]+b[i] for i in range(5)]
print(a)

#or
a=[1,2,3,4,5]
b=[5,4,3,2,1]
#[6,6,6,6,6]
a=[a[i]+b[i] for i in range(len(a))]
print(a)'''
