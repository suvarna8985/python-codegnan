#enumerate()-> we can give counter to the collection
names=["suvarna","ramana","sai","bhargav","rupa"]
'''for i in range(len(names)):
           #print(i)
          print(i,names[i])'''

#with out for loop we can use enumerate
'''b=list(enumerate(names))
print(b)

b=list(enumerate(names,100))
print(b)

b=tuple(enumerate(names))
print(b)

b=set(enumerate(names))
print(b)

b=dict(enumerate(names))
print(b)'''

#zip():- we can combine multiple collections into one collection is known as zip.
a=[10,20,30,40,50]
names=["suvarna","ramana","sai","bhargav","rupa"]
#print(a+names)

'''b=zip(a,names)
print(b)'''

'''b=list(zip(a,names))
print(b)'''

'''b=tuple(zip(a,names))
print(b)'''

'''b=set(zip(a,names))
print(b)'''

'''b=dict(zip(a,names))
print(b)'''  #in this we can not use int,string only set,tuple,list,dict

#annonymous function
#annonmous functions are name less function we use a keyword called as lamba.to create annonymous function 
#write a function to calculate 2*x+5 where x=5
'''def calculate(x):
    return 2*x+5
print(calculate(5))'''

#runtime
'''def calculate():
    x=int(input("x value"))
    print(2*x+5)
calculate()'''

#syntax of annonymous function
#a=lambda arg:expr
'''a=lambda x:2*x+5
print(a(5))'''

'''a=int(input("a value"))
b=lambda x:2*x+5
print(b(a))'''

#task1
'''a="codegnan"
#CODEGNAN
b=lambda a:a.upper()
print(b(a))'''
#or
'''a=lambda a:a.upper()
print(a("codegnan"))'''
#or run time
'''a=input("give data")
b=lambda a:a.upper()
print(b(a))'''

#2
'''a="python course"
#Python Course
b=lambda a:a.title()
print(b(a))'''
#in run time
'''a=input("give data")
b=lambda a:a.title()
print(b(a))'''

#3 power
'''while True:
    a=int(input("enter a value"))
    b=int(input("enter b value"))
    c=lambda a,b:a**b
    print(c(a,b))'''

#or power
'''a=int(input("enter a value"))
b=int(input("enter b value"))
c=lambda x,y:pow(x,y)
print(c(a,b))'''

#4 adding two names
'''fname=input("enter u r first name")
lname=input("enter u r last name")
fullname=lambda a,b:a+" "+b.title()
print(fullname(fname,lname))'''

#5 list comprehentions
'''fname,lname=[x for x in (input("enter the fname"), input("enter the lname"))]
fullname=lambda fname,lname:fname+" "+lname
print(fullname(fname,lname))'''
#or
'''fname, lname = [x for x in (input("Enter first name: "), input("Enter last name: "))]
fullname = lambda f, l: f + " " + l.title()
print(fullname(fname, lname))'''
   
'''fname,lname=[x for x in input("enter the fname,lname").split(",")]
fullname=lambda fname,lname:fname+" "+lname
print(fullname(fname,lname))'''

#or
fname,lname=input("enter the fname,lname").split(",")
fullname=lambda fname,lname:fname+" "+lname
print(fullname(fname,lname))


