#*arguments
#a=* is used to unpack the elements unpack means without brackets

'''a=[2,3,4,5,6,7]
print(a)
#if we want unpack then use *
print(*a)'''


'''a=(2,3,4,5,6,7,8)
print(*a)'''


'''a={2,3,4,5,6,7,8}
print(*a)'''

#in dict the *usage is only pass name,year
'''a={"name":"suvarna","year":1994}
print(a)
print(*a)'''

#string
'''a="codegnan"
print(a)
print(*a)'''
#numbers
'''a,b,c=2,3,4
print(a)
print(b)
print(c)'''
#multiple numbers through a error
'''a,b,c=2,3,4,5,6,7
print(a)
print(b)
print(c)'''

#so use * that time
'''a,*b,c=2,3,4,5,6,7,8,9
print(a)
print(*b)
print(c)'''

'''*a,b,c=2,3,4,5,6,7,8,9
print(*a)
print(b)
print(c)'''

#like strings also it throug a error then
'''a,b,c="python"
print(a)
print(b)
print(c)'''

#we will use *
'''a,b,c="pyt"
print(a)
print(b)
print(c)'''

'''a,*b,c="python"
print(a)
print(*b)
print(c)'''
#we can not use multiple star it through a error
'''*a,*b,c="python"
print(*a)
print(*b)
print(c)'''
