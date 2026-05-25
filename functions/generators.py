#generators:
#no tuple comprehention in above global and local variable cases if we remove those brases and keep paranthesis the the outcome is generated
# using list comprehention syntax in that we r using square brackets and in the generators we use tuple brackets like () these brakets 
'''a=[i for i in range(16)]
print(a)
print(type(a))'''

'''a=(i**2 for i in range(21))
print(a)
print(type(a))'''


a=(i**2 for i in range(21))
print(a)
print(*a)
print(type(a))

'''a=(i**2 for i in range(21))
print(a)
print(list(a))
print(type(a))'''


'''a=(i**2 for i in range(21))
print(a)
print(tuple(a))
print(type(a))'''

'''a=(i**2 for i in range(21))
print(a)
print(set(a))
print(type(a))'''






