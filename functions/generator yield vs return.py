#generator: a generator is also a function which can be used as an iterator()by priducing group of values ,
#where we use yield keyword

#yield vs return:return will terminate the function where as yield can pass the function and go on with every
#successive iteration 


'''a,b=[int(x) for x in input("enter the values").split(",")]
def check(a,b):
    while a<b:
        yield a
        a=a+1
        yield a
print(*check(a,b))'''


'''a,b=[int(x) for x in input("enter the values").split(",")]
def check(a,b):
    while a<b:
        a=a+1
        return a  #if you use return then remove star
print(*check(a,b))'''


'''a,b=[int(x) for x in input("enter the values").split(",")]
def check(a,b):
    while a<b:
        a=a+1
        return a #return terminate the loop
print(check(a,b))'''

'''a,b=[int(x) for x in input("enter the values").split(",")]
def check(a,b):
    while a<b:
        a=a+1
    return a
print(check(a,b))'''

#yield vs return
'''def mygen():
    #return "python"
    #return "java"
    #return "c"   if you want 3 in sigle line
    return "python", "java" ,"c"
print(mygen())'''
# if u want remove brackets add *
'''def mygen():
    #return "python"
    #return "java"
    #return "c"   if you want 3 in sigle line
    return "python", "java" ,"c"
print(*mygen())'''

'''def mygen():
    yield "vja"  #yield print all values but return print one and stop the iteration
    yield "hyd"
    yield "vzg"
#print(mygen())
print(*mygen())

#next()  -for citeis come in one by one
d=mygen()
print(next(d))
print(next(d))
print(next(d))'''
#print(next(d)) stop iteration'


