#Exceptional handling
a=int(input("a value"))
b=int(input("b value"))
try:
    c=a/b
    print(c)
except:
    print("exception is raised")
else:
    print("no exceptions")
finally:
    print("program ends...")

#try condition is fail then go to except
#if try condition is true then go to else.
#finally will print every time
    
