#sets
'''a={1,2,3,4,5,6}
print(a)
a.add(7)
print(a)'''

'''a={1,2,3,5,7,8}
b={2,3,5,7,8,9}
print(a.issubset(b))'''

'''a={1,2,3,5,7,8}
b={5,7,8}
print(b.issubset(a))

print(a.issuperset(b))
print(b.issuperset(a))'''

'''a={1,2,3}
b={4,5,6}
print(a.union(b))'''

'''a={"python","suvarna",15,0.65}
a.update({"ramana"})
print(a)'''

'''a={2,3,4,5,6}
b={4,6,8,9}
print(a.intersection(b))

print(a.difference(b))
print(b.difference(a))

print(a.symmetric_difference(b))
a.difference_update(b)
print(a)
a.remove(2)
print(a)

a.discard(2)
print(a)

a.clear()
print(a)

a.add("python")
print(a)
      


a={5,1,3,1,9,7}
b={2,4,5,7,8,9}
print(a.isdisjoint(b))

a={1,2,3}
b={4,5,6}
print(a.isdisjoint(b))'''


#tuple
'''a=("suvarna","python",4.5,67,8)
print(a.count("python"))
print(a.count(8))
print(a.count("suvarna"))
print(a.count(a))
print(len(a))
print(a.index("suvarna"))
print(a.index("python"))'''


#dict
'''a={"name":"suvarna","date of birth":1994,"month":"september","age":30}
print(a.keys())
print(a.values())
print(a.items())
a.update({"village":"Rayanapadu"})
print(a)

print(a.get("village"))
print(a.pop("month"))
print(a.popitem())
print(len(a))
print(a.copy())
print(a.clear())
a.update({"city":"vja"})
print(a)'''

#tasks
#1 Create a set with numbers 1 to 10 and remove all even numbers.
'''a={1,2,3,4,5,6,7,8,9,10}
for i in list(a):
    if i%2==0:
        a.remove(i)
print(a)'''
#2
'''	Take two sets and find:
o	union
o	intersection
o	difference'''

'''a={1,2,3,4,5}
b={4,5,6,7,8}
result=a.union(b)
print(result)'''

'''a={1,2,3,4,5}
b={4,5,6,7,8}
result=a.intersection(b)
print(result)'''

'''a={1,2,3,4,5}
b={4,5,6,7,8}
result=a.difference(b)
print(result)'''

#33.	Write a program to remove duplicate elements from a list using a set.
'''a={1,3,6,8,2,3,8,9}
b={3,5,6,7,3,1,5,1}
result=a.symmetric_difference(b)
print(result)'''

#4.	Check whether a given element exists in a set or not
a={1,2,3,4,5,6,7,8,9,10}
x=int(input("enter the element"))
if x in a:
        print("exist")
else:
        print("not exist")




